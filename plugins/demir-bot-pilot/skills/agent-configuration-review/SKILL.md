---
name: agent-configuration-review
description: "Review agent configuration, skill selection conflicts and instruction overhead."
---

# Agent configuration review

1. List names, descriptions, scopes and effects. Compare exact duplicates and ambiguous neighbors with the optional [catalogue audit](tools/catalogue.py). Count description bytes separately from measured tokens.

2. For each change replay a direct example, an unrelated request and an ambiguous case with fixed settings. Record actual selection and answer separately. An offline similarity score only suggests cases.

3. Reduce one ambiguity at a time. Preserve required shortcuts through migration guidance. Reverse the change if it introduces wrong routing, extra action or permission loss.

Follow the [execution scope](../demir-bot/references/execution-scope.md).

## Procedure

Reuse Demir Bot's capability register and inspect only the authorized configuration surface. Identify the actual host, active configuration and scope; distinguish runtime settings from templates, plugin caches and example files. A saved instruction is not proof of runtime enforcement or authentication.

Read relevant tool permissions, sandbox/approval settings, hook entrypoints and MCP transport/dependency configuration. Assess consequential write/network access, trust boundaries between retrieved data and instructions, credential handling, package pinning/update paths, automatic script execution and unexpected persistence. Never print secret values or invoke credential helpers just to inspect them. Read limited needed fields; no sweeping home-directory, keychain or account scan.

Describe each finding with location, observed behavior/configuration, plausible effect, confidence and smallest relevant mitigation. A powerful tool or remote endpoint is not inherently malicious; assess authorization and controls. Missing hooks, absent deny lists or an unavailable scanner do not alone prove insecurity. Preserve applicable host-enforced restrictions; no bypasses or weakening safeguards for convenience.

AgentShield is an optional scanner, not required. Check the [Optional local scanner](#optional-local-scanner) section before use. Before any requested install/run, inspect its current supported adapter, version, dependencies, data destinations and command scope using official source. No unpinned npx execution, --fix, external model analysis, paid calls, CI installation or generated reports by default. Scan output is evidence to triage, not a security certification or trustworthy numeric score. This instruction workflow can complete a source review without installing AgentShield.

Route actual application vulnerability reviews to Codex Security and data-handling questions to privacy-review only when relevant. Do not duplicate findings or launch those workflows automatically. Review is read-only; implement only requested fixes. Do not run scanners/tests, modify permissions, rotate credentials, contact providers or install monitors merely to obtain verification. State what remains unexamined and whether runtime enforcement was tested. Follow deferred cloud sync. Read [Configuration-review provenance](#configuration-review-provenance) for reviewed source and limitations.

For a supplied assistant/runtime failure, use [runtime diagnostics](#bounded-agentruntime-diagnosis) to separate instruction, source/cache, retrieval, tool, dispatch, transport and platform evidence. Do not infer hidden calls or launch reproductions without scope.

## Bounded agent/runtime diagnosis

Use for a supplied assistant failure or an explicitly requested runtime investigation. Record the intended outcome, actual symptom, host/version, relevant source/configuration and supplied sanitized trace. Identify which layer the evidence supports; a changed answer is not by itself proof of a model regression or stale cache. Review source and existing evidence first; reproductions, model calls, scanners and tests remain separate scopes.

| Suspected layer | Evidence to inspect | Contained next step |
|---|---|---|
| Instruction/route | Active owner, actual trigger/exclusions, loaded passage if observed | Correct the implicated rule or route only when edits are authorized; preserve unrelated guidance. |
| Source/cache/index | Canonical source versus selected installed copy, revision/hash and available index record | Name which copy is stale; use supported scoped refresh only with its authority. |
| Retrieval/context | Actual selected record, provenance/date, truncation or missing critical constraint | Reuse the canonical minimal passage; do not rescan all private memory. |
| Tool contract/access | Exposed schema, actual arguments, sanitized error and operation permissions | Fix a concrete schema mismatch or report unavailable/denied access; do not obtain credentials implicitly. |
| Dispatch/model | Actual runtime call site, model choice and observed call/usage metadata | Identify hidden extra calls only when source/trace exposes them; do not infer token costs or unseen thinking. |
| Retry/transport | Logical operation ID, attempts, status/error boundary, raw-versus-filtered output where supplied | Preserve partial/uncertain outcomes and reconcile before a consequential retry. |
| Host/platform | Supported feature/configuration and a specific documented limitation | Report the supported alternative without pretending an instruction can enable an unavailable mode. |

Follow the failing operation through its actual call chain. Distinguish the earliest evidenced failure from downstream symptoms and unsupported hypotheses. Inspect retry ownership across layers so a wrapper and provider do not multiply attempts. Local cancellation and transport timeout do not prove remote cancellation. Preserve unknown completion where necessary; apply the shared action-receipt contract to consequential operations.

For filtered output, inspect the existing unfiltered result only when needed and permitted; do not repeat a mutation to recover a log. Redact secrets/private payloads before sharing diagnostics, and avoid uploading repository traces to another provider without scope. Missing telemetry means unobserved, not zero calls or zero errors. Source configuration cannot prove effective host behavior or discovery.

Acceptance example: a saved specialist is absent from an active catalogue; identify source, installed version and session discovery separately before proposing a scoped refresh/new-session step. No-action case: a successful simple answer does not trigger agent diagnostics or a global environment scan. Return the finding, supporting locator, uncertainty and smallest authorized recovery. No global interception, new agent, automatic retry service, background monitor or evaluation campaign is introduced.

## Optional local scanner

Resolve the active private profile through the installed demir-bot skill's references/profile-loading.md. Read `local-scanner.md` and local-setup.md there only for a requested operation. They contain host-specific installation evidence and commands, not distributable runtime code. If absent, use supported available capabilities or report the missing setup; do not copy another user's paths/account or install a runtime automatically.

Run a scanner only when explicitly requested, with a scoped target and inspected dependency/data-flow behavior. No default scan, fix mode, external-model call or background service.

Source provenance remains in the private setup record and existing upstream-adaptations.md; resolve original sources before redistribution of executable code.

## Configuration-review provenance

Reviewed 2026-09-21. Instruction-level adaptation only; no upstream code/dependencies installed or executed.

### AgentShield README
- Source: https://github.com/affaan-m/agentshield
- Reviewed SHA-256: d4c4832822d2ae55ee2a5f8d550bc61ff5fdac81e79292c6893f16b5657ebcc0

Inspected README sections on permissions, hooks, MCP, runtime-confidence distinctions and scanner options. Adapted qualitative review lenses; omitted grading, auto-fix and default external analysis.
Scanner implementation and dependency tree were not audited or installed. Runtime compatibility and data flow must be inspected before any future requested scanner execution.
Reuses Demir Bot capability-maintenance.md and existing Codex Security/privacy workflows rather than implementing another scanner.
