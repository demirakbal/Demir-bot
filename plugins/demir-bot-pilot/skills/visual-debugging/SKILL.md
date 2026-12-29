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

## Local example

Turn a recording into a timeline with a failure interval and reproduction steps.

### When did the interface first show the wrong state?

> At 2.4 seconds the save is pending. At 3.2 seconds it says missing. At 6.1 seconds the file appears. What can we conclude?

### Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/timeline.py examples/events.json
```

The last matching observation is at 2.4 seconds. The first visible mismatch is at 3.2 seconds. The report leaves the cause unknown. A pending save that appears missing is different from a confirmed deletion.

### Using your own material

Use a supported video viewer or inspect the frames yourself. Record expected and observed labels at increasing timestamps. The helper compares those annotations. It does not decode video or reproduce the failure. Keep recordings and personal identifiers private.

### Choose this workflow

Use this when the goal is to reproduce a defect. If the recording shows how a new feature should behave, move to [demonstration-based development](../demonstration-development/SKILL.md#local-example).

### Design references

[akashp1712/screenrec-bug-repro](https://github.com/akashp1712/screenrec-bug-repro/tree/86cf901ffbb4528a03179cf8d1087a9872d9b951) · [invlwz/software-testing-skill](https://github.com/invlwz/software-testing-skill/tree/2db9fa4c79ea94d1ebb6a2da7152ecd81f3c9fb0)
