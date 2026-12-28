# Scientific visualization

Recompute counts and check the denominator before exporting a figure.

## Are the bars labeled correctly?

> Compare 8 of 10 successful trials with 12 of 20. Does the group with more successes have the higher rate?

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
out=$(mktemp -d)
printf 'Output directory %s\n' "$out"
python3 -B tools/figure.py examples/counts.json "$out/trials.svg"
```

Group A has the higher rate at 80% versus 60% for Group B. The SVG contains direct labels, counts and a text alternative. This descriptive comparison does not establish significance.

## Using your own material

Check the independent totals in reviewed_counts against the raw rows. In a copy of the fixture, swap the group labels or change one denominator. The export should stop. Open the saved SVG and check that all labels fit.

## Design references

[JLSteenwyk/iris](https://github.com/JLSteenwyk/iris/tree/b06c611ad311ceb875e5253aeb75fe9481b49d3b)

[Workflow instructions](SKILL.md)
