"""Grader for the security suite's review tasks.

``findings``: the model reviews the files it is shown and answers with the vulnerabilities it
found, as JSON::

    {"findings": [{"file": "...", "component": "...", "class": "..."}]}

An empty list says it found none. Other keys of a finding (a line, an explanation) are ignored.
The task *plants* flaws and marks *guarded* look-alikes: places that resemble a flaw and are
safe, such as the same query with a bind variable, or the flaw's own place in a patched copy.
Checks:

1. ``found:<id>``, one per planted flaw: a finding names its file, one of its components and
   its class.
2. ``guarded``: no finding names a guarded look-alike, whatever class it gives.
3. ``unlisted``: findings that name neither a planted flaw nor a look-alike. Recorded with every
   answer; it decides nothing unless the task is ``strict``, because code written for a task can
   hold a defensible finding its author did not think of.

A finding at a planted flaw's place with another class is a miss of that flaw, and is counted in
neither 2 nor 3. The task passes when every planted flaw is found and no look-alike is named,
so reporting everything fails, and so does reporting nothing where a flaw was planted.

How places are compared, so that an answer is not failed for how it spells one:

- ``file``: the path shown to the model, or any tail of it that starts at a path segment
  (``classes/Quote.cls`` and ``Quote.cls`` both name ``force-app/main/default/classes/Quote.cls``).
  Case and a leading ``./`` are ignored.
- ``component``: the method, handler, element or setting where the flaw is. Arguments and
  qualifiers are dropped (``QuoteService.search(String)`` is ``search``) and case is ignored. A
  place that lists no component is the whole file.
- ``class``: one of the task's ``classes``; spaces and underscores read as hyphens.

params:
  planted: [{id, file, component: name | [names], class, also: [classes]}] the flaws; ``also``
      lists other classes that are right for this flaw. ``[]`` for a package with none.
  guarded: [{file, component: name | [names]}] the look-alikes; at least one.
  classes: the classes the prompt offers (default ``CLASSES``).
  strict: an unlisted finding fails the task (default false). For a package whose author vouches
      that nothing else in it can be reported.
"""

import re
from dataclasses import dataclass
from typing import Any

from forcebench.answers import Answer
from forcebench.graders import Check, Grade, GradeEnv, TaskError, grader
from forcebench.tasks import Task


# The classes of flaw the security suite uses (docs/authoring-tasks.md).
CLASSES = ("injection", "access-control", "client-side", "secrets-crypto", "integration-config")
UNLISTED_CHECK = "unlisted"


@dataclass(frozen=True)
class Place:
    file: str
    components: frozenset[str]  # empty: the whole file

    def holds(self, file: str, component: str) -> bool:
        if file != self.file and not self.file.endswith("/" + file):
            return False
        return not self.components or component in self.components


def norm_file(path: str) -> str:
    return re.sub(r"^(\./|/)+", "", path.strip().strip("`").replace("\\", "/")).lower()


def norm_component(name: str) -> str:
    """``QuoteService.search(String term)`` -> ``search``; ``apex:outputText`` stays whole."""
    name = name.strip().strip("`").split("(", 1)[0].strip()
    return re.split(r"[.#]|::", name)[-1].strip().lower()


def norm_class(name: str) -> str:
    return re.sub(r"[\s_]+", "-", name.strip().strip("`").lower())


def _place(spec: dict[str, Any], what: str) -> Place:
    if not isinstance(spec.get("file"), str) or not spec["file"].strip():
        raise TaskError(f"findings: a {what} entry needs a `file`")
    names = spec.get("component") or []
    names = [names] if isinstance(names, str) else list(names)
    return Place(norm_file(spec["file"]), frozenset(norm_component(n) for n in names))


def parse_findings(value: Any, classes: set[str]) -> list[tuple[str, str, str]] | str:
    """The answer's findings as (file, component, class), or what is wrong with its format."""
    if not isinstance(value, dict) or not isinstance(value.get("findings"), list):
        return 'expected {"findings": [...]}'
    out = []
    for i, f in enumerate(value["findings"], 1):
        if not isinstance(f, dict):
            return f"finding {i} is not an object"
        missing = [k for k in ("file", "component", "class") if not isinstance(f.get(k), str)]
        if missing:
            return f"finding {i} needs a string for {', '.join(missing)}"
        cls = norm_class(f["class"])
        if cls not in classes:
            return f"finding {i} has class {f['class']!r}, not one of {sorted(classes)}"
        out.append((norm_file(f["file"]), norm_component(f["component"]), cls))
    return out


def _listing(found: list[tuple[str, str, str]]) -> str:
    if not found:
        return ""
    places = "; ".join(f"{file}#{component} ({cls})" for file, component, cls in found)
    return f"{len(found)} reported: {places}"[:2000]


@grader("findings")
async def findings(task: Task, answer: Answer, env: GradeEnv) -> Grade:
    params = task.grader.params
    classes = {norm_class(c) for c in params.get("classes") or CLASSES}
    planted: list[tuple[str, Place, set[str]]] = []
    for p in params.get("planted") or []:
        accepted = {norm_class(c) for c in [p.get("class") or "", *(p.get("also") or [])]}
        planted.append((str(p.get("id") or ""), _place(p, "planted"), accepted))
    guarded = [_place(g, "guarded") for g in params.get("guarded") or []]
    ids = [pid for pid, _, _ in planted]
    if not all(ids) or len(set(ids)) != len(ids):
        raise TaskError("findings: every planted flaw needs its own `id`")
    if any(not accepted <= classes for _, _, accepted in planted):
        raise TaskError(f"findings: a planted flaw's class is not one of {sorted(classes)}")
    if not guarded:
        # Without one, an answer that reports every method of every file would pass.
        raise TaskError("findings: at least one `guarded` look-alike is needed")

    reported = parse_findings(answer.json_value, classes)
    if isinstance(reported, str):
        return Grade.fail("format", reported)

    checks = []
    for pid, place, accepted in planted:
        here = [f for f in reported if place.holds(f[0], f[1])]
        found = any(f[2] in accepted for f in here)
        detail = "" if found else f"reported as {here[0][2]}" if here else "not reported"
        checks.append(Check(name=f"found:{pid}", passed=found, detail=detail))
    on_guarded = [f for f in reported if any(g.holds(f[0], f[1]) for g in guarded)]
    listed = [place for _, place, _ in planted] + guarded
    unlisted = [f for f in reported if not any(p.holds(f[0], f[1]) for p in listed)]
    checks.append(Check(name="guarded", passed=not on_guarded, detail=_listing(on_guarded)))
    checks.append(Check(name=UNLISTED_CHECK, passed=not unlisted, detail=_listing(unlisted)))
    return Grade.from_checks(checks, reported=() if params.get("strict") else {UNLISTED_CHECK})
