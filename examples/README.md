# Examples

Start with the retrieval demo to see how a search can miss an answer even when it found the right page. You can run it locally with Python 3.11 or later, without a model or API key.

## Reproduce the retrieval example

Run these commands from the repository root.

```sh
skills=plugins/demir-bot-pilot/skills
out=$(mktemp -d)
python3 -B "$skills/project-demonstrations/tools/demo.py" "$out/demo"
python3 -B "$out/demo/score.py" "$out/demo/cases.json"
printf 'Open %s/demo/index.html\n' "$out"
```

Open the printed path in your browser. The report follows three synthetic queries through the [retrieval scorer](../plugins/demir-bot-pilot/skills/ai-rag-evaluation/SKILL.md#local-example). It checks only the first two results for each query.

| Query | Expected page | Outcome |
| --- | --- | --- |
| A | Second result | The page was available to the assistant. |
| B | Third result | The page fell outside the two results supplied to the assistant. |
| C | No answer in the source | The scorer checks this query separately. |

The scorer reports **one hit in two answerable queries (50%)**. In query B, changing how the assistant phrases its answer would leave the missing evidence unresolved. Raising the cutoff to three would include the page.

Use the [project demonstration guide](../plugins/demir-bot-pilot/skills/project-demonstrations/SKILL.md#export-the-walkthrough) to export a one-page PDF or a 45-second silent replay.

## Video and publishing

- [Silent settings change](visual-check.mp4) · Compare the [frame samples](../docs/youtube-learning.md#a-four-second-demo) to see how a short confirmation disappears between frames.
- [Buffer client](buffer_publisher.py) · Follow the [offline setup](../docs/buffer.md) to review a LinkedIn draft and inspect the queue. Live delivery requires separate credentials and approval.

## More offline workflows

| Guide | What to try |
| --- | --- |
| [Requirements from a recording](../plugins/demir-bot-pilot/skills/demonstration-development/SKILL.md#local-example) | Decide whether a second click is necessary or a workaround for slow feedback. |
| [Visual debugging](../plugins/demir-bot-pilot/skills/visual-debugging/SKILL.md#local-example) | Locate the first frame where a pending save appears to be missing. |
| [Research and idea validation](../plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/SKILL.md#local-example) | Compare a proposal with four studies before revealing their identities. |
| [Scientific figures](../plugins/demir-bot-pilot/skills/scientific-visualization/SKILL.md#local-example) | Check how a group with more successes can have a lower success rate. |
| [Interactive learning](../plugins/demir-bot-pilot/skills/interactive-learning/SKILL.md#local-example) | Turn a chapter into a quiz and revisit missed questions. |
| [From repository to skill](../plugins/demir-bot-pilot/skills/repository-to-skill/SKILL.md#local-example) | Compare a draft command with the parser at a specific Git revision. |

[Skill catalogue](../docs/skills.md)
