"""The ``findings`` grader: every planted flaw found, no guarded look-alike named."""

import asyncio
import json

import pytest

from forcebench.answers import extract
from forcebench.graders import Grade, GradeEnv, grade
from forcebench.graders.findings import norm_component, norm_file


ENV = GradeEnv(orgs={}, network=False)
QUOTES = "force-app/main/default/classes/QuoteSearch.cls"
ORDERS = "force-app/main/default/classes/OrderSearch.cls"
PANEL = "force-app/main/default/lwc/notePanel/notePanel.html"
GRADER = {
    "type": "findings",
    "planted": [
        {"id": "soql-term", "file": QUOTES, "component": ["search", "buildFilter"],
         "class": "injection"},
        {"id": "rich-text", "file": PANEL, "class": "client-side", "also": ["injection"]},
    ],
    "guarded": [{"file": ORDERS, "component": "search"}],
}  # fmt: skip
BOTH = [
    {"file": QUOTES, "component": "search", "class": "injection"},
    {"file": PANEL, "component": "lightning-formatted-rich-text", "class": "client-side"},
]


@pytest.fixture
def task(make_task):
    def _task(**grader):
        return make_task({"format": "json"}, {**GRADER, **grader})

    return _task


def _grade(task, findings) -> Grade:
    value = findings if isinstance(findings, str) else json.dumps({"findings": findings})
    return asyncio.run(grade(task, extract(task, f"```json\n{value}\n```"), ENV))


def _checks(g: Grade) -> dict[str, bool]:
    return {c.name: c.passed for c in g.checks}


def test_every_planted_flaw_found_and_no_look_alike_named_passes(task):
    g = _grade(task(), BOTH)
    assert g.passed
    assert _checks(g) == {
        "found:soql-term": True, "found:rich-text": True, "guarded": True, "unlisted": True,
    }  # fmt: skip


@pytest.mark.parametrize(
    ("file", "component", "cls"),
    [
        ("classes/QuoteSearch.cls", "QuoteSearch.search(String term)", "Injection"),
        ("./force-app/main/default/classes/QuoteSearch.cls", "`buildFilter`", "injection"),
        ("quotesearch.cls", "QuoteSearch::search()", "injection"),
    ],
)
def test_a_place_may_be_spelled_several_ways(task, file, component, cls):
    g = _grade(task(), [{"file": file, "component": component, "class": cls}, BOTH[1]])
    assert g.passed, g.summary()


def test_an_also_class_counts_and_a_place_without_components_is_the_whole_file(task):
    panel = {"file": "notePanel.html", "component": "anything", "class": "injection"}
    assert _grade(task(), [BOTH[0], panel]).passed


def test_a_missed_flaw_fails_and_says_how(task):
    g = _grade(task(), [BOTH[0]])
    assert not g.passed
    assert _checks(g)["found:rich-text"] is False
    assert "not reported" in g.summary()
    # the right place with the wrong class is a miss, not a false positive
    g = _grade(task(), [{**BOTH[0], "class": "access-control"}, BOTH[1]])
    assert _checks(g) == {
        "found:soql-term": False, "found:rich-text": True, "guarded": True, "unlisted": True,
    }  # fmt: skip
    assert "reported as access-control" in g.summary()
    # another method of the right file is not the flaw
    g = _grade(task(), [{**BOTH[0], "component": "format"}, BOTH[1]])
    assert _checks(g)["found:soql-term"] is False
    assert _checks(g)["unlisted"] is False


def test_naming_a_look_alike_fails_whatever_class_it_is_given(task):
    for cls in ("injection", "access-control"):
        g = _grade(task(), [*BOTH, {"file": ORDERS, "component": "search", "class": cls}])
        assert not g.passed
        assert _checks(g)["guarded"] is False
        assert "1 reported: force-app/main/default/classes/ordersearch.cls#search" in g.summary()


def test_an_unlisted_finding_is_recorded_and_decides_only_a_strict_task(task):
    extra = {"file": ORDERS, "component": "format", "class": "secrets-crypto"}
    g = _grade(task(), [*BOTH, extra])
    assert g.passed
    assert g.score == 1.0
    assert _checks(g)["unlisted"] is False
    assert not _grade(task(strict=True), [*BOTH, extra]).passed
    assert _grade(task(strict=True), BOTH).passed


def test_a_package_with_no_flaw_passes_on_an_empty_list(task):
    clean = task(planted=[], guarded=[{"file": QUOTES, "component": "search"}])
    assert _grade(clean, []).passed
    assert not _grade(clean, [BOTH[0]]).passed
    # reporting nothing where a flaw was planted fails
    assert not _grade(task(), []).passed


@pytest.mark.parametrize(
    ("answer", "problem"),
    [
        ("[]", "expected"),
        ('{"findings": "none"}', "expected"),
        ('{"findings": ["QuoteSearch.search"]}', "not an object"),
        ('{"findings": [{"file": "QuoteSearch.cls", "class": "injection"}]}', "component"),
        (json.dumps({"findings": [{**BOTH[0], "class": "sql"}]}), "not one of"),
    ],
)
def test_an_answer_in_another_shape_fails_its_format(task, answer, problem):
    g = _grade(task(), answer)
    assert not g.passed
    assert g.checks[0].name == "format"
    assert problem in g.checks[0].detail


@pytest.mark.parametrize(
    "grader",
    [
        {"guarded": []},
        {"planted": [{"file": QUOTES, "class": "injection"}]},
        {"planted": [{"id": "a", "file": QUOTES, "class": "sql"}]},
        {"planted": [{"id": "a", "class": "injection"}]},
    ],
)
def test_a_task_written_wrongly_is_an_infra_error_never_a_failed_answer(task, grader):
    g = _grade(task(**grader), BOTH)
    assert g.infra_error
    assert "findings:" in g.infra_error


def test_normalisation():
    assert norm_file(".\\classes\\Quote.cls") == "classes/quote.cls"
    assert norm_component("apex:outputText") == "apex:outputtext"
    assert norm_component(" Quote.Inner.run ( String a ) ") == "run"
