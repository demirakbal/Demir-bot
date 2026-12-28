---
name: qa-and-test-evidence
description: "Plan or run scoped verification, reproduce defects or assess test evidence when requested."
---

# QA and Test Evidence

1. Separate permission to design, execute and repair. Record the version, environment, exact inputs, oracle and actual outcome for each authorized run. Preserve failures and unknowns.

2. For recorded failures use visual-debugging. Replay the shortest steps independently and compare the same environment after the fix. For AI failures use ai-rag-evaluation to isolate retrieval, generation and routing.

3. Check severity against user impact. A clip, a simulated trigger and a passing unit test answer different questions. Specify the boundary each one covers.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
