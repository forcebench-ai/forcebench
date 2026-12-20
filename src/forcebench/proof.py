"""Proof by execution of a task's key.

A task that asks what a system does (a field's value after a save, how many queries run, which
limit breaks first) is answered with a short value and graded without an org. Its key must not
rest on the author's reading of the code, so the task carries a ``proof`` beside its grader
params: Apex tests that run the scenario on the files the model is shown and assert the key.
``forcebench validate`` deploys them (check-only) to a grader org; a key the org does not
confirm fails validation. Models never see the proof and their answers never need it.

grader.proof:
  files: {path: content} the tests and whatever they need that the model is not shown (field
      permissions, test data factories). ``{{answer}}`` in a file becomes the key, and at least
      one file must use it: a proof that states the value a second time proves nothing about the
      one that is graded.
  tests: [ApexTestClass, ...] run with RunSpecifiedTests.
  min_tests: how many test methods must run (default 1).
  value: what ``{{answer}}`` becomes. Default: the grader's first ``accept`` string, else its
      ``numeric`` value.
  profile: org profile (default "base").

The task's ``context_files`` under ``force-app/`` are deployed with it, as the model sees them.

A security review (the ``findings`` grader) has no value to prove but its planted flaws: that
each is a flaw at all. Its proof asserts no ``{{answer}}``; instead

  exploits: {planted id: TestClass.method} the test that exploits each planted flaw in the files
      shown, and passes because the exploit works. Tests of the guarded look-alikes, which pass
      because the same attempt fails there, need no entry.
  not_executable: [planted id, ...] the flaws no Apex test can reach (markup, a credential in
      source). Every planted flaw is in one list or the other.
"""

import re
from typing import Any

from forcebench.answers import Answer
from forcebench.graders import Grade, GradeEnv, TaskError
from forcebench.graders.org import org_deploy
from forcebench.tasks import GraderSpec, Task, shown_project


PLACEHOLDER = "{{answer}}"


def proof_of(task: Task) -> dict[str, Any] | None:
    proof = task.grader.params.get("proof")
    return proof if isinstance(proof, dict) else None


def _key(params: dict[str, Any], proof: dict[str, Any]) -> str:
    if "value" in proof:
        return str(proof["value"])
    if params.get("accept"):
        return str(params["accept"][0])
    if "numeric" in params:
        return str(params["numeric"]["value"])
    raise TaskError("proof: no key to prove (give `value`, or grade with `accept` or `numeric`)")


def _check_exploits(params: dict[str, Any], proof: dict[str, Any], files: dict[str, str]) -> None:
    """Every planted flaw of a review has its exploit test, or is said to have none."""
    exploits: dict[str, str] = proof.get("exploits") or {}
    skipped = set(proof.get("not_executable") or [])
    planted = {str(f["id"]) for f in params.get("planted") or []}
    unknown = sorted((set(exploits) | skipped) - planted)
    if unknown:
        raise TaskError(f"proof: not planted flaws: {', '.join(unknown)}")
    missing = sorted(planted - set(exploits) - skipped)
    if missing:
        raise TaskError(f"proof: no exploit for {', '.join(missing)} (or list it not_executable)")
    for flaw, test in sorted(exploits.items()):
        cls, _, method = test.partition(".")
        body = next((b for p, b in files.items() if p.endswith(f"/{cls}.cls")), "")
        if cls not in (proof.get("tests") or []) or not re.search(rf"\bvoid\s+{method}\s*\(", body):
            raise TaskError(f"proof: the exploit of {flaw} is not a test it runs: {test}")


async def prove(task: Task, env: GradeEnv) -> Grade:
    """Run the task's proof in a grader org: passed when its tests confirm the key."""
    proof = proof_of(task)
    if proof is None:
        raise TaskError("proof: the task has none")
    files: dict[str, str] = proof.get("files") or {}
    if task.grader.type == "findings":
        if not proof.get("tests"):
            raise TaskError("proof: it needs `tests`")
        _check_exploits(task.grader.params, proof, files)
        key = ""  # nothing to substitute: the tests are the claim
    elif not proof.get("tests") or not any(PLACEHOLDER in body for body in files.values()):
        raise TaskError(f"proof: it needs `tests`, and a file that asserts {PLACEHOLDER}")
    else:
        key = _key(task.grader.params, proof)
    shown = shown_project(task.context_files)
    spec = GraderSpec.model_validate(
        {
            "type": "org_deploy",
            "profile": proof.get("profile", "base"),
            "hidden_files": {
                **shown,
                **{p: c.replace(PLACEHOLDER, key) for p, c in files.items()},
            },
            "tests": list(proof["tests"]),
            "min_tests": int(proof.get("min_tests", 1)),
        }
    )
    # Nothing of an answer is deployed: the files shown and the proof are all there is.
    nothing = Answer(format=task.answer.format, text="")
    return await org_deploy(task.model_copy(update={"grader": spec}), nothing, env)
