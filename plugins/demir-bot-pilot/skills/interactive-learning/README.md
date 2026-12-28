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

## Design references

[sebastianhaba/book-to-course-skill](https://github.com/sebastianhaba/book-to-course-skill/tree/f8a6946335aaca44ae55052ee04bacfad2442940)

[Workflow instructions](SKILL.md)
