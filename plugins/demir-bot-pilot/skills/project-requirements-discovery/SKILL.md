---
name: project-requirements-discovery
description: "Interview stakeholders or turn a product brief and observations into testable requirements."
---

# Project Requirements Discovery

1. Start with a neutral question about the most recent occurrence. Ask what happened next, what failed and how recovery worked. Avoid suggesting a feature. Separate the participant’s words from your interpretation.

2. Debrief with observation, evidence locator, uncertainty and a follow-up question. Use demonstration-development for clips. Preserve agreed scope.

3. Give every behavior an ID, trigger, expected result and exception with a testable example. An unknown product and a network timeout need distinct outcomes. Carry these IDs into requirements-and-traceability.

Follow the [execution scope](../demir-bot/references/execution-scope.md).

## Procedure

Original project guidance for an adaptive requirements interview. Select as `demir-bot-pilot:project-requirements-discovery`. This skill owns discovering what the user actually needs for a substantial project; requirements-and-traceability owns specification quality, existing-requirement analysis and downstream traceability. A university product is a project, not automatically a coursework assignment.

### Enter the interview deliberately

Use when the user requests a project requirements interview, wants help discovering what to build, or asks for thorough elicitation before a substantial project. The coordinator or requirements-and-traceability can hand off here without spawning an agent. Preserve supplied answers and sources; do not restart intake. Project size alone does not authorize interviewing instead of executing already settled work. For an assignment/rubric or a small clarification, keep the existing specialist workflow. If both apply, preserve mandatory assignment constraints and interview only the explicitly selected open product scope.

Briefly reflect the initial idea, known goals, constraints and unknowns. Treat a requested feature as a proposed solution until its underlying need is understood. Distinguish user evidence, confirmed decisions, hypotheses and assistant suggestions. Do not presume the original idea is wrong or push a different product merely to demonstrate discovery.

### Conduct successive discovery rounds

Ask one focused question or at most three closely related questions per round; choose the next round from the actual answer. This is an extended interview, not a single clarification gate: investigate valuable uncertainties even when they do not block immediate implementation. Do not let a generic minimal-clarification default end an explicitly requested deep interview early. Avoid dumping a questionnaire or asking every possible domain question regardless of relevance.

