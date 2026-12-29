# Interactive learning

Study a short lesson, ask for hints and revisit missed questions.

## Can I recall the difference between precision and recall?

> Quiz me from the supplied lesson one question at a time. Cite the section when you reveal the answer. Keep progress in this session.

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/study.py examples/cards.json
```

Read the [lesson](examples/lesson.md) first. Answer aloud and press Enter to reveal the answer, h for a hint or q to pause. Six relevant hits out of ten retrieved give 60% precision. Six out of twelve relevant items give 50% recall.

## Using your own material

The default session saves nothing. For optional progress add --progress with a new private file path outside the repository. Reuse that path to resume. Add --reset to clear the matching record. This local practice tool uses prepared cards and self-assessment. It does not upload a book or grade speech.

## Build a lesson from a chapter

~~~sh
out=$(mktemp -d)
python3 -B tools/course.py examples/chapter.md "$out/course"
python3 -B tools/study.py "$out/course/cards.json" --adaptive --oral
~~~

Use the [sample chapter](examples/chapter.md) as a template. Give each concept a unique level-two heading. Add a page number only when the source provides it. A `Requires:` line may list earlier headings. Mark worked examples with `Example:`.

Read `map.md` and `lessons.md`, then try `revision.md` before checking its cited answers. The converter extracts source text, so keep private courses local. Check the excerpts and fill-in questions before studying. Adaptive practice revisits a missed card after up to two others. Oral practice asks you to assess your claim, evidence and limitation.

## Choose this workflow

Use this when you have notes or a chapter and want to practise. For a recorded lesson, [identify the relevant moments first](../youtube-learning/SKILL.md) and keep their timestamps with the notes.

Use `$demir-bot-pilot:interactive-learning` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).

## Design references

[sebastianhaba/book-to-course-skill](https://github.com/sebastianhaba/book-to-course-skill/tree/f8a6946335aaca44ae55052ee04bacfad2442940)

[Workflow instructions](SKILL.md)
