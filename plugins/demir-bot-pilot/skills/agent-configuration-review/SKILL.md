---
name: agent-configuration-review
description: "Review agent configuration, skill selection conflicts and instruction overhead."
---

# Agent configuration review

1. List names, descriptions, scopes and effects. Compare exact duplicates and ambiguous neighbors with the optional [catalogue audit](tools/catalogue.py). Count description bytes separately from measured tokens.

2. For each change replay a direct example, an unrelated request and an ambiguous case with fixed settings. Record actual selection and answer separately. An offline similarity score only suggests cases.

3. Reduce one ambiguity at a time. Preserve required shortcuts through migration guidance. Reverse the change if it introduces wrong routing, extra action or permission loss.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