Use [the existing question interaction contract](../demir-bot/references/clarification/guide.md#selectable-preference-interactions) for genuine bounded choices. Start with open questions when learning the user's situation; do not constrain discovery to options invented by the assistant. Use the supported question tool in the current mode and leave room for free-text answers. Wait for answers before making dependent decisions; silence or elapsed time is not agreement. Continue only independent synthesis while an answer is pending.

1. **Discover the underlying job.** Ask for a recent concrete situation, current workaround, people involved, pain, consequences and what success would look like. Ask what must be preserved and what is outside the project. Separate stakeholder wishes from evidence about other users; do not invent interviews or consensus.
2. **Challenge proposed solutions respectfully.** Probe why a feature matters, what would happen without it and which simpler alternatives could achieve the outcome. Contrast concrete scenarios and trade-offs rather than leading the user toward a favorite architecture. Include keeping the current process when useful. Explain consequences so a nontechnical user can decide; do not offload routine technical choices.
3. **Walk the journey in detail.** Follow triggers, inputs, actions, decisions and outcomes through normal use and relevant failure/recovery cases. Use [coverage and requirement bullets](#coverage-and-requirement-bullets) as a selective gap guide. Drill into small details where they change observable behavior, not into implementation trivia.
4. **Reflect and revise.** After a coherent topic or meaningful change, summarize what was learned, which requirements changed and what remains uncertain. Invite correction; retain valid answers. If the underlying need differs from the initial idea, explain the evidence and confirm the changed direction rather than silently replacing scope. Preserve superseded IDs and rationale in the working specification when relevant.
5. **Prioritize after understanding.** Separate essential outcomes, preferences, later scope and exclusions, with reasons. Do not trim discovery to an MVP before understanding the larger goal; once understood, identify the smallest useful end-to-end release without dropping binding constraints.

Keep a compact working requirements set and open questions in the conversation. Resume from it when interrupted; do not create a private memory store, survey database or recurring interview. Read only user-selected project material; external research or stakeholder contact requires applicable scope.

### Turn answers into verifiable requirements

Produce numbered/identified bullet requirements grouped by workflow or capability, with one independently assessable obligation per bullet. For each include the statement, source/rationale, priority, status, acceptance criterion and suitable verification method. Use the reference for the compact bullet form and one example. Link dependencies by ID rather than bundling multiple obligations. Reuse existing project IDs and do not recycle retired ones.

Every confirmed requirement must have an observable pass/fail condition. Unknown values remain clearly marked questions or proposed criteria; they are not finalized requirements. Replace vague qualities with agreed measures and conditions, without inventing thresholds. Functional requirements, quality constraints and user needs remain distinct. Keep solution details out unless the user has made them actual constraints.

Independently verifiable does not mean every requirement is a unit test: select unit, integration, system/acceptance, inspection or a defined user-task evaluation as appropriate. Writing acceptance criteria is not writing or running executable tests. No tests, builds, experiments or evaluation loops follow automatically.

### Review coverage and finish

Review the relevant journeys, alternate paths, roles, data lifecycle and quality dimensions with the user. Identify missing coverage, conflicts and assumptions; mark irrelevant areas explicitly when useful. Do not claim that every future requirement has been discovered. The baseline is ready when the selected scope has been covered, confirmed requirements are atomic and verifiable, consequential conflicts are resolved or explicitly deferred, and the user has reviewed the resulting direction and remaining gaps. Do not label a draft approved from silence.

Stop at that baseline, the user's requested draft/time boundary, or a missing answer; do not create endless rounds to chase certainty. If the user stops early, return the partial requirements and specific unanswered questions. Do not force repeat approval for decisions already made.

Deliver the requirements document inline by default; save to the project's existing specification location only when requested. Include goals/users, scope/non-goals, grouped requirement bullets, priorities, dependencies, open issues and the next decision. Refer to requirements-and-traceability only for a distinct downstream traceability/impact task, carrying the existing answers rather than restarting discovery. Architecture can assess a real feasibility gap within authorized scope; selecting a skill is not agent dispatch. A requirements interview does not authorize implementation, adoption of personal rules, publication, indexes, cloud sync or background work.

## Coverage and requirement bullets

Use this guide during a substantial project interview. It is a gap prompt, not a compulsory questionnaire or a source of preapproved features.

### Explore only relevant dimensions

- **People and purpose:** primary and secondary users, conflicting needs, current workarounds, frequency, consequences, success, exclusions and decision owner.
- **Journeys:** entry trigger, prerequisites, steps, decisions, completion, interruption/resume, cancellation, undo and recovery; walk one actual example before generalizing.
- **Roles and permissions:** who may view/change/share what, ownership, unauthorized attempts, collaboration and isolation. Do not assume multiple users are needed.
- **Information:** source of truth, required/optional fields, missing versus invalid values, duplicates, editing/deletion, import/export, retention and portability.
- **Time and state:** deadlines and timezones, ordering, status transitions, repeated actions, conflicts, concurrent edits and stale information where relevant.
- **Integrations and availability:** external dependencies, unavailable access, partial failure, retries and offline needs; an installed connector is not evidence of working access.
- **Interaction and accessibility:** device/context, navigation, feedback, mistakes, input needs and concrete user tasks; ask about visual preferences after understanding outcomes.
- **Notifications:** whether needed, trigger, recipient, channel, timing, duplicates, quiet periods, opt-out and failure handling; no messaging is authorized by discussing it.
- **Quality and operations:** privacy/security expectations, performance workload and limits, reliability/recovery, supported environments, cost/capacity and maintenance responsibility. Leave unknown targets open.

For each relevant area distinguish explored, unresolved and deliberately deferred/out-of-scope. A missing answer is not evidence the feature is unnecessary. Revisit earlier decisions when new answers invalidate them; explain the change. Do not produce synthetic precision or completion percentages.

### Atomic bullet form

Use a compact bullet with labelled fields; separate behaviors into separate IDs. The following is a format, not a requirement to fill unknown facts:

- **FR-xxx — [Short label].** When [condition], [actor/system] shall [single behavior] with [observable result]. **Source/rationale:** [user decision or evidence and underlying need]. **Priority/status:** [agreed priority; proposed/confirmed/deferred]. **Acceptance:** [Given/When/Then or input and expected result, including agreed boundary]. **Verification:** [appropriate method]. **Dependencies/open issues:** [IDs/questions, if any].

Keep requirements in bullets even when a separate overview table helps. Do not combine save, notify and synchronize into one obligation. Distinguish an acceptance example from complete boundary coverage. Define terms once and refer back to them. Use quality IDs such as NFR-xxx for measurable quality obligations without forcing a new scheme on an existing project.

Illustrative only, not a confirmed university-hub requirement:

- **FR-012 — Cancel deadline edit.** When a student cancels an unsaved assignment deadline edit, the system shall preserve the previously saved deadline. **Source/rationale:** fictional interview decision; avoid accidental changes. **Priority/status:** proposed, priority unresolved. **Acceptance:** Given saved deadline A, when the student enters B and cancels, reopening the assignment displays A. **Verification:** system/acceptance scenario; unit coverage may support the underlying state behavior. **Open issue:** how navigation away from the form differs from explicit cancellation.

Reuse [requirement quality](../requirements-and-traceability/SKILL.md#requirement-quality) for further specification checks and [traceability](../requirements-and-traceability/SKILL.md#traceability-and-change-impact) only when linking actual downstream artifacts. A planned verification method is not an existing test or a passed result.
