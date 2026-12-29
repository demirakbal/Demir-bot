---
name: documentation-and-adrs
description: "Create or maintain repository documentation, system diagrams and architecture decisions."
---

# Documentation Officer: documentation and ADRs

1. Define the audience and authoritative revision. Trace each node and edge to an actual file, symbol, configuration or decision record. Mark inferred edges and planned components distinctly.

2. For a walkthrough share a single verified path with project-demonstrations. Keep identifiers, captions, README statements and linked evidence consistent. Omit private paths and unsupported runtime claims.

Follow the [execution scope](../demir-bot/references/execution-scope.md).

## Procedure

Adapt Addy Osmani's documentation-and-adrs workflow to evidence-based documentation maintenance. Preserve the reasoning, constraints and trade-offs behind code. See [Sources and adaptation](#sources-and-adaptation) for provenance and adaptation details. This workflow has no bundled executables or required third-party skill dependencies.

### Work from evidence

1. Identify the requested audience, deliverable and scope from available context. Read project instructions, existing documentation conventions and relevant source sections. Search paths/headings first; do not read every file or reference. For partial edits preserve unrelated content.
2. Establish current requirements, code/schema/configuration, decisions and test evidence. Distinguish intended behavior, actual implementation, proposal and historical state. Do not assume code overrides an approved requirement or that an old report proves current behavior. Surface conflicts with source/version pointers; continue non-blocked work.
3. Choose the smallest useful document change. Match existing paths, markup, naming, headings and ADR sequence; inspect ADR configuration when present. Do not create a second documentation system. If no convention exists, use a simple Markdown structure and docs/decisions for ADRs in repository projects.
4. Draft or update only relevant material. Explain decisions and non-obvious constraints, document accurate public contracts, and link authoritative sources instead of duplicating them. Keep terminology, identifiers, units and examples consistent. Do not invent rationales, stakeholder approvals, version numbers, release dates, licenses or successful runs.
5. Inspect affected links/anchors, IDs, examples and commands against actual sources. Run doc builders, linters, executable validators or examples only with explicit scoped authorization for the current task; reuse that authorization when already provided. A documentation edit or an example being safe/useful does not authorize execution. Never run destructive setup/migration/publishing commands merely to validate documentation. Report source inspection separately from executed checks and mark unexecuted checks as not run, with remaining uncertainties.
6. Deliver changed documents with a concise account of important updates, conflicts and unverified claims. Use the appropriate document/PDF skill for those formats and the environment's saving rules. Installation or invocation of this skill alone does not authorize sending, publishing or external account changes.

### Load only needed references

