# Project demonstrations

Connect a working example to its inputs, code and output.

## Can someone reproduce the result?

> Show a recruiter why one of two expected pages was missed. Give them a short walkthrough they can check.

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
out=$(mktemp -d)
printf 'Output directory %s\n' "$out"
python3 -B tools/demo.py "$out/demo"
python3 -B "$out/demo/score.py" "$out/demo/cases.json"
```

Open index.html in the new demo directory. Follow Input, Ranking and Result. Compare the second command’s output with report.json. The HTML, README excerpt and 45-second script all use the same result.

## Using your own material

Keep the sibling ai-rag-evaluation skill in place. The command creates a new directory and refuses to replace an existing one. Print the HTML for a one-page handout. The walkthrough is a script based on synthetic rankings, with no live search or recording.

## Design references

[felipesalinasr/show-my-code](https://github.com/felipesalinasr/show-my-code/tree/acfacc795f5fdcbb1cfb50f470ff9ec45ff7c4ea) · [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram/tree/f964cb366db4eb65f98c4a754321ca6a349cdc1d) · [Motionsites-AI/cinematic-scroll](https://github.com/Motionsites-AI/cinematic-scroll/tree/31a0f83770e50f689eb3f6c6cd28430b2f31a47f)

[Workflow instructions](SKILL.md)
