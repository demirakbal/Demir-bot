# Distribution and subscriptions

## StoreKit subscription delivery

Use for a requested subscription feature or supplied entitlement failure in a named app. Establish deployment/SDK settings, actual product IDs/types and subscription groups, app-account ownership, existing purchase service and environment. Product configuration, contracts, pricing and store publication are separate account operations; do not invent products or modify commercial settings while preparing app source.

Trace product loading → purchase outcome → transaction verification → entitlement decision → durable delivery → transaction completion. Keep loading/unavailable, user cancellation, pending approval, verified/unverified, expired and revoked states distinct. A tapped purchase button or returned transaction identifier alone does not prove entitlement. Never grant new access solely from an unverified payload; define an appropriate recoverable state without accidentally discarding previously established valid access.

Use target-compatible [current entitlements](https://developer.apple.com/documentation/storekit/transaction/currententitlements) and transaction updates for their documented roles. Current entitlements are not all transaction history and omit refunded/revoked products and consumables. Derive access from the product's actual semantics; non-renewing subscriptions need their own validity logic. Avoid granting duplicate content when launch reconciliation, purchase and update streams describe the same transaction. Give the long-lived listener one owner and apply the parent's cancellation/isolation rules.

Apple's [Transaction contract](https://developer.apple.com/documentation/storekit/transaction) associates finishing with delivered content/service. Commit the actual entitlement/delivery before finishing, with recovery if interrupted. If a backend is authoritative, inspect its real signed-data validation, environment, account binding, idempotency and outage contract; client UI state is not server authorization. Do not add a receipt server solely because the capability is listed here.

Define restore/reconciliation UX, renewal/grace/billing-retry/expiry behavior appropriate to the product, offline limits and account switching. Distinguish App Store account from the app account and preserve privacy. Acceptance example: a selected subscription handles pending purchase, duplicate update, revocation and relaunch without inventing access or reporting cancellation as failure. These are proposed conditions; sandbox/purchase checks remain unrun. No-action case: an unrelated view change does not add a paywall or purchase listener. No purchase, sandbox login, product creation, build or store action follows from this guidance update.

Official references reviewed 16 October 2026. Actual implementation requires the app/product contract and selected client/server ownership.

## TestFlight preparation

Roadmap item 039. Use for instruction maintenance or an explicitly requested TestFlight workflow. Reuse item 037 [signing diagnostics](xcodebuild-error-taxonomy.md#code-signing-and-provisioning), item 038 [submission constraints](#app-store-review-guidance), item 025 [Xcode CLI integration](build-and-run.md#xcode-cli-integration) and item 036 [connector contracts](../../architecture-review/references/backend-api-contracts.md#typed-connector-operation-contract). Their saved guidance is not evidence that a real project's signing, access or tooling works. Reuse [release readiness](../../release-readiness-and-observability/SKILL.md) rather than creating another release coordinator.

### Establish the workflow boundary

Name the app/project, platform, source revision, scheme/configuration, toolchain, bundle/app identity, intended version/build and existing artifact when available. Identify the requested endpoint: preparation, archive/export, upload, processing observation, beta review or distribution to a specific group. Reuse existing project automation and supported tools; do not introduce a runner, CI service or signing framework by default.

Consult Apple's current [TestFlight overview](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/) and relevant operation documentation for the actual platform. Distinguish internal and external testing, review requirements and eligibility from supplied facts; do not freeze current limits or expiry durations into a permanent recipe. No account access is implied by tool availability. Use only non-secret supplied evidence to establish project-specific prerequisites under instruction-only scope.

Preparation, code/configuration changes, build/archive/export, upload, submission, distribution and notifications are separate effects. Honour existing exact-action authority without repeatedly asking, but do not infer authority for later stages from an earlier stage. This roadmap request permits guidance only; do not write an executable workflow, invoke tools, create checks or start automation.

### Versioning, artifact and signing evidence

Follow the project's existing version/build-number source and sequencing policy. Keep marketing version, build identifier, source revision and artifact identity distinct. Identify how parallel or retried workflow runs avoid ambiguous artifact/version selection; do not invent a next build number or edit versions without project evidence and authority. Verify applicable Apple requirements before prescribing a numbering rule.

Tie any later proposed upload to one existing or explicitly authorised produced artifact and its known provenance. Preserve evidence of target, configuration and signing assumptions, including embedded targets where relevant. A filename or successful archive does not alone establish the intended bundle identity, valid distribution signing or TestFlight eligibility. Do not create an archive, inspect Keychain, renew profiles or change signing modes to fill gaps under this scope.

Separate build provenance, export/signing evidence and remote processing evidence. Existing artifact checks or project gates may be requirements, but absent authority leaves them unperformed; do not disable gates or present source inspection as a successful build/validation.

### Release notes and reviewer information

Prepare notes only from supplied changes and known limitations for the identified build. Distinguish beta testing instructions from public release claims. State what changed, useful areas to exercise and known issues without claiming tests passed or bugs were fixed when evidence is absent. Preserve requested locale and approved terminology. Do not include secrets, private issue text, personal tester data or unsupported marketing claims.

Use Apple's current [test-information guidance](https://developer.apple.com/help/app-store-connect/test-a-beta-version/provide-test-information) for applicable fields. Identify missing feedback contacts or reviewer-access requirements without inventing them or creating accounts. Draft notes remain local proposals until metadata editing is authorised; do not post them, send invitations or provide real credentials in the plugin.

### Upload, processing and distribution evidence

For a later authorised operation, use the exact supported tool/API contract from items 025/036. Record target app/build, artifact identity, operation status and safe evidence locator. Keep credentials and raw private logs outside the package. Distinguish transport acknowledgement, upload acceptance, processing completion, eligibility/review status, assignment to a group and tester availability. Do not claim distribution from a successful upload alone.

If an outcome is uncertain, preserve the delivery/build identifier and last observed state. Do not automatically increment the build, upload again or switch tools; first identify whether separately authorised status inspection can resolve the uncertainty. Bound any authorised polling and stop at its limit. A pending job is not a completed release, and local cancellation does not prove remote cancellation.

Before any distribution, identify the exact authorised build and audience and the effects of existing group automation or notification settings. Uploading can interact with already-configured distribution behavior; do not assume it is isolated from testers. Do not create groups, enable public links, add testers, change automatic distribution, submit beta review or notify anyone without applicable scope. If the effects cannot be established, report that dependency before acting.

A recovery proposal may preserve an older usable build or stop further distribution only where supported and authorised. Do not promise that replacing or expiring a build reverses installed-app data changes or external side effects. Keep tester feedback and account information private; this guidance does not authorise retrieving them.

### Acceptance examples and reporting

Prose examples, not executable cases or fixtures:

- Trigger: preparation is requested for a named build with supplied signing and change evidence. Expected action: describe version/artifact identity, notes and the remaining supported-operation dependencies. No-action case: upload authority is absent; leave the artifact local and do not invoke distribution.
- Trigger: supplied upload output reports acceptance but no completed processing state. Expected action: report upload acceptance only and identify the missing status evidence. No-action case: no account/status-read authority exists; do not poll, retry or claim tester availability.
- Trigger: a workflow targets an existing tester group whose automatic distribution behavior is unknown. Expected action: identify the uncertain audience/notification effect. No-action case: do not assume upload-only scope permits notifications or change group settings.

Report guidance saved, project preparation actually completed, artifact/signing evidence, upload state and distribution state separately. No named app, actual versions, artifact, release-note facts or supported account access was supplied for this roadmap change. No real workflow was authored or executed; signing, upload and distribution behavior remain unverified.

Preserve unrelated work/private data and keep the coordinator unchanged. No tests, checks, fixtures, builds, evaluations, benchmarks, delegation, commits/push, installation, publication, spending or account changes. Installed caches and QMD indexes remain unchanged; cloud synchronization, university RAG, training and background automation stay inactive.

Source basis: original synthesis from roadmap item 039, its existing prerequisite references and linked Apple TestFlight documentation consulted on 27 September 2026. No app/account operation was performed.

## App Store review guidance

Roadmap item 038. Use for instruction maintenance or a requested review of a named app against applicable official submission requirements. Reuse the parent SwiftUI skill, [release readiness](../../release-readiness-and-observability/SKILL.md), [privacy manifests](../../privacy-review/references/privacy-manifests.md) and [signing diagnostics](xcodebuild-error-taxonomy.md#code-signing-and-provisioning). Use architecture-review only for relevant feature/data boundaries. Do not create a compliance specialist, blanket audit or submission automation.

### Establish the app and applicable rules

For project review, identify the named app, platform, version/build/source revision, actual toolchain/SDK, intended storefronts/distribution path, feature/business model and supplied metadata or review correspondence. Separate the proposed release from an older accepted build. Missing source, build evidence, requirements or supported access remains explicit; do not open accounts or run the app to manufacture it.

Consult current [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and relevant official submission documentation at review time. Record retrieval date and the precise applicable section alongside each finding. Verify exceptions, platform/region conditions and effective dates before applying a rule; do not freeze remembered purchase, privacy or submission rules into a universal checklist. A guideline interpretation is not Apple's decision or legal certification.

Use the app's actual features to select deeper review: account/data handling, purchases/subscriptions, user content, sensitive capabilities or other relevant categories. Do not assume every app needs every category. Determine applicability from evidence and current official rules before claiming a violation. For material legal questions, use the relevant legal route and jurisdiction rather than treating App Store guidance as complete legal advice.

### Tie requirements to evidence

For each relevant concern, record the rule/source/date, applicability rationale, app/build evidence, assessment and smallest correction or missing fact. Distinguish supported concern, unresolved interpretation, missing evidence and no issue found within the inspected scope. Do not infer failure merely from absent evidence or mark an unreviewed requirement satisfied.

Compare supplied metadata and feature descriptions with the intended build and available behavior evidence. Use Apple's [required-property reference](https://developer.apple.com/help/app-store-connect/reference/app-information/required-localizable-and-editable-properties) for applicable submission fields rather than inventing a permanent field list. Check the relevant locale/version relationship; a completed template is not proof that its claims are accurate.

Apple's pre-submission guidance addresses app completeness, accurate metadata, reviewer access and explanations of non-obvious features. Assess supplied evidence for these areas, preserving the distinction between documented intent and tested behavior. Do not create reviewer accounts, expose real credentials, activate backend services or execute tests under this roadmap scope. If reviewer access is required but unavailable, report that dependency without copying secrets into the plugin or report.

Reuse privacy guidance to reconcile actual app/SDK data behavior with declarations; a manifest, policy URL or previous acceptance does not prove present compliance. Do not prepare affirmative privacy answers from guesses. Keep signing/build compatibility evidence separate from review-policy assessment and release readiness. Review permission does not authorise code, declaration or store-metadata changes.

### Submission and uncertainty boundaries

Apple's [submission workflow](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app) distinguishes preparing an app version for review from actually submitting it. Reuse [connector operation boundaries](../../architecture-review/references/backend-api-contracts.md#typed-connector-operation-contract) for any later authorised App Store Connect operation. Reads, edits, uploads, submission, distribution and release remain distinct effects.

For supplied rejection correspondence, tie the stated concern to the exact app version and cited rule. Separate Apple's stated reason from hypotheses; propose the smallest evidence-backed response or correction. Do not hide behavior from reviewers, fabricate supporting evidence, contact Apple, submit an appeal or resubmit automatically. Drafting review notes or an explanation, when requested, does not authorise sending it.

Conclude with findings and unassessed areas, not an acceptance probability, guarantee or certification. A source review, passing tests, successful upload or historical approval cannot guarantee the next decision. No issue found in limited evidence is narrower than full compliance. Preserve uncertainty when official requirements or applicability are ambiguous rather than inventing a definitive answer.

### Acceptance examples and reporting

Prose examples, not checks or fixtures:

- Trigger: supplied metadata describes a feature absent from the named build's source/evidence. Expected action: identify the discrepancy and applicable current metadata requirement, then propose a scoped correction. No-action case: only an idea is supplied; do not claim the build fails review or edit store metadata.
- Trigger: a named app's account-dependent flow lacks supplied reviewer-access information. Expected action: identify the review-access dependency and safe preparation needed. No-action case: no account authority exists; do not create credentials, log in or enable services.
- Trigger: a rejection cites a rule whose regional applicability is uncertain. Expected action: consult the current official section and state the unresolved facts. No-action case: do not promise acceptance after a guessed fix or submit an appeal.

Report saved guidance separately from inspected official sources/app evidence, actual operations and unverified behavior. No named app, actual tool versions, submission materials or operation-specific access was supplied for this instruction change. No app compliance determination, review submission or acceptance is established.

Preserve unrelated work and private data. No tests, checks, fixtures, builds, evaluations, benchmarks, delegation, commits/push, provider installation, publication, spending or account changes. Keep coordinator routes minimal, installed caches/QMD indexes unchanged, and cloud synchronization, university RAG, training and background automation inactive.

### Source basis

Original roadmap guidance informed by the official Apple pages linked above, consulted on 27 September 2026. Recheck their current requirements for a real app review. No private app/account access, execution or submission occurred.