- Significant decision or ADR update: [ADRs and document structures](#adrs-and-document-structures).
- Requirements/design/test-report consistency or coursework: [Documentation Officer consistency checks](#documentation-officer-consistency-checks).
- Source attribution or selection rationale: [Sources and adaptation](#sources-and-adaptation).

### Keep maintenance proportionate

Update documentation when user-visible behavior, contracts, setup, architecture or recorded decisions change. Do not require an ADR for variable renames or obvious code, or rewrite every document after every task. A prototype can need essential setup/risk notes without a full documentation suite. Read-only review means report findings, not edits.

Comments should explain intent, constraints and gotchas; factual behavior/contracts also belong where useful. Verify explanatory comments against code, including algorithm claims. Retain legitimate TODOs with context rather than treating them as authorization to implement features. A documentation task does not authorize unrelated code refactoring or changes to governing instructions. Use the refactoring specialist only for separately applicable code work. Do not recursively invoke Demir Bot or bulk-load other skills.

For an authorized source/doc reconciliation, use [scoped maintenance](#scoped-documentation-maintenance). Preserve canonical ownership and distinguish evolving source, historical evidence, installation, indexes, PDFs and published pages.

## ADRs and document structures

Reuse the project's existing templates, numbering, extensions and headings. These are fallback outlines, not mandatory sections for every task. Replace example values with evidence; omit irrelevant fields rather than inventing them.

### ADR

Use for significant or costly-to-reverse decisions: architecture, data models, important dependencies, authentication or deployment choices. Record:

- Unique next ID and specific title.
- Status: proposed, accepted, superseded or deprecated according to evidence. A draft defaults to proposed; do not invent acceptance.
- Actual date when known; otherwise mark unknown or omit according to convention.
- Context: requirements, constraints, decision drivers and uncertainties.
- Decision or proposal and scope.
- Alternatives genuinely considered, benefits, costs and reason for selection. Mark newly suggested alternatives as suggestions, not historical deliberations.
- Consequences: trade-offs, risks, migration/compatibility and follow-up where applicable.
- Links to requirements, related decisions and evidence.

Preserve old ADRs. When a decision changes, create a successor and cross-link the superseded record rather than rewriting history. Do not make general database/framework claims from sample ADRs; evaluate the actual workload and constraints.

### README / onboarding

Purpose and maturity; prerequisites and versions from configuration; minimal verified setup/run commands; configuration names/defaults with secret placeholders; test/build commands; architecture/docs links; troubleshooting; contribution/license information only where applicable and verified. Do not assume npm, a particular OS, an MIT project license or a five-minute setup.

### API reference

Document observed/intended contract with discrepancies explicit: operation, authentication/authorization, parameters/types/units/defaults, body, response/status codes, errors, pagination, idempotency and compatibility where relevant. Use actual schema and implementation; examples need realistic sanitized data. Generated docs have a source of truth: update source inputs rather than editing generated outputs by default.

### Architecture and release notes

State current versus proposed architecture, scope and boundaries; diagrams need titles, element roles, labeled relationships and a legend when useful. Include only views answering the reader's question. Significant decisions link to ADRs.

Separate unreleased work from released changes. Derive release/version/date claims from evidence. Describe user impact, breaking changes and migration requirements. Avoid copying every commit into a changelog.

Match reader purpose: learning tutorial, task how-to, factual reference or conceptual explanation. A navigable source map helps future sessions, but is not a guarantee of persistent memory or automatic token reduction.

## Documentation Officer consistency checks

Use for formal project/course documents and significant cross-document changes. Keep small edits local.

### Traceability

Follow requirement/story → design/component → code/interface → test assertion → actual run evidence. Preserve stable IDs and distinguish test IDs from run IDs. Check duplicate/orphaned IDs, broken references, inconsistent terminology, missing acceptance criteria and conflicting priority/scope. One test can cover several requirements only if relevant assertions exist; a filename is not proof.

A useful optional table:

`requirement | current criterion | design/code source | test/assertion | execution evidence/status | discrepancy/next action`

Do not infer the requirement from implementation convenience. Record conflicts, their versions and impact; resolve from authoritative current evidence or ask a targeted question only when genuinely blocked. Historical changelogs can reflect legitimate evolution. Distinguish immutable identity from display numbering, missing from malformed data, per-item from batch atomicity and local from global failure.

### Evidence and status

Separate planned, not implemented, not run, blocked, passed, failed, waived and excluded. Never turn an empty acceptance form, green scanner gate, screenshot or named test into proof of execution. Record actual environment/revision/date/actor when known; otherwise mark unknown. Keep failure and retest history, and distinguish functional success from usability complaints. Do not invent client sign-off.

Reconcile totals and denominators; excluded requirements are not passes. Distinguish code coverage, requirement coverage and stakeholder acceptance. Mocked database/export boundaries do not prove real persistence or actual workbook/image contents. Compare quality scans only with compatible rules, scope, exclusions and coverage imports. Missing coverage reports differ from measured zero coverage.

### Project context, Space and Page ownership

Keep one canonical owner for each information type. Retrieve only the relevant source explicitly; a Project, conversation, Space or Page mention does not make its content accessible to every task. Review current version/access before relying on a mirror. This ownership map is a procedure, not an instruction to create projects/spaces or migrate their content.

| Area | Canonical source and retrieval | Optional reusable surface and freshness |
| --- | --- | --- |
| Demir Bot | User-selected development checkout; roadmap Markdown and source/configuration; resolve machine locators through the active private setup | A Page may summarize the roadmap with source/revision and known gaps. Update the repository owner first; never run two independent completion queues. |
| University | Actual current assignment/rubric/starter files and relevant course/project material | Project groups task context; a selected Page may hold a checklist or notes. Reconcile lecturer clarifications and current scope; preserve starter/user authorship and submission constraints. |
| Grynd or another code project | Actual repository files and accepted project decisions | A deliberately selected Page may summarize requirements/architecture; inspect implicated source before editing or asserting shipped status. |
| Career | Active private approved facts plus relevant supplied/authorized opportunity, CV and correspondence | A user-selected tracker/Page can hold agreed application state. Confirm time-sensitive role/status facts; do not copy private correspondence into shared content by implication. |
| LinkedIn | Approved private facts and the LinkedIn guide calibration; actual project/publication evidence | User-selected draft/content Page may hold approved material. Reconcile project changes and approvals; Page presence does not authorize publication. |
| Research | Original papers/data, dated source notes and the current research question | A Page can hold a source-linked synthesis, not replace the original paper or flatten uncertainty. Refresh affected claims when sources/versions change. |

Private preferences, facts and channel tones remain in their existing profile files; generic procedures remain in skills. Do not create a second global memory store. A Page summary records the canonical source, revision/date, coverage and outstanding differences. A cloud Page does not automatically sync to local files or grant private-profile access. Space and Project are distinct organizing surfaces; use actual supported tools and permissions rather than claiming an automatic project-to-space binding.

Before a permitted Page create/edit/share or data move, inspect destination audience and relevant existing material, resolve conflicts, and honor the user's exact action scope. Linked sources retain their access rules; copied or summarized content is exposed to the destination audience. Without authority/access, work from supplied sources and give the precise missing dependency; do not create a replacement mirror or upload private data. University RAG, account linking and cloud skill synchronization remain separately gated.

Use the same source-reuse compact handoff for continuity, carrying only relevant locators and decisions. Stale/unavailable content is a retrieval limitation, not proof that a requirement disappeared. This guidance creates no Page, Space, connector or synchronization mechanism.

### Course-derived examples

These lessons come from Demir's reviewed software-engineering documents, not universal stack or grading rules:

Detailed course examples are private. When relevant, resolve the active profile and read course-evidence/documentation-and-adrs/references/consistency-and-evidence.md. Use actual supplied source files for exact quotations or new conclusions. Retain unique IDs, reconciled scope totals, explicit mocked boundaries and honest failure/retest history; never import unsupported pass claims.

## Scoped documentation maintenance

Use when an authorized source change affects a documented contract, setup step, ownership boundary, inventory or evidence claim. Identify the canonical owner and update the smallest affected passage. Link shared guidance instead of copying rules across the coordinator, specialist and README. Preserve historical records, labeling their artifact/date rather than silently treating them as current.

For Demir Bot, the Markdown roadmap owns scope and per-item state, RESOURCES.md owns navigable resource inventory, README.md owns first-use/support status, specialist references own procedures and the private profile owns machine paths/facts. Installed copies, indexes, exported PDFs and published sites are distinct versions with separate refresh authority. A source edit must not update their evidence claims as though deployment happened.

Inspect changed passages, link destinations/anchors and representative examples directly. Reconcile material counts and setup claims against actual source names; label a snapshot boundary when the batch is still evolving. Do not rerun historical tests, regenerate the PDF, build a doc site or claim current runtime proof from an old release. Keep unrelated drafts and local changes intact.

Acceptance example: a new bundled tool is linked from its owner and resource inventory, while the README says its installed copy has not yet been refreshed. No-action case: a variable rename that does not change the documented contract needs no new ADR or duplicate report. Return the concrete doc changes and material unresolved claims. Documentation consistency is source evidence, not behavioral acceptance.

### Translated documentation

Use only for a selected language and an identified source revision. The English installation, update/recovery, first-use, usage and troubleshooting owners must be stable enough for the requested translation. Ask for the actual target language rather than inferring it from a name, home directory or locale. Do not create empty language folders or claim multilingual support before translated content exists.

Keep one canonical source and an explicit source-version link for each translation. Preserve stable roadmap IDs, plugin selectors, paths, code/API identifiers, commands, evidence states and permission scope exactly where translation would change their meaning. Translate explanations naturally, including error/limitation wording; do not turn “not run” into “passed” or drafting into sending. Mark stale/unreviewed translations when the source changes rather than silently serving conflicting setup instructions. Actual linguistic review and example execution are distinct evidence.

Acceptance example: an approved target-language installation guide links its English source revision and preserves the real selector and unrun evidence limits. No-action case: maintaining one English paragraph does not translate every file or install a translation service. For the current legacy batch, the user selected English only on 16 October 2026. No translated guide is required, and no multilingual runtime claim is made. Revisit translation only if another language is later requested.

## Sources and adaptation

Inspected with Firecrawl on 2026-09-21.

Primary foundation: [Addy Osmani, documentation-and-adrs](https://github.com/addyosmani/agent-skills/blob/main/skills/documentation-and-adrs/SKILL.md), under [MIT license](https://github.com/addyosmani/agent-skills/blob/main/LICENSE), copyright 2025 Addy Osmani. License retained. Substantially adapted for Demir, not an unchanged upstream copy. Live main-branch sources can change.

Compared alternatives in sickn33/agentic-awesome-skills:
- [documentation](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/documentation/SKILL.md): broad multi-skill orchestration with many dependencies; overlaps Demir Bot and risks unnecessary work.
- [documentation-templates](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/documentation-templates/SKILL.md): useful outlines, but insufficient maintenance/evidence workflow alone.
- [documentation-and-adrs mirror](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/documentation-and-adrs/SKILL.md): pointed to original; original includes useful project-convention matching absent from inspected mirror.

Chosen for focused ADR lifecycle, existing-convention matching, README/API coverage and rationale preservation. Assessment is based on inspected instructions, not proof of extensive upstream testing or a claim of best skill on the internet.

Adaptations: concise main workflow; optional references; requirements/design/test consistency from Demir's course; honest evidence/status and release/approval handling; conditional activation; no required dependencies or executable scripts. Removed unqualified database comparisons, generic npm assumptions, blanket TODO removal and a misleading sliding-window comment on reset-counter code. Existing project conventions and user scope remain authoritative.
