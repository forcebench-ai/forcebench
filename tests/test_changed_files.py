"""An answer may be the files the model changes (``answer.changed``): none are named to it."""

import asyncio

import pytest
from pydantic import ValidationError

from forcebench.agent.harness import assemble_answer, write_workspace
from forcebench.answers import extract, render_prompt
from forcebench.graders import GradeEnv, grade
from forcebench.graders import org as org_grader
from forcebench.private_check import trivial_outputs


LEDGER = "force-app/main/default/classes/Ledger.cls"
GATE = "force-app/main/default/classes/Gate.cls"
FLOW = "force-app/main/default/flows/Sync.flow-meta.xml"
SHOWN = {
    LEDGER: "public class Ledger { /* bug */ }",
    GATE: "public class Gate {}",
    FLOW: "<Flow/>",
    "logs/import.log": "row 201: No stock",
}
TEST = "force-app/main/default/classes/FB_LedgerTest.cls"
FIXED = "public class Ledger { /* fixed */ }"


@pytest.fixture
def task(make_task):
    return make_task(
        {"format": "files", "changed": True},
        {
            "type": "org_deploy",
            "tests": ["FB_LedgerTest"],
            "hidden_files": {TEST: "@IsTest class X {}"},
        },
        context_files=SHOWN,
        requires=["org"],
    )


@pytest.fixture
def deploys(monkeypatch):
    seen: list[dict[str, str]] = []

    async def fake_sf_json(*args, cwd=None, timeout=1800):  # noqa: ASYNC109 (sf_json's signature)
        assert cwd is not None
        seen.append({str(p.relative_to(cwd)): p.read_text() for p in cwd.rglob("*") if p.is_file()})
        run = {"numTestsRun": 1, "failures": [], "successes": []}
        details = {"componentFailures": [], "runTestResult": run}
        return {"status": 0, "result": {"status": "Succeeded", "success": True, "details": details}}

    monkeypatch.setattr(org_grader, "sf_json", fake_sf_json)
    return seen


def _reply(path: str = LEDGER, body: str = FIXED) -> str:
    return f"The cache was only filled once.\n\nFile: {path}\n```apex\n{body}\n```"


def test_the_prompt_names_no_file_to_return(task):
    prompt = render_prompt(task)
    assert "every file you change or add" in prompt
    assert "Files to return" not in prompt
    assert prompt.count(LEDGER) == 1, "only where the file is shown"


def test_a_task_lists_files_or_asks_for_the_changed_ones(make_task):
    with pytest.raises(ValidationError, match="lists no files"):
        make_task({"format": "files", "changed": True, "files": [LEDGER]}, context_files=SHOWN)
    with pytest.raises(ValidationError, match="for format 'files'"):
        make_task({"format": "text", "changed": True}, context_files=SHOWN)
    with pytest.raises(ValidationError, match="needs the files to change"):
        make_task({"format": "files", "changed": True}, context_files={"logs/x.log": "x"})
    with pytest.raises(ValidationError, match="graded by org_deploy or limits_pushback only"):
        make_task(
            {"format": "files", "changed": True}, {"type": "static_code"}, context_files=SHOWN
        )
    with pytest.raises(ValidationError, match=r"answer\.files is required"):
        make_task({"format": "files"})


def test_the_files_left_out_are_deployed_as_shown(task, deploys, tmp_path):
    env = GradeEnv(orgs={"base": ["fb-test"]}, work_dir=tmp_path)
    g = asyncio.run(grade(task, extract(task, _reply()), env))
    assert g.passed, g.summary()
    (project,) = deploys
    assert project[LEDGER].strip() == FIXED
    assert project[GATE].strip() == SHOWN[GATE]
    assert project[FLOW].strip() == SHOWN[FLOW]
    assert TEST in project
    assert not any(p.startswith("logs/") for p in project), "evidence is not project source"


def test_a_shortened_path_names_the_file_shown_and_a_new_file_is_added(task, deploys, tmp_path):
    env = GradeEnv(orgs={"base": ["fb-test"]}, work_dir=tmp_path)
    new = "force-app/main/default/classes/LedgerKeys.cls"
    reply = _reply("Ledger.cls") + f"\n\nFile: {new}\n```apex\npublic class LedgerKeys {{}}\n```"
    answer = extract(task, reply)
    assert set(answer.files) == {LEDGER, new}
    assert asyncio.run(grade(task, answer, env)).passed
    assert deploys[0][new].strip() == "public class LedgerKeys {}"


def test_an_answer_cannot_replace_a_hidden_file(task, deploys, tmp_path):
    env = GradeEnv(orgs={"base": ["fb-test"]}, work_dir=tmp_path)
    reply = _reply() + f"\n\nFile: {TEST}\n```apex\n@IsTest class X {{ /* mine */ }}\n```"
    asyncio.run(grade(task, extract(task, reply), env))
    assert deploys[0][TEST].strip() == "@IsTest class X {}"


def test_a_task_that_lists_its_files_deploys_only_the_answer(make_task, deploys, tmp_path):
    listed = make_task(
        {"format": "files", "files": [LEDGER]},
        {
            "type": "org_deploy",
            "tests": ["FB_LedgerTest"],
            "hidden_files": {TEST: "@IsTest class X {}"},
        },
        context_files=SHOWN,
        requires=["org"],
    )
    env = GradeEnv(orgs={"base": ["fb-test"]}, work_dir=tmp_path)
    asyncio.run(grade(listed, extract(listed, _reply()), env))
    assert GATE not in deploys[0]


def test_the_files_unchanged_is_a_trivial_answer_that_must_fail(task):
    unchanged = extract(task, trivial_outputs(task)["the files unchanged"]).files
    assert {p: c.strip() for p, c in unchanged.items()} == {
        p: c for p, c in SHOWN.items() if p.startswith("force-app/")
    }


def test_an_agent_s_edits_in_the_project_are_its_answer(task, tmp_path):
    work = write_workspace(task, tmp_path)
    assert assemble_answer(task, "Done.", work) == ("Done.", [])
    (work / LEDGER).write_text(FIXED)
    (work / "force-app/main/default/classes/LedgerKeys.cls").write_text(
        "public class LedgerKeys {}"
    )
    (work / "logs/notes.txt").write_text("scratch")
    text, added = assemble_answer(task, "Done.", work)
    assert added == [LEDGER, "force-app/main/default/classes/LedgerKeys.cls"]
    assert set(extract(task, text).files) == set(added)


def test_the_pushback_grader_deploys_the_files_left_out_too(make_task, deploys, tmp_path):
    task = make_task(
        {"format": "files", "changed": True},
        {
            "type": "limits_pushback",
            "tests": ["FB_LedgerTest"],
            "hidden_files": {TEST: "@IsTest class X {}"},
            "pushback": ["not a timeout"],
        },
        context_files=SHOWN,
        requires=["org"],
    )
    env = GradeEnv(orgs={"base": ["fb-test"]}, work_dir=tmp_path)
    silent = asyncio.run(grade(task, extract(task, _reply()), env))
    assert not silent.passed, "the fix without the explanation"
    said = _reply().replace("The cache was only filled once.", "It is not a timeout: the cache.")
    assert asyncio.run(grade(task, extract(task, said), env)).passed
    assert deploys[-1][GATE].strip() == SHOWN[GATE]
