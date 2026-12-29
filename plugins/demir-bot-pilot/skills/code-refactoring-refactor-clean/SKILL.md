---
name: code-refactoring-refactor-clean
description: "Refactor existing code within a specified boundary while preserving behavior and public interfaces."
---

Plugin pilot routing: select bundled siblings as `demir-bot-pilot:<skill-name>` from the active catalogue. Resolve file references relative to this skill directory; paths beginning with a bundled skill name are relative to the parent `skills/` directory. External provider skills remain optional and retain their own names. Do not fall back to a duplicate standalone copy silently.


# Refactor clean

Improve existing code through small, behavior-preserving changes. Adapted from a community workflow using primary sources and Demir's course lessons. This is a workflow, not a bundled scanner or a guarantee of defect-free code.

## Workflow

1. **Scope.** Read repository instructions and relevant configuration. Identify outcome, stack, touched code, callers, contracts and tests. Search first and read focused sections. Expand when dependency/risk evidence requires it; do not reread every file or reference. Recheck cached findings after revisions/configuration change.
2. **Baseline.** Inspect the diff; preserve unrelated work. Identify actual smells and consequences before choosing patterns. Run relevant existing checks only when explicitly requested. Separate inherited from introduced failures. Never invent scanner scores or results.
3. **Protect behavior.** Capture input/output, errors, ordering, duplicates, identity, mutation, authorization, persistence and transaction semantics. Resolve blocking ambiguities while continuing independent safe work. Distinguish authorized behavior changes from refactoring.
4. **Choose proportionately.** Prioritize correctness/security and costly change hotspots. Prefer the smallest useful extraction, simplification or boundary improvement. Avoid speculative frameworks, compulsory interfaces, blanket deduplication and universal size/coverage targets. Existing project gates still apply.
5. **Implement and verify.** Change in reviewable slices. Write characterization/regression tests for behavior at risk only when test creation is explicitly requested. No test scaffolding for trivial low-impact edits. Run targeted checks only when execution is explicitly requested; do not broaden beyond authorization. Preserve required gates and report unmet checks rather than bypassing them. Preserve useful encapsulation: never expose private APIs solely for a test framework.
6. **Finish.** Review the diff; update separate docs/contracts only when requested. Report changes, rationale, commands/results, remaining risks and unverified claims. Improvements require comparable before/after evidence. Mocked integration does not prove real persistence/export; green coverage does not establish complete correctness.

## Read only relevant detail

