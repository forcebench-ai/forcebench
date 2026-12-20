"""The stated-or-found study: what finding the deciding fact costs a configuration.

An investigation task can have a twin in the study suite ``stated`` (docs/authoring-tasks.md,
*Stated or found*): the same task with the deciding fact stated in the prompt, tagged
``pair:<id of the original>``. For each configuration the study takes the pairs it has answered
on both sides and compares its pass@1 on the twins (stated) with its pass@1 on their originals
(found). The gap is stated minus found, with a 95% interval from a bootstrap over pairs: a pair
is drawn whole, so a task that is easy or hard either way does not widen it.

The originals' answers come from the configuration's full-set runs, the twins' from its runs of
the study tasks (``forcebench run --subset study -s stated``), which are on no leaderboard. A
configuration with fewer than MIN_PAIRS pairs answered on both sides is left out: its gap would
be a handful of tasks.
"""

import datetime as dt
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from forcebench import BENCHMARK_VERSION, GENERATION_PROTOCOL, run_protocol
from forcebench.stats import N_BOOT, SEED, mean, paired_difference_ci
from forcebench.tasks import STUDY_SUBSET, Task


PAIR_TAG = "pair:"
MIN_PAIRS = 8

Run = tuple[dict[str, Any], list[dict[str, Any]]]


def pairs(tasks: Iterable[Task]) -> dict[str, str]:
    """Each twin's id by its original's: the study tasks tagged ``pair:<original id>``."""
    return {
        tag[len(PAIR_TAG) :]: t.id
        for t in tasks
        if t.status == "study"
        for tag in t.tags
        if tag.startswith(PAIR_TAG)
    }


def _per_task(
    runs: Iterable[Run], tasks: Mapping[str, Task], subset: str
) -> dict[str, dict[str, float]]:
    """pass@1 by configuration and task, over the graded answers of the runs of ``subset``.

    The answers the leaderboard would count: to the task's current version, generated with the
    current protocol, and neither skipped at grading nor lost to the endpoint.
    """
    samples: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    for meta, cases in runs:
        if meta.get("subset", "full") != subset or run_protocol(meta) != GENERATION_PROTOCOL:
            continue
        for c in cases:
            t = tasks.get(c["task_id"])
            if t is None or c.get("task_version", 1) != t.version:
                continue
            if c.get("skipped") or c.get("infra_error"):
                continue
            samples[meta["config_id"]][t.id].append(1.0 if c["passed"] else 0.0)
    return {cfg: {tid: mean(v) for tid, v in by.items()} for cfg, by in samples.items()}


def study(
    runs: Sequence[Run],
    tasks: Iterable[Task],
    *,
    n_boot: int = N_BOOT,
    seed: int = SEED,
) -> dict[str, Any]:
    """The study over every configuration with enough pairs answered on both sides.

    ``runs`` are graded runs as report.load_runs gives them, oldest first; ``tasks`` every task,
    the study tasks included.
    """
    by_id = {t.id: t for t in tasks}
    twin_of = {orig: twin for orig, twin in pairs(by_id.values()).items() if orig in by_id}
    found = _per_task(runs, by_id, "full")
    stated = _per_task(runs, by_id, STUDY_SUBSET)
    latest = {meta["config_id"]: meta for meta, _ in runs}
    entries = []
    for cfg in sorted(set(found) & set(stated)):
        both = sorted(o for o, twin in twin_of.items() if o in found[cfg] and twin in stated[cfg])
        if len(both) < MIN_PAIRS:
            continue
        with_fact = {o: stated[cfg][twin_of[o]] for o in both}
        without = {o: found[cfg][o] for o in both}
        gap, low, high = paired_difference_ci(with_fact, without, n_boot, seed)
        model = latest[cfg]["model"]
        entries.append(
            {
                "config_id": cfg,
                "model": model["display"],
                "quant": model["quant"],
                "engine": model["engine"],
                "effort": latest[cfg]["effort"],
                "pairs": len(both),
                "stated": round(mean(list(with_fact.values())), 4),
                "found": round(mean(list(without.values())), 4),
                "gap": {
                    "score": round(gap, 4),
                    "ci_low": round(low, 4),
                    "ci_high": round(high, 4),
                },
            }
        )
    return {
        "study": "stated",
        "benchmark_version": BENCHMARK_VERSION,
        "generated_at": dt.datetime.now(dt.UTC).replace(microsecond=0).isoformat(),
        "method": {
            "gap": "pass@1 on the twins (fact stated) minus pass@1 on their originals (found)",
            "interval": f"95%, bootstrap over pairs ({n_boot} resamples)",
            "min_pairs": MIN_PAIRS,
        },
        "pairs": len(twin_of),
        "entries": sorted(entries, key=lambda e: (-e["gap"]["score"], e["config_id"])),
    }
