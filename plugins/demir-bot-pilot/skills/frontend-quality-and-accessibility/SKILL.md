---
name: frontend-quality-and-accessibility
description: "Build or review a front end with responsive layout, interaction and accessibility requirements."
---

# Frontend quality and accessibility

1. Follow the existing design tokens, components and requested visual boundaries. For a text-only request preserve controls, markup structure and styling.

2. Distinguish a reported symptom, a proposed fix and observed browser behaviour. When the evidence is limited to markup or a description, say which keyboard, focus and screen reader behaviours still need a live check. Check keyboard order, visible focus, contrast and narrow-screen layout in scope. Cover loading, error, empty and success states. Preserve readable content without script or motion.

3. When building a scroll narrative keep native scrolling, anchor links and skip controls. Use static key states with prefers-reduced-motion. Stop offscreen playback and offer a pause control. Verify both modes when requested.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
