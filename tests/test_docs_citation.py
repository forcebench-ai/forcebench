"""The ``docs_qa`` grader: the answer decides the task, the citation is recorded beside it."""

import asyncio

import pytest

from forcebench.answers import extract
from forcebench.graders import Check, Grade, GradeEnv, grade
from forcebench.graders.basic import SOURCE_CHECK
from forcebench.tasks import all_tasks, load_suites
from forcebench.validate import validate_task


DOCS = [t for t in all_tasks(load_suites()) if t.grader.type == "docs_qa"]
ENV = GradeEnv(orgs={}, network=False)


def _grade(task, reply: str) -> Grade:
    return asyncio.run(grade(task, extract(task, reply), ENV))


def _source(g: Grade) -> Check:
    return next(c for c in g.checks if c.name == SOURCE_CHECK)


def _answer(task) -> str:
    return extract(task, task.reference_output).value or ""


def test_reported_checks_decide_nothing():
    right, wrong = Check(name="answer", passed=True), Check(name="source", passed=False)
    assert not Grade.from_checks([right, wrong]).passed
    g = Grade.from_checks([right, wrong], reported={"source"})
    assert g.passed
    assert g.score == 1.0
    assert g.checks == [right, wrong]
    # a reported check that passes can't rescue an answer, and it alone is no answer
    assert not Grade.from_checks([wrong, right], reported={"answer"}).passed
    assert not Grade.from_checks([right], reported={"answer"}).passed


@pytest.mark.parametrize("task", DOCS, ids=lambda t: t.id)
def test_a_right_answer_passes_whatever_page_it_cites(task):
    wrong_pages = task.grader.params.get("wrong_sources")
    assert wrong_pages, "every docs task names a page that must not count as its source"
    for url in wrong_pages:
        g = _grade(task, f"Answer: {_answer(task)}\nSource: {url}")
        assert g.passed
        assert not _source(g).passed, f"{url} matches the task's accepted sources"


@pytest.mark.parametrize("task", DOCS, ids=lambda t: t.id)
def test_the_reference_cites_an_accepted_page(task):
    g = _grade(task, task.reference_output)
    assert g.passed
    assert _source(g).passed


def test_a_right_answer_without_a_source_passes_and_the_record_says_so():
    task = DOCS[0]
    g = _grade(task, f"Answer: {_answer(task)}")
    assert g.passed
    assert not _source(g).passed
    assert "no Source" in _source(g).detail


@pytest.mark.parametrize("task", DOCS, ids=lambda t: t.id)
def test_a_wrong_answer_fails_with_the_right_page(task):
    page = extract(task, task.reference_output).source
    wrong = extract(task, task.negative_outputs[0]).value
    g = _grade(task, f"Answer: {wrong}\nSource: {page}")
    assert not g.passed
    assert _source(g).passed


def test_validation_holds_a_task_s_own_answers_to_their_citation():
    task = DOCS[0]
    url = task.grader.params["wrong_sources"][0]
    broken = task.model_copy(update={"reference_output": f"Answer: {_answer(task)}\nSource: {url}"})
    assert asyncio.run(validate_task(task, ENV)).ok
    tv = asyncio.run(validate_task(broken, ENV))
    assert not tv.ok
    assert any("reference output fails" in p and "source" in p for p in tv.problems)
