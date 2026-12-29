# Worked examples

Choose a question below. Each guide includes a prompt, an example and a way to check the result. The Python helpers are optional. You can read the prompts and try them in a compatible host without running a script.

| Workflow | Start with a question | What it does |
| --- | --- | --- |
| [AI and RAG evaluation](../plugins/demir-bot-pilot/skills/ai-rag-evaluation/README.md) | Why did search miss the right slide? | Separate a missing page, a low rank and an unsupported answer. |
| [Visual debugging](../plugins/demir-bot-pilot/skills/visual-debugging/README.md) | When did the interface first show the wrong state? | Turn a recording into a timeline with a failure interval and reproduction steps. |
| [Demonstration-based development](../plugins/demir-bot-pilot/skills/demonstration-development/README.md) | Which part of the demo should become a feature? | Translate a recorded interaction into requirements, exceptions and accessible alternatives. |
| [Repository to skill](../plugins/demir-bot-pilot/skills/repository-to-skill/README.md) | Does the example use a real command? | Verify a proposed guide against a specific Git revision before adopting it. |
| [Scientific visualization](../plugins/demir-bot-pilot/skills/scientific-visualization/README.md) | Are the bars labeled correctly? | Recompute counts and check the denominator before exporting a figure. |
| [Project demonstrations](../plugins/demir-bot-pilot/skills/project-demonstrations/README.md) | Can someone reproduce the result? | Connect a working example to its inputs, code and output. |
| [Research and idea validation](../plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/README.md) | How does an idea compare with four studies? | Trace supplied citations, export checked metadata and compare blinded reviews. |
| [Interactive learning](../plugins/demir-bot-pilot/skills/interactive-learning/README.md) | Can I recall the difference between precision and recall? | Study a short lesson, ask for hints and revisit missed questions. |

[Browse the full catalogue and preview automatic selection](skills.md).

## Reproduce the retrieval example

From the repository root, choose a new output directory and run the demo with Python 3.11 or later.

```sh
skills=plugins/demir-bot-pilot/skills
out=$(mktemp -d)
python3 -B "$skills/project-demonstrations/tools/demo.py" "$out/demo"
python3 -B "$out/demo/score.py" "$out/demo/cases.json"
printf 'Open %s/demo/index.html\n' "$out"
```

The example uses three synthetic traces. The search reads two pages per query. In one case the right page ranks third, which makes the answer unavailable even though the page was parsed. One of two answerable questions succeeds. The third question has no answer and is scored separately. The 50% hit rate belongs to this fixture.

For a printable handout or silent video, follow the [optional export steps](../plugins/demir-bot-pilot/skills/project-demonstrations/README.md#export-the-walkthrough). The video is a silent replay of the example.

## Update older shortcuts

Five former entry points now live inside existing workflows. Replace old picker selections with the names below. Demir Bot can [look up the previous names](../plugins/demir-bot-pilot/skills/demir-bot/references/legacy-routes.json) when they arrive in ordinary text. The map cannot restore a retired picker entry.

| Previous shortcut | Choose now | What to request |
| --- | --- | --- |
| clarify-and-execute | demir-bot | Resolve material ambiguities before proceeding. |
| context-efficiency | demir-bot | Reuse relevant sources or prepare a handoff. |
| automated-assignment-completer | assignment-planning-and-delivery | Complete agreed stages in order within course rules. |
| email-tone | personal-writing | Apply the email profile to a draft. |
| linkedin-tone | personal-writing | Apply the LinkedIn profile. For account actions use demir-linkedin. |

Keep both [writing profiles](tone-setup.md) where they are. A one-off correction applies to the current draft. Publishing still requires the approved final content and destination.

[Install locally](installation.md) · [Design credits](credits.md) · [All skills](skills.md)
