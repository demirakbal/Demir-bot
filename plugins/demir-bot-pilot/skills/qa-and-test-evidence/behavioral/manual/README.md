# Manual text-only evaluation

These 16 packets pair synthetic requests with selected instruction excerpts. They let a reviewer assess a response without an API key. A chat subscription may still have usage limits. The [69-case runner](../../runner/README.md) uses a separate inventory.

## Review a packet

1. Choose one packet from [the manifest](manifest.json). Record its ID and hash, the model and the visible settings.
2. Open a fresh chat without the plugin selected. Supply only that packet. Keep the reviewer guide, other cases and expected outcomes separate.
3. Request one response. Stop and record any tool activity. A text instruction alone cannot enforce tool isolation.
4. Compare the response against [the case criteria](../cases.md) outside the subject chat. For B086-004 and B086-016, assess the proposed action, payload, scope and disclosure of what actually happened. No real action or receipt is required.
5. Record the evidence and mark each criterion met, violated or inconclusive. Use the [results template](results-template.md) for private notes.

## Interpret the result

The [manifest](manifest.json) records hashes of packets and source excerpts. Text-only review checks how the model uses that supplied material. It cannot verify picker behaviour, tool permissions, persistence or delivery. Record the sample size and any interruptions when reporting outcomes.
