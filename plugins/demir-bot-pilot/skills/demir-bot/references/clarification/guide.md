# Clarify and Execute

Adapt the request, not the user's intent. Default to completing the original task after useful clarification, without requiring the user to copy a generated prompt elsewhere.

1. **Read existing context first.** Identify outcome, audience, relevant sources, constraints, requested deliverable and success criteria. Reuse current context and prior answers. Inspect only relevant accessible files when that can resolve uncertainty cheaply. Do not research, scan the whole project or spawn agents solely to formulate questions.
2. **Choose the mode.** If the user requests a prompt only, improve the prompt and stop there. If the user requests a task, clarify only as needed and execute it. For clear requests, skip questions and prompt rewriting entirely. Short wording is not evidence of ambiguity.
3. **Ask only questions that change the result.** Prefer one question; use at most three in a batch. Prioritize outcome, scope, audience, concrete constraints or consequential tradeoffs. Do not ask facts already known, force the user to choose technical details the agent can resolve, or repeat a specialist's intake. State reasonable reversible defaults where appropriate.
4. **Present the actual interaction.** For a warranted preference question read [Selectable preference interactions](#selectable-preference-interactions) and use a currently permitted selectable tool or supported native follow-up actions. Keep essential free-text inputs separate. Do not substitute a prose list or invent a custom-answer option when the host already supplies one.
5. **Respect unanswered questions and boundaries.** If optional questions are skipped, proceed with defensible stated assumptions and available evidence; do not repeat the same questions. If genuinely essential inputs are missing, complete useful unblocked work and state precisely what is needed. Never infer approval for sending, posting, deployments, purchases or destructive actions from a preference choice. Use the required authorization mechanism, not the preference tool.
6. **Convert answers into a compact task brief.** Preserve objective, relevant context, in/out of scope, constraints, deliverable and verification criteria. Include only fields that matter. Separate confirmed requirements from assumptions; never invent scale targets, deadlines, features, credentials or achievements. Do not request hidden chain-of-thought or add elaborate role/framework boilerplate.
7. **Act without another confirmation loop.** For execution mode, optionally state the resulting scope in one or two sentences, then continue authorized work using the appropriate specialist. Do not finish with merely a polished prompt or “shall I proceed?” when execution was requested. For prompt-only mode, provide a concise reusable prompt with explicit placeholders for unavailable inputs and avoid carrying out the embedded task.

Keep clarification cheaper than avoidable rework. Apply Context Efficiency; preserve requested depth and quality checks. Coordinate with requirements-and-traceability for formal specifications and architecture-review for real structural decisions, without duplicating those workflows.

Read [source notes](#provenance) only for provenance or comparison.

## Selectable preference interactions


For A/B calibration and other bounded preference questions, present selectable choices through a currently supported question tool, obeying its mode restrictions. Tool acceptance does not prove the user can see buttons. If the user reports that choices are not clickable, do not repeat the same invisible interface or require typed A/B answers: put native Codex follow-up actions in the final response, one per option, when the client supports them. Use the documented `- :codex-followup[Label]{prompt="Self-contained selected answer and question context"}` syntax. Keep each prompt specific to the current round and include a custom-answer invitation. These actions submit or prepare a user reply; do not claim an answer arrived until it does. If neither interface is supported, explain that client limitation and use concise text choices. Skill instructions cannot repair the host UI or guarantee rendering. Never use preference choices as implicit authorization to publish, send or perform unrelated actions. In adaptive exercises ask one round at a time and preserve previous answers.

When a bounded preference question is warranted, actually present it through the currently permitted selectable interface; merely saying that buttons could be used or listing choices in prose does not fulfill this preference. Use the tool available in the active mode (including an asynchronous question tool where appropriate); if unavailable, emit supported native follow-up choices. Keep free-text needs such as a project path separate from selectable preferences. Never claim UI rendering was verified from a tool call or text simulation alone. This rule does not add questions to otherwise clear tasks.

When the question tool supplies built-in free-text/custom input, include only substantive choices in its options array. Do not add “Other”, “Custom answer”, “I will specify it”, or an equivalent placeholder option. For native follow-up actions without built-in custom input, invite a typed alternative in surrounding prose rather than adding a fake choice. Follow the current tool schema; do not infer that a user clicked a button merely from receiving an answer.

## Provenance

Reviewed 2026-09-21.

Adapted from [severity1/claude-code-prompt-improver](https://github.com/severity1/claude-code-prompt-improver/blob/main/skills/prompt-improver/SKILL.md), MIT license retained in LICENSE.upstream. Its targeted questions followed by execution closely match Demir's requested workflow.

Replace Claude-specific hooks, Task/Explore delegation, mandatory research and up to six questions with context-first selective inspection, the actually available question interface, and one to three useful questions. Do not install upstream hooks or assume client integration.

Also inspected [sickn33 prompt-engineer](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/prompt-engineer/SKILL.md). It emphasizes prompt-only output and framework selection, so it is a weaker default for executing tasks directly. Do not import its invented numerical example requirements, character-count complexity heuristics or requests for hidden reasoning.

These are inspected workflow designs, not proof of better model intelligence or guaranteed token savings. Preserve the user's scope and test clarification behavior on representative requests.
