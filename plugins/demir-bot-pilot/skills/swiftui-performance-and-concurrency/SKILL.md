---
name: swiftui-performance-and-concurrency
description: "Diagnose SwiftUI state, responsiveness, stale async results and Apple API availability."
---

# SwiftUI performance and concurrency

1. Determine the SDK and minimum OS from project settings. Check unfamiliar APIs against current Apple documentation and record the introduction version. Guard newer calls with availability checks and keep a supported fallback.

2. Assign each async load a stable owner and a generation ID. Cancel obsolete tasks and compare IDs immediately before actor-isolated success or error publication. Respect disappearance and cancellation.

3. For a requested check, start A then B. Complete B first and deliver A late, including an error. B must remain visible and A must never clear its loading state prematurely.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
