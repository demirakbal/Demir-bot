# AI and RAG evaluation

Separate a missing page, a low rank and an unsupported answer.

## Why did search miss the right slide?

> The right page exists but ranks third. We only read the first two. Where did the pipeline fail?

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/score.py examples/cases.json
```

The first query finds the expected page at rank two. The second misses at k=2. The third correctly abstains. One of the two answerable queries succeeds, giving a 50% hit rate. The label for answer support comes from a reviewer.

## Using your own material

Copy the fixture outside the repository. Move p3 into the first two results for B and update the retriever version. Pass the original and modified JSON files to the scorer in that order. Compare retrieval and answer quality separately. The scorer cannot decide whether a claim is true.

## Choose this workflow

Use this when a search misses an expected source or an answer contradicts a retrieved page. To show someone else how the scorer works, use the [project demonstration](../project-demonstrations/README.md).

Use `$demir-bot-pilot:ai-rag-evaluation` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).

## Design references

[w93139/rag-eval-workflow](https://github.com/w93139/rag-eval-workflow/tree/3c003258658d4721430c29e3e0638c9f3c1260ec) · [avito-tech/component-eval-kit](https://github.com/avito-tech/component-eval-kit/tree/a6d598298eb8b15ef9cc4c10e1424dfb6c464c4e)

[Workflow instructions](SKILL.md)