| Task | Reference |
|---|---|
| Quality audit, smells, scanners, scalability/security | [Quality review](#quality-review) |
| Behavior-sensitive changes, testing, coverage/evidence | [Testing and evidence](#testing-and-evidence) |
| Requirements, design impacts, comments and docs | [Contracts and documentation](references/contracts-and-documentation.md) |
| Course-specific evidence | [Course lessons](#optional-course-evidence) |
| Provenance and research | [Sources](#provenance) |

For tiny edits this main workflow suffices. A full audit considers every quality dimension and marks checked/not applicable/not assessed. Prefer configured project tools; explain missing analyzers rather than silently installing infrastructure. Reuse relevant available debugging/review/testing workflows without invoking every skill or duplicating their procedures. Do not delegate by default. Review findings do not authorize publishing or contacting people.

## Targeted error and type review

For a requested error/type review or a concrete risk in the touched behavior, use [error, type and recovery contracts](references/contracts-and-documentation.md#error-type-and-recovery-contracts). “This operation reports success after a failed save” or “review whether these states permit an invalid transition” are positive triggers. A cosmetic edit or a settled small change does not require an extra review pass. Use the relevant ECC-derived questions as review perspectives within the current agent, not separate worker roles; no automatic delegation or executable checks.

For relevant code reviews, examine swallowed errors, empty successful-looking fallbacks, lost error context, unawaited work and unsafe retries. Distinguish intentional cancellation/optional absence from genuine failure; do not demand noisy logging or expose sensitive payloads. Trace the actual caller/user impact before reporting a finding.

When domain invariants matter, inspect construction and mutation paths, encapsulation, validation at untrusted boundaries and whether types prevent actual invalid states. Prefer a small meaningful type change over elaborate wrappers or speculative restrictions. No numeric type-quality scores, mandatory agent pass or automatic repository-wide audit. Report location, evidence, impact, confidence and smallest useful change; fixes and tests stay within authorization.

Source history: [Targeted review provenance](#targeted-review-provenance).

## Quality review

Tie findings to location, consequence, remedy and validation. Smells are hypotheses. Prioritize impact, likelihood, change frequency and cost. Explain why an abstraction pays for itself.

| Dimension | Examine and respond |
|---|---|
| Cognitive load | Nesting, branches, hidden state, misleading names, mixed abstraction; use domain names, guard clauses and cohesive extraction |
| Maintainability | Change hotspots, fragile dependencies, ownership and setup; simplify responsibilities and contracts |
| Duplication | Repeated business knowledge; unify genuine shared rules, preserve similar code with distinct reasons to change |
| Modularity | Cohesion, coupling, cycles, fan-in/out, inappropriate inheritance, feature envy, God classes; move responsibility and improve boundaries |
| Correctness | Invariants, null/missing/empty, ordering, multiplicity, numerical behavior, errors and mutation |
| Comments/docs | Stale or redundant narration versus useful intent, constraints, units, contracts and decisions |
| Reliability | Partial failures, retries, cancellation, cleanup, idempotency, concurrency and atomicity |
| Performance/scalability | Hot paths, N+1 queries, unbounded work, memory, blocking I/O and cache invalidation; profile representative workloads |
| Security/privacy | Trust boundaries, server authorization, injection, secrets, sensitive logs and dependencies; use applicable negative tests/scanners |
| UI/accessibility | Semantics, keyboard/focus, labels, loading/error/empty states, units and chart meaning |
| Operability | Configuration, actionable errors, migrations, rollback and compatibility; avoid unnecessary infrastructure |
| Test quality | Assertions, isolation, meaningful coverage, flaky timing and behavior-to-test fit |

Use configured formatter/linter/type checker/tests/coverage/security and architecture tools. Discover commands from manifests and CI. Named language-aware analyzers may calculate cognitive/cyclomatic complexity, duplication and coupling; grep cannot supply accurate metrics. If unavailable, give qualitative findings explicitly.

For before/after comparison record revisions, dirty state, tool/version, rules, source scope, exclusions and coverage imports. Separate new/resolved/unchanged/suppressed issues. Do not weaken gates to improve scores. Missing baseline means no measured improvement claim.

Use goal → question → metric with context and interpretation. LOC, maintainability index, WMC, CBO, RFC, DIT, NOC, fan-in/out and LCOM are imperfect signals with differing definitions. Cohesion and coupling need independent assessment. Never impose global 20-line functions, 200-line classes, 3 parameters, 5 dependencies, 80/100% coverage or comment percentages. Follow justified project thresholds.

An optimization replacing nested matching pairs with an ID dictionary may discard duplicates, change ordering and return type. Preserve multiplicity and pair order; grouping into lists may help when hashing/equality assumptions hold. Producing k pairs takes at least O(k), and k may be quadratic. Verify semantics before benchmarking, including memory and mutation assumptions.

## Testing and evidence

| Level | Establishes | Does not establish alone |
|---|---|---|
| Unit | Local behavior with controlled inputs | Actual database/network/UI integration |
| Integration with doubles | Contracts against modeled dependencies | Real dependency behavior/configuration |
| Real integration | Affected mappings, constraints, transactions, permissions, migrations and contracts | Complete user workflow |
| System/E2E | Workflow across actual selected boundaries | Every environment, persona and requirement |
| Acceptance/usability | Observed stakeholder outcomes for tested actors | Broad approval or untested security/accessibility |

Choose levels by risk and architecture, not fixed percentages. Unit tests need not map one-to-one to requirements. Framework tests do not verify your application's integration. Mock uncontrolled third parties where appropriate and state boundaries honestly.

Use arrange/act/assert/cleanup, independent fixtures, deterministic clocks/seeds where needed, descriptive names and behavior assertions. Prefer semantic UI locators and condition-based waits. Avoid shared mutable state and sleeps. Clear tests may repeat setup. Test public behavior or extract meaningful units; do not expose internals solely for testing.

Consider equivalence classes; boundary values; invalid/missing/empty inputs; duplicates/order; transitions and action order; permission denial and cross-user isolation; retry/timeouts; cancellation; concurrency; partial failures; rollback. Property/metamorphic testing suits invariants and math; differential testing suits trustworthy old behavior. Mutation testing can investigate assertion weakness when justified. Do not require all techniques for every change.

Retain failed runs and defect/retest links. Fix flaky causes rather than hiding failures. Separate intentional bug fixes from behavior-preserving changes. If actual results contradict a required step, flag failure or an explicitly approved requirement change; never silently pass.

Report line/branch/function coverage separately with scope, denominator and exclusions. Missing imported coverage differs from measured zero. Check classification, generation/import and revision before explaining anomalies. Passing gates and 100% coverage do not establish strong assertions, all requirements, security or defect absence.

For affected exports inspect actual bytes, filenames and contents: workbook sheets/cells, ZIP members, images. Mocked download calls do not verify artifacts. Mocked databases do not verify persistence. Performance claims need thresholds, workloads and environments. Authorization needs forbidden as well as permitted paths.

Ordinary refactoring needs commands/results, covered behaviors and limitations. Formal evidence can use:

`requirement ID | test ID/name | assertion | level and mocked/real boundary | actor/persona | fixtures/preconditions | command/steps | expected | actual | status | revision/environment/date | evidence | defect/retest`

Separate test IDs from run IDs. States: planned, not implemented, not run, blocked, passed, failed, explicitly waived with reason/owner. Excluded scope is not a pass or security waiver. Keep historical runs and latest status. Reconcile total/in-scope/excluded/execution counts; check ID uniqueness. One test may cover multiple requirements only if corresponding assertions exist. A filename mapping is not proof. Distinguish requirement coverage from code coverage.

Treat uploaded results as historical reports until actual evidence is checked. Screenshots are captured states, not reproducibility. Never invent run dates, participants, approvals or evidence links. Tests reveal defects; passing does not prove their absence.

## Optional course evidence

For relevant coursework, resolve the active private profile using the bundled demir-bot profile loader. Detailed existing lessons are in course-evidence/code-refactoring-refactor-clean/references/course-lessons.md there, when present. Never bundle or publish that file. Without it, use the supplied course material and report missing evidence rather than inventing history.

General principles: preserve distinct transaction semantics, stable identity and optional-versus-malformed inputs. Reconcile contradictions against current requirements. Keep reported results separate from execution evidence; course-specific stacks, limits and grading conventions are not universal defaults. Loading examples does not authorize tests.

## Provenance

Adapted 2026-09-21 from [sickn33/agentic-awesome-skills: code-refactoring-refactor-clean](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/code-refactoring-refactor-clean/SKILL.md) and resources/implementation-playbook.md. MIT attribution retained in LICENSE. Substantially adapted, not an unchanged upstream distribution. Removed universal numerical thresholds, duplicate-collapsing optimization, unsupported security claims and compulsory lengthy reports. Live upstream branches may change.

Primary sources researched with Firecrawl:

- [Martin Fowler: Refactoring](https://martinfowler.com/refactoring/) — behavior-preserving restructuring.
- [Google code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [review standard](https://google.github.io/eng-practices/review/reviewer/standard.html) — design, functionality, complexity, tests, naming, comments, docs and incremental improvement.
- [Sonar metric definitions](https://docs.sonarsource.com/sonarqube-server/user-guide/code-metrics/metrics-definition) — complexity, duplication, coverage and scope.
- [Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — levels and boundaries.
- [Playwright best practices](https://playwright.dev/docs/best-practices) — visible behavior, isolation and resilient locators.
- [C4 diagram checklist](https://c4model.com/diagrams/checklist) — scope and notation.
- [Diátaxis](https://diataxis.fr/) — reader-oriented documentation.
- [OWASP ASVS cheat-sheet index](https://cheatsheetseries.owasp.org/IndexASVS.html) — security review dimensions.

Course lessons map all 19 supplied documents. Private originals are not bundled. No source enumerates every good-code practice: apply relevant evidence and project constraints.

## Targeted review provenance
Adapted 2026-09-21 from inspected ECC agents. Ideas integrated into the existing skill; no additional agent or model invocation.
- https://github.com/affaan-m/ECC/blob/main/agents/silent-failure-hunter.md | reviewed SHA-256: e5e2094c6f50cc515a77376331c78e4955d5ff16c7a0e5d8f6edec692b7ebd8d
- https://github.com/affaan-m/ECC/blob/main/agents/type-design-analyzer.md | reviewed SHA-256: 753908aadd759d4710e07ac1a0ba8a6fbc0bc35fe369cadd3ede9655da5d1c49
Borrowed error-propagation and domain-invariant questions; omitted zero-tolerance rhetoric, numeric scores, mandatory agents and unrelated restrictions. Standing opt-in tests/docs rules reconciled in the touched entrypoint.

### Local error and type contract extension - 2026-09-24

For roadmap item 003, Error and type design, extended the existing contracts-and-documentation reference with caller-visible failures, null/missing/zero/false distinctions, construction and mutation invariants, boundary validation and uncertain-outcome recovery. Reused the previously recorded reviewer perspectives above; no fresh upstream review, new imported text, agent definition or external dependency is claimed. Preserved proportional review, existing architecture/requirements ownership and explicit action/testing boundaries. Saved guidance and source inspection do not establish runtime behavior or measured improvement.
