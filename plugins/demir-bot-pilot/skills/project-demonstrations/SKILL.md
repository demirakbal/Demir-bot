---
name: project-demonstrations
description: "Create a project showcase with a working example, architecture map, short walkthrough and matching documentation."
---

# Project Demonstrations

Choose one audience and a single reproducible question. Trace a real input through the code to its output, with paths, symbols and evidence. Use safe synthetic data. Label mockups and inferred edges. Never publish private readings, footage, paths or access tokens.

1. Record the source revision, exact start state, operation, observable result and limits. Use docs and source to map input, processing, storage, external boundaries and output. Link each step to evidence. Never claim a runtime observation from static inspection.
2. Use a shared set of labels and values for a clickable architecture map, a 30–60 second walkthrough, a one-page printable explanation and a README excerpt. [The runnable example](tools/demo.py) generates these views for an offline evaluation. Choose an empty output directory. A timed walkthrough is a script unless a recording was actually created.
3. Use native anchors and keyboard controls. Make all material readable with reduced motion and script disabled. If scrolling effects are requested, use a separate opt-in demo. Do not redesign an existing site. Check a path from start to result and match the final numbers and caveats across outputs.

The example offers optional PDF output and a silent replay of synthetic data. Label the replay clearly and keep it separate from live footage. See the [local example](README.md).

**Example.** Show which source page a synthetic query retrieved, how support was reviewed and where a ranking failure appears. Keep real student records out of the public example.
