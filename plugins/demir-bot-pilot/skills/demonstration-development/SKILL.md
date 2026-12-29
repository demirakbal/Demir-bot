---
name: demonstration-development
description: "Derive requirements, state transitions and exceptions for an original feature from a demonstration. Route defects to visual-debugging."
---

# Demonstration-Based Development

Use a demonstration to identify desired behavior. Keep the target product’s identity and design system. Do not copy protected footage, artwork or code. A recorded workaround or bug is never an implicit requirement.

1. Identify the user goal and initial state. Mark each time range desired, problem, workaround, counterexample or uncertain. Capture input method, gesture, delay, transition, navigation and persistent changes. Mark inferences and ask only about material ambiguity.
2. Translate each desired segment to a requirement ID, starting state, action, visible outcome and source interval. Specify cancellation, retries, focus, back navigation and both keyboard activation and a reduced-motion alternative. Specify a static state change that communicates the result without animation. Include that path in the acceptance criteria. Keep observed timings separate from performance goals.
3. Give acceptance examples for success and failure. Trace them to the IDs, affected components and open questions. With a review-only request stop here. Implement only the agreed behaviors when requested. Preserve test permissions.

[check_spec.py](tools/check_spec.py) checks a [sample state flow](examples/flow.json) for duplicate IDs, missing transitions, unsupported requirements and missing alternatives. It checks structure, not the contents of video.

**Example.** A workout clip shows a double tap after slow feedback. Specify one save with a pending indicator and repeated-tap protection. On failure retain edits and offer retry. Treat double tapping as a workaround unless confirmed.

## Local example

Translate a recorded interaction into requirements, exceptions and accessible alternatives.

### Which part of the demo should become a feature?

> In the recording someone taps Save twice because feedback is slow. Specify the intended behavior. Review only.

### Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/check_spec.py examples/flow.json
```

R1 passes the structural check. It requires a single save, preserves edits on failure and offers a keyboard interaction. The second tap stays a workaround.

### Using your own material

In a copy of the JSON, change the requirement source to clip2. The checker rejects that inference without an approved exception. Use your own design and inspect the recording separately. This tool validates the written flow.

### Choose this workflow

Use this to turn observed behaviour into a feature brief. For a recording of something that went wrong, use [visual debugging](../visual-debugging/SKILL.md#local-example).

### Design references

[Fable-Forge/show2build](https://github.com/Fable-Forge/show2build/tree/31d9ae7a0f77ee29930e92e9e58a23f3144d8cf8)
