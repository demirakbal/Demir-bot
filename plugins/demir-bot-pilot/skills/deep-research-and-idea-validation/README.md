# Research with supplied records

Run these commands from this directory using Python 3.11 or later. Both samples are synthetic. Keep the output private.

## Follow citations in both directions

~~~sh
out=$(mktemp -d)
python3 -B tools/research.py collect examples/papers.json "$out/library" --seed seed --depth 1
~~~

The [example records](examples/papers.json) yield a starting paper, one reference and a later paper. Inspect `reading-list.json` for duplicates and unavailable references. The search stays inside the supplied collection. Choose a depth from zero through five. Matching DOI entries take precedence over normalized titles. Resolve inconsistent records before export.

Check authors, year, title and source against the original before setting `verified` to true. Only complete records marked as verified enter `references.bib`. The tool cannot verify the publication for you.

## Compare one idea and four studies

~~~sh
out=$(mktemp -d)
python3 -B tools/research.py blind examples/ideas.json "$out/panel"
~~~

Replace the [sample summaries](examples/ideas.json) with comparable descriptions of the question, method, data and limitations. Remove identifying details by hand and check the shuffled text. Give reviewers only `review.json` and `scores-template.json`. Keep `private-key.json` separate until scoring ends.

Each reviewer keeps the same batch ID, supplies a distinct reviewer label, scores all four criteria from 1 to 5 and records evidence, a weakness and missing evidence for each entry. Save a separate JSON copy per reviewer.

~~~sh
python3 -B tools/research.py compare reviewer-a.json reviewer-b.json
~~~

Review the mean and spread for each criterion alongside the original comments. Investigate disagreements and reveal the mapping only after scoring. Similar scores alone cannot establish novelty.

## Choose this workflow

Use this to follow citations or compare an idea with related work. For a specific claim about a chart, check its underlying counts with [scientific visualization](../scientific-visualization/README.md).

Use `$demir-bot-pilot:deep-research-and-idea-validation` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).
