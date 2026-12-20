# Roadmap

Forcebench aims to be the reference for how well AI models do Salesforce engineering, built
in the open so the Salesforce community can check it, extend it and trust it.

## v0.1 — foundations (now)

- Fifteen suites: Apex, governor limits & pushback, fflib enterprise patterns, Trigger Actions
  Framework, LWC, NPSP, Flow, SOQL, permissions & access, packaging (unlocked/2GP/1GP), CI/CD,
  Salesforce CLI, scratch org definitions, Salesforce APIs, Salesforce docs.
- Execution-first grading: check-only deploys with hidden Apex tests in scratch orgs, hidden
  Jest tests for LWC, result-set comparison for SOQL, the real `sf` manifest for CLI commands.
- Oracle validation for every task (reference and alternatives pass, negatives and empty
  replies fail).
- First results: open-weight models run locally, across quantisations and reasoning-effort
  levels, published at [forcebench.ai](https://forcebench.ai) with 95% confidence intervals.

## Known limitations of v0.1 (planned for v0.2)

What the first results showed about the task set:

- **Docs scores mix two skills.** The `docs` suite passed a task only when both the answer and
  the cited page were right, so a correct answer with a poor citation scored the same as a
  wrong answer. Since December 2026 the answer decides the task and the citation is recorded
  beside it.
- **Flow tasks mostly test flow XML plumbing.** Most Flow tasks ask for hand-written flow
  metadata, so they measure how well a model writes Flow XML more than whether it chooses and
  designs the right automation, and 12% of Flow answers run out of the output budget before
  answering. The suite will be reviewed with that in mind.
- **Difficulty labels are miscalibrated.** Some tasks labelled easy pass for no configuration,
  and the lite subset, which is stratified by these labels, inherits the error.
- **Some tasks give little signal.** v0.3.0 retired the 66 that most configurations passed
  (docs/methodology.md, section 8). The tasks new in v0.3.0 are to be judged by the same rule
  once the wider board has answered them.
- **A third of tasks pass for no configuration so far.** Some are hard; some may still be
  unfair or broken (the TAF and NPSP tasks were fixed for unstated API names after the first
  runs). Frontier anchor models are needed to tell hard tasks from broken ones.

The last three are what the task calibration in v0.2 (below) addresses.

## v0.2 — more signal, less noise

- **Private held-out split** to detect contamination and over-fitting to public tasks.
- **Frontier reference models** (hosted APIs) alongside open weights.
- **Repeated samples** (n ≥ 3) per task for tighter intervals and pass@k.
- **Task calibration**: recalibrate difficulty labels from results and regenerate lite;
  review tasks that every configuration or none passes against the frontier reference models;
  drop tasks every model passes or no model (and no human) can pass; grow each suite towards
  40+ tasks.
- **Docs scoring**: score the answer and the citation separately (done: the answer decides
  the task, the citation is recorded with it).
- **Docs, agentic mode**: the model gets search and fetch tools restricted to official
  Salesforce documentation and must navigate to the answer and cite it.
- Community task submissions with a review checklist and maintainer validation in grader orgs.

## v0.3 — working things out, and security review

The first results of v0.2 left little room at the top: the best configuration scored 96%, because
nearly every prompt stated every fact the answer needed.

- **Investigation tasks**: a symptom, a question or a proposed change, with the deciding fact in
  the files and never in the prompt. Five families: root cause and fix, an unfamiliar framework,
  wrong premise (the `diagnose` suite), predict the outcome and impact analysis (in `apex`,
  `limits`, `flow`, `soql` and `permissions`).
- **Security review** (the `security` suite): find the flaws in a package, prove one with a
  test, fix one against hidden exploit tests, triage a scanner's report, and spot configuration
  wider than an access model. Packages come with patched versions, so reporting everything fails.
- **A skill label on every task** (recall, build, investigate), a score per skill, and a
  "stated or found" study: the same task with the deciding fact stated.
- **Seven saturated tasks retired**, and the lite subset drawn again by the difficulty results
  showed.
- Three community tasks.

## v0.4 and after

- **Declarative work**: objects, fields, validation rules, formulas, sharing and Flow designed
  and deployed, exercised by hidden tests; and CRM administration tasks.
- **Builds**: larger pieces of work across several metadata types, graded end to end.
- **Investigation with tools**: the same investigation tasks answered by an agent that can run
  Apex and queries in a scratch org while it looks.
- **Forcebench-Agent on real projects**: the model works inside an SFDX project with a scratch
  org and tools (`sf`, file edits, test runs), on issues drawn from open-source Salesforce
  projects (SWE-bench style: the fix must make hidden tests pass without breaking existing ones).

## Suite ideas beyond v0.1

- **Apex test writing**: graded by mutation testing (the model's tests must catch injected
  bugs); a first version ships in the Apex suite.
- **Metadata & configuration**: objects, fields, validation rules, formula fields, permission
  sets, sharing rules — deployed and exercised by hidden tests.
- **Integration patterns**: Platform Events, Change Data Capture, Named/External Credentials,
  retry and idempotency.
- **Agentforce**: agent topics/actions, prompt templates, grounding.
- **OmniStudio and Industries clouds**, **Data Cloud**, **Experience Cloud**.
- **Migrations**: Workflow Rules/Process Builder to Flow, Aura/Visualforce to LWC.
- **Admin judgement**: choosing between declarative and code solutions, per Salesforce's
  architect decision guides.

## Governance

- Tasks are versioned: changing what the model sees bumps a task's version and old answers to
  it are generated again; a fix to hidden tests or grader rules keeps the version and is applied
  to old answers by re-grading.
- The benchmark version changes when a suite is added or removed or tasks join the full set
  (new tasks land in batches, only with a bump); results are only comparable
  within a benchmark version. v0.1.0 is the fifteen-suite set published on 28 September 2026
  (see [methodology](methodology.md#versioning)).
- Results submitted by others are welcome if they include the full run directory; they are
  marked as self-reported until reproduced.
