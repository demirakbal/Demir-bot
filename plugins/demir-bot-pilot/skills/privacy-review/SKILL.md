---
name: privacy-review
description: "Assess privacy boundaries, personal data flows, retention, access and publication risks for a selected change."
---

Plugin pilot routing: select bundled siblings as `demir-bot-pilot:<skill-name>` from the active catalogue. Resolve file references relative to this skill directory; paths beginning with a bundled skill name are relative to the parent `skills/` directory. External provider skills remain optional and retain their own names. Do not fall back to a duplicate standalone copy silently.


# Privacy Review

Add the privacy questions not covered by a vulnerability scan. A system may prevent unauthorized access yet still collect, share or keep more personal data than its purpose requires. Work within the requested scope; do not turn every mention of a person into a privacy audit.

## Choose the right workflow

For Apple app/SDK privacy declarations, use [privacy manifests](references/privacy-manifests.md) with the existing SwiftUI specialist for target/resource ownership. Keep declaration evidence separate from runtime verification, platform acceptance and legal compliance.

- For a repository vulnerability audit, use the available `codex-security:security-scan`; for a PR or patch use `codex-security:security-diff-scan`. Use their own instructions and actual prerequisites. Do not recreate their scanning, threat-modeling, severity or finding-validation pipelines here.
- For an existing finding, choose Codex Security triage, fix or verification only when that specific action is requested. An ordinary code fix does not authorize tests. If a specialist workflow requires unrequested execution or reports, provide a bounded source review or implementation within scope and explain the coverage limit; never silently claim the full scan completed.
- For privacy-only reviews, stay here. For combined reviews, reuse the existing security evidence and add only privacy gaps. An overlapping leak or access-control finding gets one explanation with both impacts, not duplicate findings.
- Connector permission inspection belongs to the available Plugin Management tools. A plugin being installed does not establish its account access, retention policy or allowed recipients.

## Inspect only the relevant data flow

1. Reuse the stated purpose, affected feature, known users and existing evidence. Ask only if missing information materially changes the decision: whose data, why it is needed, where it goes, or which jurisdiction applies to a legal question. Do not request raw personal records to clarify a schema.
2. Trace representative fields through collection, processing, recipients, storage and deletion using relevant code, settings or supplied documents. Include identifiers and combinations that can identify a person, free text, attachments and metadata when present. Use field names and synthetic examples; never echo credentials, private messages or complete personal records into findings.
3. Examine only applicable gaps:
   - **Collection and purpose:** Is each field needed for the requested feature? Can fewer fields, lower precision, aggregation or on-device processing achieve it? Note optional fields, defaults and unrelated reuse.
   - **Sharing and assistant tools:** Identify the actual destination and fields sent, including prompts, external model providers, plugins, exports, links and analytics. Inspect scope and onward sharing from evidence; do not upload private content to research or scanning services just to investigate it. Reading a document is not permission to publish its contents or send it to another provider.
   - **Logs and derived copies:** Look for personal content in logs, errors, URLs, telemetry, caches, exports, backups, embeddings and search indexes. Prefer redaction before emission and bounded access. Masking, encryption and pseudonymization do not by themselves establish anonymity; assess linkability and retained lookup information.
   - **Retention and deletion:** Identify the real purpose, retention trigger, deletion path and downstream copies. Do not invent a universal retention duration. Distinguish requested deletion, queued processing, backup expiry and confirmed deletion; account for documented holds or obligations without guessing them.
   - **People's controls:** Where relevant, inspect understandable notices, meaningful choices, withdrawal, correction, access and export. Do not assume consent is the only legal basis or that a generic cookie banner solves every privacy issue. Verify requester authority before exposing another person's records.
4. Separate observed behavior, plausible risks and unknowns. Describe the affected people, concrete consequence, evidence location, smallest relevant change and what remains unverified. Missing evidence is not proof a control is absent. Avoid arbitrary privacy scores and legal-compliance badges.
5. For a review, return findings and next actions in the conversation. Implement fixes only when requested or already authorized. If changing data flows, preserve the user's functional requirements and identify any meaningful utility trade-off before making it.

## Boundaries

Respect Demir's implementation-first preference: no unsolicited tests, scanners, browser checks, benchmarks, new reports, policy documents or security cleanup. Creating this skill does not authorize auditing an actual project. No new dependencies, accounts or background services are required by this workflow.

Do not delete records, revoke credentials, change account permissions, notify affected people or publish findings merely because a privacy risk was found. Follow existing task authorization and applicable tool requirements; do not invent an extra approval step for already-authorized routine work. Address concrete risk, not hypothetical warnings on every task.

For legal applicability, mandatory retention, breach deadlines or rights obligations, establish the jurisdiction and processing context, then verify current primary legal or regulator sources. Distinguish technical advice from unresolved legal questions; never certify compliance from a checklist. General privacy engineering can proceed without a legal-research detour when no legal conclusion is needed.

