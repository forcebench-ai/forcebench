"""A key that claims what a system does is confirmed by an org (the deploy is faked here)."""

import asyncio

import pytest

from forcebench.answers import MAX_PROMPT_CHARS
from forcebench.graders import GradeEnv
from forcebench.graders import org as org_grader
from forcebench.validate import validate_task


TRIGGER = "force-app/main/default/triggers/Tier.trigger"
TEST = "force-app/main/default/classes/FB_TierProofTest.cls"
PROOF = {
    "tests": ["FB_TierProofTest"],
    "files": {TEST: "@IsTest class FB_TierProofTest { /* Assert.areEqual({{answer}}, tier); */ }"},
}


@pytest.fixture
def deploys(monkeypatch):
    """The projects deployed, as {path: content}, and a switch that makes the proof's test fail."""
    seen: list[dict[str, str]] = []
    state = {"fail": False}

    async def fake_sf_json(*args, cwd=None, timeout=1800):  # noqa: ASYNC109 (sf_json's signature)
        assert cwd is not None
        seen.append({str(p.relative_to(cwd)): p.read_text() for p in cwd.rglob("*") if p.is_file()})
        fails = [
            {"name": "FB_TierProofTest", "methodName": "t", "message": "Expected: 3, Actual: 2"}
        ]
        return {
            "status": 1 if state["fail"] else 0,
            "result": {
                "status": "Failed" if state["fail"] else "Succeeded",
                "success": not state["fail"],
                "details": {
                    "componentFailures": [],
                    "runTestResult": {
                        "numTestsRun": 1,
                        "failures": fails if state["fail"] else [],
                        "successes": [],
                    },
                },
            },
        }

    monkeypatch.setattr(org_grader, "sf_json", fake_sf_json)
    return seen, state


@pytest.fixture
def task(make_task):
    def _task(proof=PROOF, key=None):
        params = {"type": "short_answer", **(key or {"numeric": {"value": 3}})}
        if proof is not None:
            params["proof"] = proof
        return make_task(
            {"format": "text"},
            params,
            context_files={
                TRIGGER: "trigger Tier on Account (before insert) {}",
                "logs/run.log": "x",
            },
            reference_output="Answer: 3",
            negative_outputs=["Answer: 2"],
        )

    return _task


def _validate(task, tmp_path, orgs=("fb-test",)):
    env = GradeEnv(orgs={"base": list(orgs)} if orgs else {}, work_dir=tmp_path)
    return asyncio.run(validate_task(task, env))


def test_the_proof_deploys_the_files_shown_and_asserts_the_key(task, tmp_path, deploys):
    seen, _ = deploys
    tv = _validate(task(), tmp_path)
    assert tv.ok
    assert tv.skipped is None
    (project,) = seen
    assert "Assert.areEqual(3, tier)" in project[TEST]
    assert TRIGGER in project
    assert not any(p.endswith("run.log") for p in project), "only force-app files are deployed"


def test_a_key_the_org_does_not_confirm_fails_validation(task, tmp_path, deploys):
    _, state = deploys
    state["fail"] = True
    tv = _validate(task(), tmp_path)
    assert not tv.ok
    assert "the org does not confirm the key" in tv.problems[0]
    assert "Expected: 3, Actual: 2" in tv.problems[0]


def test_without_an_org_the_task_is_skipped_once_its_answers_grade(task, tmp_path, deploys):
    seen, _ = deploys
    tv = _validate(task(), tmp_path, orgs=())
    assert tv.ok
    assert "proof of the key" in (tv.skipped or "")
    assert seen == []
    # a wrong reference is a problem with or without an org, and is not hidden behind the skip
    wrong = task()
    wrong.reference_output = "Answer: 2"
    tv = _validate(wrong, tmp_path, orgs=())
    assert not tv.ok
    assert tv.skipped is None


@pytest.mark.parametrize(
    ("grader", "key"),
    [({"numeric": {"value": 3}}, "3"), ({"accept": ["Gold", "gold tier"]}, "Gold")],
)
def test_the_key_is_the_one_that_is_graded(task, tmp_path, deploys, grader, key):
    seen, _ = deploys
    t = task(key=grader)
    t.reference_output = f"Answer: {key}"
    assert _validate(t, tmp_path).ok
    assert f"Assert.areEqual({key}, tier)" in seen[0][TEST]


