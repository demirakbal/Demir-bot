---
name: scientific-visualization
description: "Design, reproduce or audit a research figure against source rows, units, denominators and a stated claim."
---

# Scientific Visualization

Start from a claim and its source rows. Preserve an untouched input. Record definitions, units, exclusions, sample sizes, grouping and missing data. Keep replicates separate from independent subjects. For unsupported claims, narrow the caption or state that the data cannot answer the question.

1. Select the comparison before the chart. Use dots for small groups, lines for ordered observations, intervals for uncertainty and scatterplots for paired measurements. State whether intervals are SD, SE or confidence intervals and how they were derived. Never invent uncertainty.
2. Independently recompute from raw rows. Use [figure.py](tools/figure.py) for a simple [counts and proportions example](examples/counts.json). Check labels, group membership, denominators, missing rows, axis scale, rounding and the connection between claim and statistic. Use a zero baseline for bars.
3. Include units, legible labels, non-color cues, data source, a descriptive caption and a text alternative. Inspect the final export at reading size and in grayscale when possible. Check cropping, contrast and whether the conclusion holds. Preserve the editable code and values when requested.

For proportions, choose bar, dot or line. Use an explicit order for lines. Enable Wilson intervals only for independent binomial observations. Use --check to compare an existing SVG to its source. See the [local example](README.md).

**Example.** Two groups have 8/10 and 12/20 successful trials. Show 80% and 60% with both denominators. Do not infer significance, independence or causation from this difference.