Follow Demir Bot's [proportional delivery guidance](../demir-bot/references/delivery.md#deliver-clearly) when coordinating through it: use visuals only when explicitly requested or materially helpful. Preserve required work versus optional improvements and honest verification status in any format. Read [#sources-and-coverage](#sources-and-coverage) only for the assessed overlap and adaptation rationale.

For a named outgoing release/package/repository artifact, use [release confidentiality](#confidentiality-before-distribution). Keep private exclusions external, inspect the actual outgoing surface and report unassessed history/remote copies separately.

## Confidentiality before distribution

Use for a named outgoing candidate and destination. Reuse this skill's data-flow analysis, agent-configuration review for executable access and release readiness for artifact/environment gates. Identify exactly what would leave the machine: repository range, package/archive, generated media/PDF, metadata, documentation/examples, website source or provider upload. A clean working tree or ignore rule is not proof that an outgoing artifact/history contains no private content.

Keep machine-specific private exclusion terms and personal records in their approved private owner outside Git and public test fixtures. Inspect only the relevant rules; never copy a private deny list, path inventory, biography, account IDs or transcript into a public report. General exclusion categories may be documented. Use synthetic examples and minimize diagnostic output. Renaming a person/project cannot sanitize private facts, screenshots, document metadata or embedded identifiers by itself.

Inspect the actual candidate contents and relevant outgoing history, including generated files, attachments, comments, manifests, screenshots, caches, indexes and backup/runtime files if present. Match scope to what is actually distributed; a package-only inspection cannot certify repository history or the published site. Preserve licence/provenance notices. Inspect archive member names/content only when an actual archive exists; never assert archive safety from source filenames alone. No scanning tool, build or generated export is implicitly authorized by this gate.

Record inspected version/surface, findings and uninspected boundaries without echoing sensitive values. Source exclusions, actual absence from a candidate, installed state, remote visibility and history removal are distinct claims. A candidate with an unresolved confidentiality issue remains blocked. Correct only the authorized source/artifact; credential rotation, remote deletion, contacting recipients and rewriting history need their applicable exact scope. Source deletion cannot recall existing downloads or remote caches.

Acceptance example: a selected package includes only portable guidance and synthetic examples while private profiles/runtime data stay external; inspection names the exact package and unreviewed history. No-action case: internal maintenance does not upload the checkout to a scanner or publish a “safe” badge. A saved procedure is not a completed release audit. Current work adds the gate and corrects affected metadata; no immutable public candidate, archive/history audit or remote cleanup is claimed.

## Sources and coverage

Inspected on 2026-09-21. This is skill provenance and routing guidance, not an audit of Demir's projects or a claim of exhaustive plugin coverage.

### Existing Codex Security coverage

Read installed Codex Security 0.1.24 entrypoints for security-scan, security-diff-scan, threat-model and fix-finding, plus the sensitive-data section in references/threat-model.md. Standard and diff workflows cover source-backed vulnerability discovery and validation; the threat model includes trust boundaries, sensitive-data handling, privacy guarantees and auditability. A targeted search of the skill entrypoints and shared references did not reveal a dedicated purpose/minimization/retention/individual-control workflow. Some privacy-relevant security issues are already covered; route those to the existing specialists.

### Public skills assessed

- [Data Privacy Compliance](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/skills/enterprise-communication/data-privacy-compliance/SKILL.md): inspected the actual instructions, including purpose limitation, minimization, retention, rights and consent. Useful conceptual coverage, but unsuitable for wholesale import: broad legal-compliance framing, fixed example retention periods and deadlines, automated-deletion examples and extra reporting would expand Demir's scope. The inspected instruction file did not require a runnable dependency install; its example application code references functions and libraries not supplied in that file.
- [Implementing Data Minimization Architecture](https://github.com/mukul975/privacy-data-protection-skills/blob/main/plugins/privacy-by-design-skills/skills/implementing-data-minimization-architecture/SKILL.md): inspected collection, processing, storage and access guidance. Useful lifecycle organization; not imported as a package. Excluded its company-specific assumptions, numerical approval scores, universal parameter examples, fixed infrastructure choices and claims about reversible HMAC pseudonyms. Its metadata declares Apache-2.0; we did not execute or install its repository scripts or dependencies.
- [NIST Privacy Framework](https://www.nist.gov/privacy-framework): primary reference describing voluntary privacy-risk management. Use the current framework and primary sources for deeper assessment when needed; it is not a legal-compliance certificate.

The local instructions are newly worded and conceptually adapted from these inspected workflows; no upstream code, legal templates, illustrative company claims or numerical scorecards were copied. No third-party runtime package was installed. Candidate popularity was not used as evidence of quality. The specialist references available Codex Security and Plugin Management capabilities conditionally, without claiming authentication or adding hard connector dependencies.
