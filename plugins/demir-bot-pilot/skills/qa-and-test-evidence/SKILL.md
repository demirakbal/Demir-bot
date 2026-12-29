---
name: qa-and-test-evidence
description: "Plan or run scoped verification, reproduce defects or assess test evidence when requested."
---

# QA and Test Evidence

1. Separate permission to design, execute and repair. Record the version, environment, exact inputs, oracle and actual outcome for each authorized run. Preserve failures and unknowns.

2. For recorded failures use visual-debugging. Replay the shortest steps independently and compare the same environment after the fix. For AI failures use ai-rag-evaluation to isolate retrieval, generation and routing.

3. Check severity against user impact. A clip, a simulated trigger and a passing unit test answer different questions. Specify the boundary each one covers.

Follow the [execution scope](../demir-bot/references/execution-scope.md).

## Procedure

A focused adaptation of test-automator with Demir's course evidence practices. See [Sources and adaptation](#sources-and-adaptation). No scanners, browser helpers or paid test services are bundled or assumed installed.

For implementation completion, follow the coordinator’s [verification recommendation contract](../demir-bot/references/delivery.md#recommend-verification-after-implementation). Recommend relevant verification without starting this QA workflow, writing tests or running checks unless explicitly requested. Reuse existing execution authority when present; a suggestion alone is not permission. The recommendation should explain the useful next check and its purpose, not create an unsolicited test plan.

1. Read relevant requirements, changed behavior, existing tests and configured commands. Search targeted files first. Identify risks, affected dependencies and real versus mocked boundaries. Reuse the project stack; do not automatically install frameworks or rewrite CI.
2. Choose the smallest sufficient test strategy. Use unit tests for logic, integration/contract tests for boundaries, real persistence/artifact tests for those claims, and system/acceptance checks for user outcomes. Use references/test-design.md for applicable techniques. Derive expected results from requirements and independent reasoning, not merely copying the implementation.
3. Implement tests when authorized and useful. Assert observable behavior with deterministic, isolated fixtures and cleanup. For meaningful bug fixes demonstrate the regression fails for the right reason before the fix where feasible. Reuse existing TDD/debugging workflows when relevant without duplicating ceremony. Never weaken assertions or delete failing tests just to obtain green results.
4. Execute checks only when explicitly requested, in an appropriate environment and within that scope. Writing tests does not authorize running them; running tests does not authorize fixes or reruns. Required gates remain unmet if execution is not authorized. Do not run destructive database operations, production load/chaos tests, paid services or external messages without applicable authorization. Use synthetic/sanitized data and avoid secrets in artifacts.
5. Inspect exit codes, results, assertion scope and artifacts. Diagnose failures rather than assuming product bugs or infrastructure errors. Preserve failure/retest history. Do not treat retries or self-healing selectors as permission to hide regressions. If execution is unavailable, explicitly mark checks not run.
6. Report changed tests, commands, actual outcomes, coverage boundaries and unresolved risk. Use [Execution and coverage evidence](#execution-and-coverage-evidence) for formal reports and coverage claims; concise results suffice for ordinary changes. Tests passing does not establish deployment readiness, stakeholder acceptance or security outside the assessed scope.

Use requirements-and-traceability for substantial criterion ambiguity and documentation-and-adrs for separate document maintenance. Do not recursively invoke Demir Bot or load all specialists. Refactoring remains conditional on a concrete benefit. If no additional test provides meaningful confidence, explain that rather than adding implementation-mirroring tests.

For explicitly requested Demir Bot routing or workflow evaluation, read references/demir-bot-evaluation.md. No evaluation is triggered by skill installation or ordinary coding work.

For a demonstrated gap in a project's testing practice, use [stack-specific recipe selection](references/test-design.md#stack-specific-recipe-selection). Reuse existing QA and applicable Superpowers workflows before adding pytest, JavaScript/TypeScript or React detail. No new recipe is warranted solely by a roadmap label or desired coverage percentage.

For requested project E2E or accessibility testing, reuse [project E2E and accessibility scope](references/test-design.md#project-e2e-and-accessibility-scope) and the frontend specialist. Establish actual browser access and selected user/error flows; neither tooling availability nor automated findings establish complete accessibility coverage.

For explicitly requested XCTest guidance or authorised XCTest work, use [XCTest patterns](references/swift-testing-patterns.md#xctest-patterns) for fixture ownership, async completion and meaningful assertions. Instruction maintenance does not authorise writing fixtures/tests or executing them.

For Swift Testing guidance or authorised work in a supported project, use [Swift Testing patterns](references/swift-testing-patterns.md) for parameterisation, traits and concurrency. Reuse existing XCTest principles without requiring a framework migration.

For focused iOS UI-testing guidance, use [UI test patterns](references/ui-test-patterns.md) for stable identifiers, observable asynchronous states and process/data isolation. Reuse XCTest and accessibility guidance; instruction work does not authorise test creation or app launches.

For a concrete visual regression risk, use [Snapshot-testing guidance](references/ui-test-patterns.md#snapshot-testing-guidance) for controlled rendering conditions, comparison limits and explicit baseline approval. Guidance maintenance does not authorise captures, test creation or baseline updates.

For selected visual/Windows E2E/fuzz/mutation/load/fault risks, use [advanced modes](#advanced-modes-with-explicit-containment). It owns target/oracle/containment and written-only status; no advanced campaign is activated by a roadmap label.

For explicitly requested plugin structural checks, use [the scoped repository suite](https://github.com/demirakbal/Demir-bot/blob/main/tests/README.md). It covers the local manifest contract, metadata, names, explicit local links, routing targets and inventory with synthetic negative cases. Writing or installing this suite does not authorize executing it; it is not host-schema certification or behavioral evidence.

For an explicitly requested independent source review, use [bounded review](#bounded-independent-review). Define one immutable subject, minimal context and findings-only return; do not delegate or execute checks by default.

For a requested gate strategy or skip decision, use [opt-in gate tiers](#opt-in-check-tiers-and-skip-policy). Select by actual risk, preserve required gates and distinguish not-run/blocked/skipped from passed.

## Execution and coverage evidence

Ordinary output: command, revision/state, result, behavior assessed, limitations. Formal record:

`requirement/revision | test ID/assertion | run ID | actor | fixture/preconditions | level and mocked/real boundary | command/steps | expected | actual | status | environment/date | evidence | defect/retest`

Use planned, not implemented, not run, blocked, passed, failed, explicitly waived and excluded accurately. Retain historical runs with a latest-status view. Do not fabricate participants, approvals, dates or evidence paths. A plan, filename, screenshot, lint pass or green quality gate is not execution proof. If actual results contradict a required step, flag failure or a documented approved requirement change.

Separate code coverage, mapped requirements, assertion coverage, executed verification and acceptance. Record numerator/denominator, eligible scope, revision and justified exclusions. For 102 total requirements with 4 excluded, eligible count is 98; exclusions are not passes. Unknown numerator is unknown; zero eligible means N/A. Multiple requirements need corresponding assertions, not a shared filename.

For line/branch/function coverage inspect report generation/import, source/test classification and matching revision. Missing reports differ from measured zero. Comparable before/after scans require matching tool/version, rules, scope and exclusions. Do not weaken gates or exclusions to improve metrics. High coverage can coexist with weak assertions.

For relevant detailed course examples, resolve the active private profile and read course-evidence/qa-and-test-evidence/references/evidence.md. Generalize unique acceptance IDs, identifiable personas, comparable baselines and honest failed/retest states; never copy course-specific stacks or limits.

## Opt-in check tiers and skip policy

Use for an explicitly requested check strategy or release-gate decision. Reuse the actual project's configured checks and requirements. Tier names describe work scope; they never authorize execution or override Demir's separate write/run/fix permissions. Do not install on-save hooks, pre-commit hooks, CI triggers or an automatic test loop.

| Tier | Select only relevant evidence | Boundary |
|---|---|---|
| Cheap/local | Focused pure logic or structural checks for the changed contract, using existing deterministic fixtures | No network, real credentials or broad environment mutation; source inspection alone is not a passed check. |
| Boundary/integration | The selected real interface/persistence/export or client/provider boundary with isolated data | Name the actual environment and side effects, setup/cleanup owner, allowed resources and expected failure/recovery behavior. |
| Release | Named candidate against required installation, upgrade, privacy, licensing, critical-flow and recovery gates | Candidate/environment-specific evidence; no public release or production operation follows merely from passing. |

Choose checks from the changed behavior and plausible regression, not a quota or desired coverage percentage. Reuse earlier valid evidence only if its artifact/configuration/dependency and relevant assumptions still match. A small harmless prose edit may need source readback only; do not run unrelated tests to fill a tier. Conversely, a critical boundary change cannot be called ready because cheap checks alone passed.

For each applicable gate, record required/optional, source of requirement, planned scope, written/not-run/passed/failed/blocked/skipped state, actual evidence/version and owner. A skipped gate names the reason and consequence: not applicable, explicitly deferred, unavailable environment or outside execution authority. “Not run” is not a pass or a waiver. Preserve mandatory gates; missing permission leaves readiness unconfirmed rather than silently disabling them. User-approved risk acceptance must identify the actual scope; do not infer it from silence.

A request to read a roadmap authorizes no checks. A request to verify one change covers the selected checks and environment. Confirm the scope before repairs or broader testing.

## Bounded independent review

Use only when an independent/fresh-context review is explicitly requested. Ordinary implementation does not authorize a reviewer agent, another model call, tests or automatic fixes. A plan describing reviewers does not launch them. If fresh-context execution is unsupported, report that limitation; an inline self-review must not be labeled independent.

Choose one bounded scope appropriate to the request: quick review of a small changed flow; focused review of a named risk/interface; or release review of a named immutable candidate against its stated gates. These are depth choices, not automatic stages or a requirement to review every edit. Identify the requested deliverable, changed files/diff, acceptance criteria, relevant surrounding contracts and explicit exclusions. Pin the diff/base or supplied artifact identity so later edits do not silently change the subject.

Use context guidance's existing compact handoff format. Supply only the selected diff, independently derived acceptance criteria, necessary source locators and restrictions. Keep secrets, irrelevant history and the implementer's preferred conclusion out of the packet. Give one review assignment and a stop condition; no recursive delegation, reviewer swarm, repeated scoring or consensus loop. A source review does not authorize execution even if a standard reviewer template asks for it.

Return actionable findings with exact file/line or artifact locator, concrete trigger, observed source/evidence, effect, confidence/uncertainty and a minimal correction direction. Distinguish defects from preference and missing execution evidence. “No findings within this scope” does not mean all behavior is correct. Findings are not fixes; the implementer assesses them against the actual contract and changes source only under applicable fix authority. Do not manufacture a defect to justify the reviewer.

Where actual metadata exists, report review setup/context loading, dispatch/wait/review elapsed time, retries and model usage separately from implementation. Do not infer token savings or speed from a shorter review response. Record the inspected version and material limitations in the existing task/roadmap record rather than creating another review database.

Acceptance example: an explicitly requested review of one parser returns source-backed malformed-input findings without editing or running it. No-action case: adding a documentation link does not dispatch a reviewer. This item implements the reusable protocol only; no reviewer was dispatched, no independent review result was produced and no tests/model evaluations ran.

## Advanced modes with explicit containment

Use only for a named risk and selected project/target. Ordinary implementation does not start these modes. The current legacy assignment authorizes writing checks, not running tests/builds, installing runners or updating baselines.

| Mode | Required target/oracle | Containment, failure and interpretation |
| --- | --- | --- |
| Visual/snapshot regression | Named components/viewport/theme/font/data and reviewed baseline | Deterministic render inputs and explicit tolerance; inspect differences instead of blindly replacing snapshots. A pixel pass is not usability/accessibility proof. Reuse [Snapshot-testing guidance](references/ui-test-patterns.md#snapshot-testing-guidance). |
| Windows desktop E2E | Actual Windows app/runtime, selected user/error flows and stable selectors | Isolated disposable account/data, known app state, cancellation and cleanup. Local Mac source does not establish Windows execution. No broad desktop access implied. |
| Fuzzing | Bounded parser/API input model, invariant/oracle, seed and case/time/resource limits | Use synthetic inputs in an isolated target, retain minimal failing seeds, stop on limits/crashes; do not fuzz live external accounts. Invalid inputs must fail predictably without leaking raw payloads. |
| Mutation | Selected code scope, existing meaningful assertions and operator/time bound | Surviving mutants are clues, not automatic test failures. Preserve original source and distinguish equivalent/unreachable changes; do not rewrite production behavior to improve a score. |
| Load/performance | Actual workload, resource envelope and baseline/error criteria | Explicit isolated target, concurrency/ramp/duration and stop threshold; record latency distribution, throughput, saturation and errors. No production traffic or paid resource load without corresponding authority. |
| Fault injection | Named failure boundary and expected recovery/idempotency behavior | Inject only an isolated synthetic transport/storage fault. Define cancellation, cleanup, partial/uncertain state and retry bound before execution; do not break live infrastructure or treat retries as successful recovery. |

Choose the smallest mode that can resolve the actual risk; a broad advanced suite is not a prerequisite for a small edit. Record environment, revision, oracle, actual case count/seeds/limits and retained failures when a run is separately authorized. Written cases are NOT RUN until observed; no percentages or benchmark claims from fixture presence.

### Current local-tool cases

The [offline helper tests](https://github.com/demirakbal/Demir-bot/blob/main/tests/test_local_tools.py) cover stale evidence, malformed input, duplicate reservations and uncertain delivery. They use isolated files and simulated events.

Actual project-specific advanced campaigns still require their named application, environment and oracle. For example, a future authorized notification transport-fault case can inject a timeout and assert uncertain state prevents automatic resend; it must not send a real message. No-action case: saving a skill's Markdown does not launch these checks.

## Sources and adaptation

Inspected with Firecrawl 2026-09-21:
- Foundation: https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/test-automator/SKILL.md — useful risk-based strategy, isolation, framework breadth and reporting concepts, but primarily a capability catalog. Substantially condensed and extended here. MIT attribution retained in LICENSE. Referenced implementation-playbook URL returned 404; no dependency on it is retained.
- Alternative: https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/testing-qa/SKILL.md — broad multi-skill orchestration, fixed test mix and >80% gate; not imported wholesale.
- Alternative: https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/webapp-testing/SKILL.md — local browser focus and assumed helper scripts, insufficient for whole-project evidence. No scripts imported; mandatory networkidle/fixed-wait advice not retained.

Added course-derived execution states, requirement/assertion links, mocked versus real boundaries, actual export inspection, comparable scan baselines and proportional testing. Existing Superpowers workflows can supply TDD/debugging when available. Inspected instructions are not proof of extensive upstream testing. Live source branches may change.
