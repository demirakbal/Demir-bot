# Planning a barcode scanner

A shopper scans a product and sees an empty result. Should the app ask them to type in the product or try the lookup again? The answer depends on what the app actually knows.

## Request

> Use Demir Bot to plan a barcode scanner for logging food. Users should be able to add an unknown product manually and correct incomplete results. Write acceptance criteria before changing any code.

## Expected decisions

| Lookup result | What the user sees | What a reviewer can check |
| --- | --- | --- |
| The service confirms there is no match. | A form for adding a product. | The scanned barcode is already filled in. |
| The service returns a name but no nutrition data. | An editable product with its name intact. | Missing fields can be completed without retyping the name. |
| The request times out. | A retry option. | Retrying reuses the barcode and the app never labels the product as unknown. |

## From planning to review

[Requirements discovery](../../plugins/demir-bot-pilot/skills/project-requirements-discovery/SKILL.md) surfaces the distinction between an unknown product and a failed lookup. [Traceability](../../plugins/demir-bot-pilot/skills/requirements-and-traceability/SKILL.md) connects each decision to an observable outcome.

For an implementation in [SwiftUI](../../plugins/demir-bot-pilot/skills/swiftui-performance-and-concurrency/SKILL.md), keep the scanned value while waiting for the response. During [review](../../plugins/demir-bot-pilot/skills/qa-and-test-evidence/SKILL.md), check all three outcomes independently. An implementation that opens the manual form after every empty response would fail the timeout case.

This is a worked planning example. [Browse the other examples](../README.md).
