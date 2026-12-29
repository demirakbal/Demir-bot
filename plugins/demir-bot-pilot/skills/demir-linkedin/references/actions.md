# External action contract

## Capability check

Discover available tools at use time. Installation, a skill file, a signed-in browser and a people-search tool are separate from authenticated publishing permission. Use the private capability record for historical account-specific evidence. Do not call name search a feed or employer-directory search.

LinkedIn documents member sharing with OAuth and `w_member_social`; this does not establish that Demir has a connected publisher. Consult current official documentation when configuring an integration. Do not collect passwords/tokens in conversation, use private endpoints or bypass denied browser/account controls. If a supported UI is used, first establish that the access and requested action are allowed. Unsupported actions stay manual.

## Exact-action approval

Prepare the complete reviewable content first. Show:
- Final text/version and action (publish, comment, reply, invite, message or edit).
- Verified account and destination/person/post/section; disambiguate names.
- Exact media, alt text, links, mentions, visibility and timing where applicable.

Ask explicitly to perform that action; use clickable choices if supported. "Looks good" about a draft, approval of a topic, skill installation, a calendar plan or general growth goals are not publishing permission. A clear affirmative to an exact publish question is sufficient; don't ask again for the same authorized action.

Any material change invalidates approval for the changed version. No auto-publish after a timer or unanswered question. An approved post does not authorize a follow-up comment, DM, connection request, repost or profile change. Batches require explicit itemized approval, never an open-ended recipient list.

## Execution and outcome

After approval and capability confirmation, perform the exact action once. Use idempotency where supported. If a timeout or ambiguous result occurs, inspect supported readback before retrying to avoid duplicate publication. If readback is unavailable, report outcome unconfirmed and stop blind retries. Report the resulting post URL/identifier and tool confirmation when available; distinguish tool-confirmed from readback-confirmed. Do not require unrelated browser tests for this transaction confirmation.

If publishing access is absent, keep the final approved text ready for manual posting and report blocked access, not failed content generation. Offer separate integration setup only if needed; don't invent access or create a scheduled/background workflow as part of skill invocation.

## Current setup evidence

Resolve the active private profile and relevant capabilities.md and publishing-access-history.md entries. Historical access denials apply to their specific routes; do not bypass them. A separate supported provider can have different permissions. Discover tools at use time; account/channel reads never prove publishing.

## Approval and delivery ledger guidance

Read only for persistent publishing queues, multiple workers, stale approvals or uncertain delivery outcomes. Current one-post-at-a-time approval does not require a database. This guidance sends nothing. The separately installed local text-post runtime is described in [Optional local publisher](#optional-local-publisher); read it when using the queue.

Bind approval to immutable final text, attachments/media, destination/account, action and schedule. Preserve exactly what the user approved; hash/version can detect changes but cannot authenticate the approver. Material change invalidates approval. No timers, unanswered questions, inferred consent or general growth goals grant approval.

When implementing a durable publisher later within an explicit request, record draft/version, approved snapshot, authenticated decision, destination and operation ID. Atomically reserve one dispatch attempt and revalidate the approved payload before transport. Store provider receipt/identifier only after supported evidence. Do not append internal metadata to approved public text.

Timeout or missing receipt means unknown, not failed. Hold uncertain attempts; inspect authorized provider evidence before any retry and use supported idempotency semantics where available. Deduplicating local receipts does not guarantee exactly-once external delivery. An in-flight action cannot be assumed recalled; cancellation/revocation requires provider evidence. Keep internal approval metadata private and retention/access scoped.

Source: https://github.com/affaan-m/ECC/blob/main/skills/operator-approval-loop/SKILL.md (reviewed 2026-09-21). Borrowed immutable approval binding, exclusive dispatch and uncertain-outcome handling. Omitted SQL/Python runtime, mandatory contract baseline, automatic internal notices and time-based auto-approval. No implementation tests run.

Reviewed source SHA-256: 6f79952c1498c2748ea13d74ca665c7508ae72068e014e848dee0754e3d650e5

## Optional local publisher

Resolve the active private profile through the bundled demir-bot-pilot:demir-bot skill's references/profile-loading.md. Read `publishing-runtime.md` and local-setup.md there only for a requested operation. They contain host-specific installation evidence and commands, not distributable runtime code. If absent, use supported available capabilities or report the missing setup; do not copy another user's paths/account or install a runtime automatically.

For publishing, preserve exact-action approval, immutable payloads, held uncertain attempts and the trusted-local-caller limitation. Follow actions.md and [Approval and delivery ledger guidance](#approval-and-delivery-ledger-guidance). Installation and account reads never establish publication; no exactly-once delivery guarantee.

Source provenance remains in the private setup record and existing upstream-adaptations.md; resolve original sources before redistribution of executable code.
