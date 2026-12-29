# Visual debugging

Turn a recording into a timeline with a failure interval and reproduction steps.

## When did the interface first show the wrong state?

> At 2.4 seconds the save is pending. At 3.2 seconds it says missing. At 6.1 seconds the file appears. What can we conclude?

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/timeline.py examples/events.json
```

The last matching observation is at 2.4 seconds. The first visible mismatch is at 3.2 seconds. The report leaves the cause unknown. A pending save that appears missing is different from a confirmed deletion.

## Using your own material

Use a supported video viewer or inspect the frames yourself. Record expected and observed labels at increasing timestamps. The helper compares those annotations. It does not decode video or reproduce the failure. Keep recordings and personal identifiers private.

## Choose this workflow

Use this when the goal is to reproduce a defect. If the recording shows how a new feature should behave, move to [demonstration-based development](../demonstration-development/README.md).

Use `$demir-bot-pilot:visual-debugging` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).

## Design references

[akashp1712/screenrec-bug-repro](https://github.com/akashp1712/screenrec-bug-repro/tree/86cf901ffbb4528a03179cf8d1087a9872d9b951) · [invlwz/software-testing-skill](https://github.com/invlwz/software-testing-skill/tree/2db9fa4c79ea94d1ebb6a2da7152ecd81f3c9fb0)

[Workflow instructions](SKILL.md)
