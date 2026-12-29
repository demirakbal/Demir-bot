---
name: project-demonstrations
description: "Create a project showcase with a working example, architecture map, short walkthrough and matching documentation."
---

# Project Demonstrations

Choose one audience and a single reproducible question. Trace a real input through the code to its output, with paths, symbols and evidence. Use safe synthetic data. Label mockups and inferred edges. Never publish private readings, footage, paths or access tokens.

1. Record the source revision, exact start state, operation, observable result and limits. Use docs and source to map input, processing, storage, external boundaries and output. Link each step to evidence. Never claim a runtime observation from static inspection.
2. Use a shared set of labels and values for a clickable architecture map, a 30–60 second walkthrough, a one-page printable explanation and a README excerpt. [The runnable example](tools/demo.py) generates these views for an offline evaluation. Choose an empty output directory. A timed walkthrough is a script unless a recording was actually created.
3. Use native anchors and keyboard controls. Make all material readable with reduced motion and script disabled. If scrolling effects are requested, use a separate opt-in demo. Do not redesign an existing site. Check a path from start to result and match the final numbers and caveats across outputs.

The example offers optional PDF output and a silent replay of synthetic data. Label the replay clearly and keep it separate from live footage. See the [local example](#local-example).

**Example.** Show which source page a synthetic query retrieved, how support was reviewed and where a ranking failure appears. Keep real student records out of the public example.

## Local example

Connect a working example to its inputs, code and output.

### Can someone reproduce the result?

> Show a recruiter why one of two expected pages was missed. Give them a short walkthrough they can check.

### Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
out=$(mktemp -d)
printf 'Output directory %s\n' "$out"
python3 -B tools/demo.py "$out/demo"
python3 -B "$out/demo/score.py" "$out/demo/cases.json"
```

Open index.html in the new demo directory. Follow Input, Ranking and Result. Compare the second command’s output with report.json. The HTML, README excerpt and 45-second script all use the same result.

### Using your own material

Keep the sibling ai-rag-evaluation skill in place. The command creates a new directory and refuses to replace an existing one. Print the HTML for a one-page handout. The walkthrough is a script based on synthetic rankings, with no live search or recording.

### Export the walkthrough

~~~sh
out=$(mktemp -d)
python3 -B tools/demo.py "$out/demo" --pdf --video
~~~

Open `index.html` and follow the links to the one-page handout and 45-second silent MP4. The video animates a synthetic retrieval example. It contains no screen recording or model session. On wide screens, select **Follow the scroll walkthrough** to highlight the active step. The three links also work without scripts or motion.

The PDF requires ReportLab. The video requires Pillow, FFmpeg with libx264 and DejaVu Sans, Helvetica or Arial. Omit either flag to skip that dependency. The default HTML needs neither.

### Choose this workflow

Use this to explain how working code produced a result. For the scoring rules and alternate retrieval cases, see [AI and RAG evaluation](../ai-rag-evaluation/SKILL.md#local-example).

### Design references

[felipesalinasr/show-my-code](https://github.com/felipesalinasr/show-my-code/tree/acfacc795f5fdcbb1cfb50f470ff9ec45ff7c4ea) · [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram/tree/f964cb366db4eb65f98c4a754321ca6a349cdc1d) · [Motionsites-AI/cinematic-scroll](https://github.com/Motionsites-AI/cinematic-scroll/tree/31a0f83770e50f689eb3f6c6cd28430b2f31a47f)