@pytest.mark.parametrize(
    "proof",
    [
        {**PROOF, "files": {TEST: "@IsTest class FB_TierProofTest { /* asserts 3 */ }"}},
        {"files": PROOF["files"]},
    ],
)
def test_a_proof_that_never_asserts_the_graded_key_is_refused(task, tmp_path, deploys, proof):
    tv = _validate(task(proof=proof), tmp_path)
    assert not tv.ok
    assert "{{answer}}" in tv.problems[0]


def test_a_task_without_a_proof_is_validated_as_before(task, tmp_path, deploys):
    seen, _ = deploys
    tv = _validate(task(proof=None), tmp_path)
    assert tv.ok
    assert tv.skipped is None
    assert seen == []


def test_a_prompt_too_long_for_the_smallest_context_fails_validation(task, tmp_path):
    long = task(proof=None)
    long.context_files = {TRIGGER: "// filler\n" * (MAX_PROMPT_CHARS // 10 + 1)}
    tv = _validate(long, tmp_path)
    assert not tv.ok
    assert "characters with its files" in tv.problems[0]


# A security review proves its planted flaws: each has an exploit test, or is said to have none.

SERVICE = "force-app/main/default/classes/Claims.cls"
EXPLOITS = "force-app/main/default/classes/FB_ClaimsExploitTest.cls"
EXPLOIT_BODY = (
    "@IsTest class FB_ClaimsExploitTest {\n"
    "    @IsTest static void anyoneApproves() {}\n"
    "    @IsTest static void withdrawChecksTheOwner() {}\n"
    "}"
)


@pytest.fixture
def review(make_task):
    def _review(proof):
        return make_task(
            {"format": "json"},
            {
                "type": "findings",
                "planted": [
                    {
                        "id": "approve",
                        "file": SERVICE,
                        "component": "approve",
                        "class": "access-control",
                    },
                    {
                        "id": "markup",
                        "file": "pages/Claim.page",
                        "component": "apex:outputText",
                        "class": "client-side",
                    },
                ],
                "guarded": [{"file": SERVICE, "component": "withdraw"}],
                "proof": proof,
            },
            context_files={SERVICE: "public class Claims {}", "pages/Claim.page": "<apex:page/>"},
            reference_output=(
                '```json\n{"findings": ['
                f'{{"file": "{SERVICE}", "component": "approve", "class": "access-control"}}, '
                '{"file": "pages/Claim.page", "component": "apex:outputText", '
                '"class": "client-side"}'
                "]}\n```"
            ),
            negative_outputs=['```json\n{"findings": []}\n```'],
        )

    return _review


REVIEW_PROOF = {
    "tests": ["FB_ClaimsExploitTest"],
    "files": {EXPLOITS: EXPLOIT_BODY},
    "exploits": {"approve": "FB_ClaimsExploitTest.anyoneApproves"},
    "not_executable": ["markup"],
}


def test_a_review_s_proof_runs_its_exploits_on_the_files_shown(review, tmp_path, deploys):
    seen, state = deploys
    assert _validate(review(REVIEW_PROOF), tmp_path).ok
    (project,) = seen
    assert project[EXPLOITS].strip() == EXPLOIT_BODY, "nothing is substituted"
    assert project[SERVICE].strip() == "public class Claims {}"
    state["fail"] = True
    tv = _validate(review(REVIEW_PROOF), tmp_path)
    assert not tv.ok
    assert "the org does not confirm" in tv.problems[0]


@pytest.mark.parametrize(
    ("change", "problem"),
    [
        ({"not_executable": []}, "no exploit for markup"),
        ({"exploits": {}}, "no exploit for approve"),
        ({"exploits": {"approve": "FB_ClaimsExploitTest.missing"}}, "is not a test it runs"),
        ({"exploits": {"approve": "FB_OtherTest.anyoneApproves"}}, "is not a test it runs"),
        ({"not_executable": ["markup", "withdraw"]}, "not planted flaws: withdraw"),
        ({"tests": []}, "needs `tests`"),
    ],
)
def test_every_planted_flaw_has_its_exploit_or_is_said_to_have_none(
    review, tmp_path, deploys, change, problem
):
    tv = _validate(review({**REVIEW_PROOF, **change}), tmp_path)
    assert not tv.ok
    assert problem in tv.problems[0]
