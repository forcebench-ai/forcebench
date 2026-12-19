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
"""

from typing import Any

from forcebench.answers import Answer
from forcebench.graders import Grade, GradeEnv, TaskError
from forcebench.graders.org import org_deploy
from forcebench.tasks import GraderSpec, Task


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


async def prove(task: Task, env: GradeEnv) -> Grade:
    """Run the task's proof in a grader org: passed when its tests confirm the key."""
    proof = proof_of(task)
    if proof is None:
        raise TaskError("proof: the task has none")
    files: dict[str, str] = proof.get("files") or {}
    if not proof.get("tests") or not any(PLACEHOLDER in body for body in files.values()):
        raise TaskError(f"proof: it needs `tests`, and a file that asserts {PLACEHOLDER}")
    key = _key(task.grader.params, proof)
    shown = {p: c for p, c in task.context_files.items() if p.startswith("force-app/")}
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
