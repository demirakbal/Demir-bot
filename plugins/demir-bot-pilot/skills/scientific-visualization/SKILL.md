---
name: scientific-visualization
description: "Design, reproduce or audit a research figure against source rows, units, denominators and a stated claim."
---

# Scientific Visualization

Start from a claim and its source rows. Preserve an untouched input. Record definitions, units, exclusions, sample sizes, grouping and missing data. Keep replicates separate from independent subjects. For unsupported claims, narrow the caption or state that the data cannot answer the question.

1. Select the comparison before the chart. Use dots for small groups, lines for ordered observations, intervals for uncertainty and scatterplots for paired measurements. State whether intervals are SD, SE or confidence intervals and how they were derived. Never invent uncertainty.
2. Independently recompute from raw rows. Use [figure.py](tools/figure.py) for a simple [counts and proportions example](examples/counts.json). Check labels, group membership, denominators, missing rows, axis scale, rounding and the connection between claim and statistic. Use a zero baseline for bars.
3. Include units, legible labels, non-color cues, data source, a descriptive caption and a text alternative. Inspect the final export at reading size and in grayscale when possible. Check cropping, contrast and whether the conclusion holds. Preserve the editable code and values when requested.

For proportions, choose bar, dot or line. Use an explicit order for lines. Enable Wilson intervals only for independent binomial observations. Use --check to compare an existing SVG to its source. See the [local example](#local-example).

**Example.** Two groups have 8/10 and 12/20 successful trials. Show 80% and 60% with both denominators. Do not infer significance, independence or causation from this difference.

## Local example

Recompute counts and check the denominator before exporting a figure.

### Are the bars labeled correctly?

> Compare 8 of 10 successful trials with 12 of 20. Does the group with more successes have the higher rate?

### Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
out=$(mktemp -d)
printf 'Output directory %s\n' "$out"
python3 -B tools/figure.py examples/counts.json "$out/trials.svg"
```

Group A has the higher rate at 80% versus 60% for Group B. The SVG contains direct labels, counts and a text alternative. This descriptive comparison does not establish significance.

### Using your own material

Check the independent totals in reviewed_counts against the raw rows. In a copy of the fixture, swap the group labels or change one denominator. The export should stop. Open the saved SVG and check that all labels fit.

### Plot ordered observations

~~~sh
out=$(mktemp -d)
python3 -B tools/figure.py examples/ordered.json "$out/batches.svg"
python3 -B tools/figure.py examples/ordered.json "$out/batches.svg" --check
~~~

The [three synthetic batches](examples/ordered.json) have rates of 80%, 60% and 90%. Choose `bar` or `dot` for unordered categories. Use `line` with an explicit `order` for ordered observations. Set `interval` to `wilson95` only when independent binomial trials are justified. Otherwise omit it. The check compares marks, axes, labels and canvas dimensions against the source. Inspect the final rendering for legibility.

### Choose this workflow

Use this to check a figure against its source data. If the main question is how a study relates to prior work, use the [research guide](../deep-research-and-idea-validation/SKILL.md#local-example).

### Design references

[JLSteenwyk/iris](https://github.com/JLSteenwyk/iris/tree/b06c611ad311ceb875e5253aeb75fe9481b49d3b)
