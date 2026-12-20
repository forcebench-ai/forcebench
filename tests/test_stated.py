"""The stated-or-found study (forcebench.stated): twins against their originals."""

import json

import pytest
from typer.testing import CliRunner

from forcebench import BENCHMARK_VERSION, cli, stated
from forcebench.report import build_leaderboard
from forcebench.tasks import Suite


N = 10
MODEL = {
    "display": "M",
    "model_id": "m",
    "developer": "anthropic",
    "family": "F",
    "base_model": "B",
    "quant": "Q",
    "engine": "E",
    "open_weights": True,
    "local": True,
}


@pytest.fixture
def tasks(make_task):
    """Ten originals d-0..d-9 and their twins stated-d-0..stated-d-9."""
    originals = [make_task({"format": "text"}, id=f"d-{i}", suite="d") for i in range(N)]
    twins = [
        make_task(
            {"format": "text"},
            id=f"stated-d-{i}",
            suite="stated",
            status="study",
            tags=[f"pair:d-{i}"],
        )
        for i in range(N)
    ]
    return originals + twins


def _run(tag: int, subset: str, passed: dict[str, bool], config: str = "m@low", **kw):
    meta = {
        "run_id": f"20261220T{tag:06d}Z_{config}",
        "benchmark_version": BENCHMARK_VERSION,
        "config_id": config,
        "subset": subset,
        "effort": config.split("@")[1],
        "effort_tier": config.split("@")[1],
        "model": MODEL,
        "started_at": "2026-12-20T00:00:00+00:00",
        "protocol": 2,
        **kw,
    }
    cases = [
        {"task_id": t, "sample": 0, "suite": "d", "task_version": 1, "passed": ok,
         "skipped": None, "infra_error": None, "answer_error": None, "output_tokens": 100,
         "reasoning_tokens": 0, "finish_reason": "stop", "latency_s": 1.0}
        for t, ok in passed.items()
    ]  # fmt: skip
    return meta, cases


def _both(found: int, with_fact: int, config: str = "m@low", tag: int = 1):
    """A full run passing the first ``found`` originals, a study run ``with_fact`` twins."""
    return [
        _run(tag, "full", {f"d-{i}": i < found for i in range(N)}, config),
        _run(tag + 1, "study", {f"stated-d-{i}": i < with_fact for i in range(N)}, config),
    ]


def test_pairs_come_from_the_study_tasks_tags(tasks):
    assert stated.pairs(tasks) == {f"d-{i}": f"stated-d-{i}" for i in range(N)}


def test_the_gap_is_stated_minus_found_over_the_pairs(tasks):
    out = stated.study(_both(4, 9), tasks, n_boot=200)
    (e,) = out["entries"]
    assert (e["config_id"], e["model"], e["effort"], e["pairs"]) == ("m@low", "M", "low", N)
    assert (e["stated"], e["found"], e["gap"]["score"]) == (0.9, 0.4, 0.5)
    assert e["gap"]["ci_low"] <= 0.5 <= e["gap"]["ci_high"]
    assert out["pairs"] == N
    assert out["study"] == "stated"


def test_only_pairs_answered_on_both_sides_count(tasks):
    full, study_run = _both(4, 9)
    study_run[1][:] = study_run[1][:8]  # twins 8 and 9 were never answered
    (e,) = stated.study([full, study_run], tasks, n_boot=200)["entries"]
    assert (e["pairs"], e["stated"], e["found"]) == (8, 1.0, 0.5)


def test_a_configuration_with_too_few_pairs_is_left_out(tasks):
    full, study_run = _both(4, 9)
    study_run[1][:] = study_run[1][: stated.MIN_PAIRS - 1]
    assert stated.study([full, study_run], tasks, n_boot=200)["entries"] == []


def test_answers_the_leaderboard_would_not_count_are_left_out(tasks):
    full, study_run = _both(4, 9)
    study_run[1][0]["task_version"] = 0  # an answer to an older version of the twin
    study_run[1][1]["skipped"] = "no org"
    full[1][1]["infra_error"] = "timeout"  # the same pair, lost on the other side too
    (e,) = stated.study([full, study_run], tasks, n_boot=200)["entries"]
    assert e["pairs"] == N - 2


def test_a_lite_run_gives_no_originals(tasks):
    full, study_run = _both(4, 9)
    full[0]["subset"] = "lite"
    assert stated.study([full, study_run], tasks, n_boot=200)["entries"] == []


def test_configurations_are_ordered_by_gap(tasks):
    runs = _both(4, 9) + _both(2, 9, "m@high", tag=5) + _both(9, 9, "m@max", tag=9)
    out = stated.study(runs, tasks, n_boot=200)
    assert [e["config_id"] for e in out["entries"]] == ["m@high", "m@low", "m@max"]
    assert out["entries"][-1]["gap"] == {"score": 0.0, "ci_low": 0.0, "ci_high": 0.0}


def test_a_run_of_the_study_tasks_is_on_no_leaderboard(tasks, tmp_path):
    """It used to stop the report: no subset file is named study."""
    suites = [Suite(id="d", name="d", description="d", grading="deterministic", tasks=tasks[:N])]
    for meta, cases in _both(4, 9):
        run = tmp_path / meta["run_id"]
        run.mkdir()
        (run / "run.json").write_text(json.dumps(meta))
        (run / "cases.jsonl").write_text("".join(json.dumps(c) + "\n" for c in cases))
    lb = build_leaderboard(suites, tmp_path, known={t.id for t in tasks})
    assert [(e["config_id"], e["subset"]) for e in lb["entries"]] == [("m@low", "full")]


def test_the_command_prints_each_configuration(tasks, tmp_path, monkeypatch):
    for meta, cases in _both(4, 9):
        run = tmp_path / "runs" / meta["run_id"]
        run.mkdir(parents=True)
        (run / "run.json").write_text(json.dumps(meta))
        (run / "cases.jsonl").write_text("".join(json.dumps(c) + "\n" for c in cases))
    every = [
        Suite(id="d", name="d", description="d", grading="deterministic", tasks=tasks[:N]),
        Suite(id="stated", name="s", description="s", grading="deterministic", tasks=tasks[N:]),
    ]
    monkeypatch.setattr(cli, "RESULTS_DIR", tmp_path)
    monkeypatch.setattr(cli, "load_suites", lambda *a, **kw: every)
    ran = CliRunner().invoke(cli.app, ["study", "stated", "--samples", "200"])
    assert ran.exit_code == 0, ran.output
    assert "m@low" in ran.output
    for figure in ("0.90", "0.40", "+0.50"):
        assert figure in ran.output
    whole = CliRunner().invoke(cli.app, ["study", "stated", "--samples", "200", "--json"])
    assert json.loads(whole.output)["entries"][0]["pairs"] == N
