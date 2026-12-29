# Upstream adaptations

Reviewed source text reused from the preceding Firecrawl-backed ECC review; local copy inspected again 2026-09-21. No claim of latest upstream status. SHA-256 fingerprints identify the actual reviewed text; the moving main URL alone is not a version pin. Adapted ideas, not copied upstream scripts or complete packages.

## workspace-surface-audit
- Source: https://github.com/affaan-m/ECC/blob/main/skills/workspace-surface-audit/SKILL.md
- Reviewed text SHA-256: ca6eadae6bd303713da56344bedbd8b246fe07bde1d20a26c9f21844d919cd6f
- Reviewed: 2026-09-21. Local destination: capability-maintenance.md and [Capability evidence: private canonical record](profile-loading.md#capability-evidence-private-canonical-record).
- Borrowed: Separate installed surfaces from usable capabilities; reuse existing tools before adding wrappers.
- Deliberately omitted: ECC-first bias; adjacent-workspace/env scans; default broad audit.
- Update policy: inspect relevant upstream changes only when needed or requested; preserve local adaptations. No upstream dependencies installed or executed.

## automation-audit-ops
- Source: https://github.com/affaan-m/ECC/blob/main/skills/automation-audit-ops/SKILL.md
- Reviewed text SHA-256: 71aa878fd06ef02f0c8ca50eaaee0ec45995981d769d8701806b9b83ca8a2f2c
- Reviewed: 2026-09-21. Local destination: capability-maintenance.md and [Capability evidence: private canonical record](profile-loading.md#capability-evidence-private-canonical-record).
- Borrowed: Independent configured/authenticated/verified states; scoped proof and stale-status reconciliation.
- Deliberately omitted: Mandatory verification-loop stack and blanket automation inspection.
- Update policy: inspect relevant upstream changes only when needed or requested; preserve local adaptations. No upstream dependencies installed or executed.

## skill-scout
- Source: https://github.com/affaan-m/ECC/blob/main/skills/skill-scout/SKILL.md
- Reviewed text SHA-256: 71b1e8a4aedebeaf4468838389c0a93e4d3bf4e2779bd0a99e0396b045f82d32
- Reviewed: 2026-09-21. Local destination: capability-maintenance.md and [Capability evidence: private canonical record](profile-loading.md#capability-evidence-private-canonical-record).
- Borrowed: Local-first discovery; read real instructions and inspect dependencies, network and credentials.
- Deliberately omitted: Popularity/name-first ranking, repeated remote searches for already reviewed sources.
- Update policy: inspect relevant upstream changes only when needed or requested; preserve local adaptations. No upstream dependencies installed or executed.

## skill-stocktake
- Source: https://github.com/affaan-m/ECC/blob/main/skills/skill-stocktake/SKILL.md
- Reviewed text SHA-256: aa8f287c48c5a33bf15094358ffccbe0d4faff9eee9fa2ffcd70c8e9f3d22cdd
- Reviewed: 2026-09-21. Local destination: capability-maintenance.md and [Capability evidence: private canonical record](profile-loading.md#capability-evidence-private-canonical-record).
- Borrowed: Changed-only review; reasoned keep/improve/update/merge/retire decisions.
- Deliberately omitted: Mandatory scripts/subagents, full stocktake by default, invented usage telemetry and automatic consolidation.
- Update policy: inspect relevant upstream changes only when needed or requested; preserve local adaptations. No upstream dependencies installed or executed.

## Existing personal skill provenance
Do not apply these four ECC origins to all personal skills. Their original source references, where present, remain authoritative; missing history is unknown. This is a register of adaptations made in this task, not a retrospective audit.

## Research specialist

ECC deep-research and market-research adapted into deep-research-and-idea-validation on 2026-09-21. Reviewed fingerprints, borrowed concepts and intentional changes are maintained in [Adaptation provenance](../../deep-research-and-idea-validation/SKILL.md#adaptation-provenance). Do not duplicate or overwrite that record.

## Frontend specialist

ECC accessibility and frontend-a11y adapted into frontend-quality-and-accessibility on 2026-09-21. Reviewed fingerprints, borrowed concepts and intentional changes live in [Adaptation provenance](../../frontend-quality-and-accessibility/SKILL.md#adaptation-provenance).

## Release specialist

ECC production-audit and deployment-patterns adapted into release-readiness-and-observability on 2026-09-21. Reviewed fingerprints and preserved/removed behaviors live in [Adaptation provenance](../../release-readiness-and-observability/SKILL.md#adaptation-provenance).

## SwiftUI specialist

ECC swiftui-patterns and swift-concurrency-6-2 adapted into swiftui-performance-and-concurrency on 2026-09-21. Reviewed hashes and intentional adaptations live in [Adaptation provenance](../../swiftui-performance-and-concurrency/SKILL.md#adaptation-provenance).

## Final roadmap batch / 2026-09-21

For legal and configuration reviews, see [legal sources](../../jurisdiction-specific-legal-feasibility/SKILL.md#legal-workflow-provenance) and [configuration sources](../../agent-configuration-review/SKILL.md#configuration-review-provenance). Targeted error/type review: [Targeted review provenance](../../code-refactoring-refactor-clean/SKILL.md#targeted-review-provenance). Approval guidance: [Approval and delivery ledger guidance](../../demir-linkedin/references/actions.md#approval-and-delivery-ledger-guidance). Optional evaluation: qa-and-test-evidence/references/demir-bot-evaluation.md, a Demir-specific synthesis. No scanners, external actions or evaluations executed.

## ML specialist / 2026-09-21

See [ML skill provenance](../../ml-training-specialist/SKILL.md#ml-skill-provenance) for reviewed ECC pytorch-patterns, ml-adoption-playbook and rejected ito-training scaffold. Framework-neutral entrypoint; no automatic training, evaluation or self-improvement service.

## Local runtimes / 2026-09-21

AgentShield pinned-install provenance: [Optional local scanner](../../agent-configuration-review/SKILL.md#optional-local-scanner). Publisher adaptation: [Optional local publisher](../../demir-linkedin/references/actions.md#optional-local-publisher) (ECC operator-approval-loop and official Buffer docs). QMD current official README and installed 2.8.3 CLI/llm source inspected for pull/embed/collection scoping; existing models settings preserved. No automatic scans, publishing, tests, background service or cloud sync.

## Bounded improvement / 2026-09-21

Demir-approved conversation design integrated into capability-maintenance.md. Reused existing deep-research-and-idea-validation, privacy-review and ml-training-specialist guidance; no new upstream import or executable dependency. Explicit feedback provenance, narrowly authorized changes, private reversible copies, opt-in evaluation and stop conditions. This extends selective maintenance, not autonomous self-training.

## Modular tones / 2026-09-21

Adapted existing personal-writing shared calibration into linkedin-tone; added email-tone from user-authorized Gmail sent-mail style review. No new internet dependency. Provenance and sample limits in each tone skill. Preserve shared facts, channel-specific corrections, privacy and sending approvals.

## YouTube learning / 2026-09-21

See [Inspected candidates and decision](../../youtube-learning/SKILL.md#inspected-candidates-and-decision) for Watch Skill, youtube-digest and youtube-full source assessment and fingerprints. Original instruction adaptation; no third-party executables copied. Reuses available Higgsfield video analysis and existing research/privacy/maintenance boundaries.


## Integration delivery adaptation / 2026-09-21

Sources already inspected in this conversation: Tiny Technical Tutorials, https://www.youtube.com/watch?v=-GV7DAJ4dVU (2023; transcript and creator chapter markers, visual analysis not verified); current official https://developers.openai.com/plugins/build/mcp-server . User explicitly approved implementing all five ranked adaptations. Destination: capability-maintenance.md integration delivery section and coordinator route. Borrowed separation of application/interface metadata, staged evidence, secrets, authentication and shutdown awareness. Modernized to real supported tool contracts and executable authorization. Preserved existing publishing runtime limitations, opt-in tests, conditional dashboard readiness, deferred university RAG/cloud sync. No historical manifest, credentials, hosting prices, runtime code or automatic tests copied; no new skill or service installed.


## Portable guidance / private profile separation — 2026-09-21

User-requested refactor of existing local instructions; no new upstream import. Private facts, voice calibration, project context, local runtime/account history and capability evidence now resolve through profile-loading.md outside skill packages. Selectable-choice instructions have one canonical owner in [Selectable preference interactions](clarification/guide.md#selectable-preference-interactions); routes.md owns specialist triggers. Existing compatibility entrypoints preserve callers. No plugin packaging, licensing certification, behavioral tests or cloud sync performed. Private rollback/evidence locators are kept in the private capability record.

## Private plugin pilot packaging — 2026-09-21
Local refactored skill packages retained with upstream sources and license notices. Added namespaced routing, preserved sibling layout and excluded private profile, account history, credentials, runtime and backups. Detailed private course examples resolve outside the bundle. Based on the installed plugin-creator manifest/spec and scaffold guidance; no external plugins bundled, authentication performed, tests/validators run or public licensing approval asserted.


## Git and GitHub workflow / 2026-09-21

See [Sources and adaptation decisions](../../git-and-github-workflow/SKILL.md#sources-and-adaptation-decisions) for the inspected Superpowers 6.4.1 candidates, reviewed hashes, retained MIT notice and current official Git/GitHub sources. Adapted worktree awareness and explicit integration outcomes; replaced automatic tests, pull, cleanup and repeated approval menus with the user-authorized scoped workflow. Reuses existing maintenance, privacy and release guidance. Source inspection is not Git-operation testing, authentication or public redistribution approval.

## On-demand upstream review

Use for an explicitly requested update or a concrete source gap. Reuse `capability-maintenance.md` and the existing `upstream-adaptations.md` provenance owner. Select the implicated upstream files, inspect license/dependencies and preserve intentional local differences. A changed digest establishes different bytes, not a defect or an approved update.

`tools/upstream_fingerprint.py` is a standard-library, read-only helper for already obtained local source files. It accepts an absolute `--root`, one or more explicit `--file` relative paths (up to 100, each at most 2 MiB) and an optional `--compare` prior JSON snapshot. It prints schema-1 SHA-256/size records and new/changed/unchanged/not-selected comparisons to stdout. It performs no fetch, file write, import of selected source, package installation or command execution. A missing/unsafe/oversized input or malformed baseline returns a sanitized error and exit 2, without a partial success snapshot. A prior file omitted from the selected scope is “not-selected,” not deleted.

Read explicit non-private source selections only. A digest is not anonymous metadata, authenticity proof or a license grant; snapshots need their own approved storage/destination. The helper rejects symlink components below the root but is not a hostile-filesystem sandbox or race-proof reader. Review stable trusted local copies; do not use it to inspect a changing untrusted tree. It does not validate remote signatures or attest to runtime behavior.

For each changed candidate, compare old reviewed upstream, new upstream and the local adaptation using available source/diff inspection. Classify retained behavior, relevant improvement, conflicting permission/default, dependency/license change and unknown effects. Record keep/update/merge/retire with the exact reason and unresolved evidence. Merge useful changes at the canonical owner rather than replacing the whole skill. Preserve license notices and local opt-in/privacy/approval rules. Retirement remains a proposal until deletion/uninstallation is authorized.

Acceptance example: a changed upstream default introduces automatic tests; retain Demir's opt-in rule while considering the independently useful source change. Identical bytes need no repetitive re-review unless other dependencies changed. No-action case: ordinary app implementation does not start an upstream stocktake. No watcher, automatic download/import, installed-skill removal or usage scoring is introduced. Actual update review still needs the selected upstream versions; fingerprints do not supply them.
