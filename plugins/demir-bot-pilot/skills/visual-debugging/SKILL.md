---
name: visual-debugging
description: "Turn a recording or screenshots of a defect into timestamped reproduction steps and a check for the fix. Exclude tutorial summaries."
---

# Visual Debugging

Start with permitted footage or screenshots. Record device, build, environment, starting state and expected result, marking missing details unknown. Keep originals local. Crop identifiers before approved sharing. Use native frame and audio access when available. Captions alone cannot establish a visual defect.

1. Find the last successful state, the action, the first visibly incorrect state and any recovery. Bracket uncertainty between sampled frames. Never extrapolate an exact timestamp from a still.
2. Reduce the sequence to the shortest supported steps. Preserve preconditions such as offline mode or pending writes. Record impact and severity with reasoning. Separate what the recording shows, what the user reports, likely causes and missing evidence.
3. Link a source path or event only after inspecting it. For independent reproduction, require a matching build and permission. Repeat the same steps on the changed build, then vary the adjacent valid state. Label each attempt observed, reproduced, resolved or inconclusive with evidence. A clip grants no editing permission.

Use [timeline.py](tools/timeline.py) with manually observed events to extract the first mismatch. Example input appears in [events.json](examples/events.json). For intermittent failures include attempts and successful controls.

**Example.** A save is pending at 2.4 s. At 3.2 s the UI displays “File missing” and at 6.1 s the file appears. Report a transient false missing state, not a confirmed deletion. Check slow storage and a genuinely absent file separately.
