"""Oracle validation: every task must be solvable and its grader must discriminate.

For each task:
- the prompt, files included, must fit the smallest context a configuration has,
- the reference output must pass the grader,
- an empty reply must fail,
- every negative output must fail,
- a key that claims what a system does must be confirmed by an org (``forcebench.proof``).
Tasks whose requirements (org, jest, network) are unavailable are reported as skipped.

Only the task authors' own outputs are graded here, never model output, so LWC Jest tests may
run inside ``lwc.authored_answers()``, outside the offline grading container (``forcebench
validate --no-org`` in CI). ``make validate`` does not need that: it validates the LWC suite in
the offline container, where the authors' outputs are graded exactly as model answers are
(``authored=False``).
"""

import asyncio
import contextlib
from collections.abc import Callable
from dataclasses import dataclass, field

from forcebench.answers import MAX_PROMPT_CHARS, SYSTEM_PROMPT, extract, render_prompt
from forcebench.graders import Grade, GradeEnv, TaskError, get_grader, grade
from forcebench.graders.lwc import authored_answers
from forcebench.proof import proof_of, prove
from forcebench.tasks import Task


@dataclass
class TaskValidation:
    task: Task
    problems: list[str] = field(default_factory=list)
    skipped: str | None = None
    reference: Grade | None = None
    # Why each negative output fails, in order: a negative that fails for another reason than
    # the one it was written for tests nothing, and only its author can tell (`validate -v`).
    negatives: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems


def _report(task: Task, g: Grade) -> str:
    """What the grader said, for a public task; for a private one only how many checks failed.

    The grader's report quotes gold answers and hidden tests (`forcebench private check` writes them
    to a file in the pool).
    """
    if task.visibility == "private":
        return f"{sum(not c.passed for c in g.checks)} of {len(g.checks)} checks fail"
    return g.summary()


def _infra(task: Task, g: Grade) -> str:
    """An infrastructure error, with its message for a public task only.

    The message can quote the org's output about the task's hidden files.
    """
    return "infra error" if task.visibility == "private" else f"infra error: {g.infra_error}"


def _clean(g: Grade) -> bool:
    """Whether a task's own correct answer passes every check.

    Checks that are only reported count here too (the citation of a docs answer): otherwise
    nothing would hold the task's patterns to its own answers.
    """
    return g.passed and all(c.passed for c in g.checks)


async def validate_task(task: Task, env: GradeEnv) -> TaskValidation:
    tv = TaskValidation(task=task)
    try:
        get_grader(task.grader.type)
    except KeyError as e:
        tv.problems.append(str(e))
        return tv
    size = len(SYSTEM_PROMPT) + len(render_prompt(task))
    if size > MAX_PROMPT_CHARS:
        tv.problems.append(
            f"the prompt is {size:,} characters with its files; the most is {MAX_PROMPT_CHARS:,}"
        )
    ref = await grade(task, extract(task, task.reference_output), env)
    tv.reference = ref
    if ref.skipped:
        tv.skipped = ref.skipped
        return tv
    if ref.infra_error:
        tv.problems.append(f"reference: {_infra(task, ref)}")
        return tv
    if not _clean(ref):
        tv.problems.append(f"reference output fails: {_report(task, ref)}")
    empty = await grade(task, extract(task, ""), env)
    if empty.passed:
        tv.problems.append("empty reply passes")
    for i, alt in enumerate(task.alternative_outputs):
        g = await grade(task, extract(task, alt), env)
        if g.infra_error:
            tv.problems.append(f"alternative #{i + 1}: {_infra(task, g)}")
        elif not _clean(g):
            tv.problems.append(f"alternative #{i + 1} fails: {_report(task, g)}")
    for i, neg in enumerate(task.negative_outputs):
        g = await grade(task, extract(task, neg), env)
        if g.infra_error:
            tv.problems.append(f"negative #{i + 1}: {_infra(task, g)}")
        elif g.passed:
            tv.problems.append(f"negative #{i + 1} passes (grader does not discriminate)")
        else:
            tv.negatives.append(_report(task, g))
    if proof_of(task) is not None and not tv.problems:
        try:
            proof = await prove(task, env)
        except TaskError as e:
            tv.problems.append(str(e))
            return tv
        if proof.skipped:
            # Graded without an org, proven only with one.
            tv.skipped = f"{proof.skipped}, which the proof of the key needs"
        elif proof.infra_error:
            tv.problems.append(f"proof: {_infra(task, proof)}")
        elif not proof.passed:
            tv.problems.append(f"the org does not confirm the key: {_report(task, proof)}")
    return tv


async def validate_tasks(
    tasks: list[Task],
    env: GradeEnv,
    concurrency: int = 8,
    on_done: Callable[[TaskValidation], None] | None = None,
    *,
    authored: bool = True,
) -> list[TaskValidation]:
    """Validate tasks.

    With ``authored`` (the default) every grade runs inside ``lwc.authored_answers()``; without it,
    LWC answers go through the same offline checks as model answers (and are skipped wherever those
    fail).
    """
    sem = asyncio.Semaphore(concurrency)

    async def one(t: Task) -> TaskValidation:
        async with sem:
            tv = await validate_task(t, env)
        if on_done:
            on_done(tv)
        return tv

    # Every grade below is of an authored output (reference, empty, alternative, negative).
    with authored_answers() if authored else contextlib.nullcontext():
        return await asyncio.gather(*(one(t) for t in tasks))
