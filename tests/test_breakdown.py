"""The figures an entry reports beside its scores: citations, and the security suite's own."""

import pytest

from forcebench.breakdown import citations, security, twin_groups


def _checks(*checks: tuple[str, bool, str]) -> list[dict]:
    return [{"name": n, "passed": p, "detail": d} for n, p, d in checks]


@pytest.fixture
def find(make_task):
    """A Find task: two planted flaws, a look-alike method, two look-alike fields and a file."""

    def _find(task_id: str, tags: list[str] | None = None, planted: int = 2):
        ids = ["sqli", "idor"][:planted]
        return make_task(
            {"format": "json"},
            {
                "type": "findings",
                "planted": [
                    {"id": i, "file": "classes/A.cls", "component": i, "class": "injection"}
                    for i in ids
                ],
                "guarded": [
                    {"file": "classes/B.cls", "component": "search"},
                    {"file": "permissionsets/P.xml", "component": ["Email__c", "Phone__c"]},
                    {"file": "pages/Done.page"},
                ],
            },
            id=task_id,
            suite="security",
            tags=tags or [],
            reference_output='{"findings": []}',
        )

    return _find


def test_citations_are_counted_whatever_the_answer_scored():
    cases = [
        {"passed": True, "checks": _checks(("answer", True, ""), ("source", True, "cited x"))},
        {"passed": True, "checks": _checks(("answer", True, ""), ("source", False, "no source"))},
        {"passed": False, "checks": _checks(("answer", False, ""), ("source", True, "cited y"))},
        {"passed": True, "checks": _checks(("tests", True, ""))},
        {"passed": False, "checks": None},
    ]
    assert citations(cases) == {"right": 2, "n": 3, "rate": 0.6667}
    assert citations(cases[3:]) == {}, "no answer had to cite a page"


def test_recall_and_false_positives_are_counted_over_what_each_task_marks(find):
    tasks = {"security-find-a": find("security-find-a")}
    named = (
        "3 reported: classes/b.cls#search (injection); permissionsets/p.xml#email__c "
        "(access-control); pages/done.page#apex:outputtext (client-side)"
    )
    cases = [
        # Both found, nothing named: the answer passes.
        {
            "task_id": "security-find-a",
            "checks": _checks(
                ("found:sqli", True, ""), ("found:idor", True, ""), ("guarded", True, "")
            ),
        },
        # One found, and three look-alikes named, two of them in the same guarded entry's list.
        {
            "task_id": "security-find-a",
            "checks": _checks(
                ("found:sqli", True, ""),
                ("found:idor", False, "not reported"),
                ("guarded", False, named),
            ),
        },
        # An answer that could not be read has no checks of its own: nothing found, nothing named.
        {"task_id": "security-find-a", "checks": _checks(("format", False, "expected JSON"))},
        # Another grader's task is not counted.
        {"task_id": "apex-x", "checks": _checks(("found:sqli", True, ""))},
    ]

    s = security(cases, tasks, {})

    assert s["recall"] == {"right": 3, "n": 6, "rate": 0.5}
    # Four look-alikes marked per answer: the method, the two fields, the page.
    assert s["false_positives"] == {"right": 3, "n": 12, "rate": 0.25}
    assert s["pairs"] == {"right": 0, "n": 0, "rate": None}


def test_two_findings_on_one_whole_file_look_alike_name_it_once(find):
    tasks = {"security-find-a": find("security-find-a")}
    one, two = (
        "pages/done.page#apex:outputtext (client-side)",
        "pages/done.page#script (client-side)",
    )
    named = f"2 reported: {one}; {two}"
    cases = [{"task_id": "security-find-a", "checks": _checks(("guarded", False, named))}]

    assert security(cases, tasks, {})["false_positives"] == {"right": 1, "n": 4, "rate": 0.25}


def test_a_listing_cut_short_counts_what_can_be_read(find):
    tasks = {"security-find-a": find("security-find-a")}
    named = "9 reported: classes/b.cls#search (injection); permissionsets/p.xml#phone__c (acc"
    cases = [{"task_id": "security-find-a", "checks": _checks(("guarded", False, named))}]

    assert security(cases, tasks, {})["false_positives"]["right"] == 1


def test_a_group_of_twins_counts_only_when_every_version_passed(find):
    tasks = {
        "v1": find("v1", ["find", "twin:v2", "twin:clean"]),
        "v2": find("v2", ["twin:v1"]),
        "clean": find("clean", ["twin:v1"], planted=0),
        "pp": find("pp", ["twin:qq"]),
        "qq": find("qq", ["twin:pp", "twin:gone"]),
        "alone": find("alone"),
        "half": find("half", ["twin:ungraded"]),
        "ungraded": find("ungraded", ["twin:half"]),
    }
    assert twin_groups(tasks.values()) == [
        frozenset({"v1", "v2", "clean"}),
        frozenset({"half", "ungraded"}),
        frozenset({"pp", "qq"}),
    ]
    per_task = {"v1": 1.0, "v2": 1.0, "clean": 1.0, "pp": 1.0, "qq": 0.0, "alone": 1.0, "half": 1.0}

    assert security([], tasks, per_task)["pairs"] == {"right": 1, "n": 2, "rate": 0.5}
    per_task["clean"] = 0.5
    assert security([], tasks, per_task)["pairs"]["right"] == 0, "one of two samples failed"


def test_an_entry_without_findings_tasks_or_twins_reports_nothing(make_task):
    tasks = {"a-0": make_task({"format": "text"}, id="a-0", suite="a")}
    assert (
        security([{"task_id": "a-0", "checks": _checks(("answer", True, ""))}], tasks, {"a-0": 1.0})
        == {}
    )
