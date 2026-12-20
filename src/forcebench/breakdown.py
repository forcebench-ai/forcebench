"""Figures an entry reports beside its scores (docs/leaderboard-schema.md).

``citations``: the docs suite scores the answer; the page cited is checked too and recorded with
it (the ``source`` check). This is how often it was right.

``security``: what the security suite's pass rate hides. A model that reports every method of
every file finds every flaw, and one that reports nothing is right about every clean package, so
the suite is read with three more numbers: recall (planted flaws found), the false-positive rate
(guarded look-alikes named, out of those marked) and pairs (a package and its patched twins, a
group that counts only when every version of it is answered right).
"""

import re
from collections import defaultdict
from collections.abc import Iterable, Mapping
from typing import Any

from forcebench.graders.findings import _place, norm_component, norm_file
from forcebench.tasks import Task


SOURCE_CHECK = "source"
FOUND_PREFIX = "found:"
GUARDED_CHECK = "guarded"
TWIN_TAG = "twin:"
# One finding in the detail of a failed `guarded` check: `path#component (class)`.
_REPORTED = re.compile(r"^(?P<file>.+)#(?P<component>.*) \([^()]*\)$")


def _share(right: int, n: int) -> dict[str, Any]:
    return {"right": right, "n": n, "rate": round(right / n, 4) if n else None}


def citations(cases: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """How many of the answers that had to cite a page cited a right one: ``{right, n, rate}``.

    Over the graded answers with a ``source`` check, whatever the answer itself scored. ``{}``
    when there is none.
    """
    checks = [k for c in cases for k in c.get("checks") or [] if k.get("name") == SOURCE_CHECK]
    return _share(sum(bool(k.get("passed")) for k in checks), len(checks)) if checks else {}


def _reported(detail: str) -> list[tuple[str, str]]:
    """The (file, component) pairs a failed ``guarded`` check lists (findings._listing)."""
    _, _, listing = detail.partition(" reported: ")
    found = (_REPORTED.match(item.strip()) for item in listing.split(";"))
    return [(norm_file(m["file"]), norm_component(m["component"])) for m in found if m]


def _guarded_named(task: Task, case: Mapping[str, Any]) -> tuple[int, int]:
    """(look-alikes the answer named, look-alikes the task marks).

    A guarded place that lists components is one look-alike per component; a whole file is one.
    """
    places = [_place(g, "guarded") for g in task.grader.params.get("guarded") or []]
    marked = sum(max(1, len(p.components)) for p in places)
    check = next(
        (k for k in case.get("checks") or [] if k.get("name") == GUARDED_CHECK and not k["passed"]),
        None,
    )
    reported = _reported(check.get("detail") or "") if check else []
    named = set()
    for i, place in enumerate(places):
        for file, component in reported:
            if place.holds(file, component):
                named.add((i, component if place.components else ""))
    return len(named), marked


def twin_groups(tasks: Iterable[Task]) -> list[frozenset[str]]:
    """The tasks joined by ``twin:<id>`` tags, as groups of ids; an unknown id is ignored."""
    tasks = list(tasks)
    ids = {t.id for t in tasks}
    parent = {tid: tid for tid in ids}

    def root(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for t in tasks:
        for tag in t.tags:
            other = tag.removeprefix(TWIN_TAG)
            if tag.startswith(TWIN_TAG) and other in ids:
                parent[root(t.id)] = root(other)
    groups: dict[str, set[str]] = defaultdict(set)
    for tid in ids:
        groups[root(tid)].add(tid)
    return sorted((frozenset(g) for g in groups.values() if len(g) > 1), key=sorted)


def security(
    cases: Iterable[Mapping[str, Any]], tasks: Mapping[str, Task], per_task: Mapping[str, float]
) -> dict[str, Any]:
    """``{recall, false_positives, pairs}``, each ``{right, n, rate}``; ``{}`` with no such task.

    ``recall`` and ``false_positives`` are over the graded answers to tasks the ``findings``
    grader grades: planted flaws found out of those planted, and guarded look-alikes named out of
    those marked (so ``right`` there counts mistakes, and a lower rate is better). An answer that
    could not be read found nothing and named nothing. ``pairs`` is over the groups of twins
    (twin_groups) with every version graded: the groups whose every answer passed.
    """
    found = planted = named = marked = 0
    for c in cases:
        task = tasks.get(c["task_id"])
        if task is None or task.grader.type != "findings":
            continue
        planted += len(task.grader.params.get("planted") or [])
        found += sum(
            bool(k.get("passed"))
            for k in c.get("checks") or []
            if str(k.get("name", "")).startswith(FOUND_PREFIX)
        )
        n, of = _guarded_named(task, c)
        named, marked = named + n, marked + of
    groups = [g for g in twin_groups(tasks.values()) if g <= per_task.keys()]
    if not marked and not groups:
        return {}
    return {
        "recall": _share(found, planted),
        "false_positives": _share(named, marked),
        "pairs": _share(sum(all(per_task[t] == 1.0 for t in g) for g in groups), len(groups)),
    }
