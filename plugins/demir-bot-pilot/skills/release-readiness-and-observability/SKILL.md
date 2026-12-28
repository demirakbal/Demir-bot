---
name: release-readiness-and-observability
description: "Assess a release candidate, deployment, migration, monitoring signals or recovery plan."
---

# Release readiness and observability

1. Freeze the candidate and known good predecessor. Identify permissions, affected users and evidence per target. Separate preparation from actual publication.

2. For deployment check version and health. For migration verify counts, recoverability and data integrity. For monitoring define a signal, threshold, owner and response. For rollback restore a known good version then repeat failed cases.

3. Hold a target on private data exposure or broken workflows. Record the exact observed result and remaining limits. Never imply automatic monitoring.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
