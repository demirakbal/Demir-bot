---
name: interactive-learning
description: "Turn supplied course or book material into interactive lessons, exercises, flashcards or oral practice. Exclude single factual questions."
---

# Interactive Learning and Course Generation

Use approved material with stable source IDs. Decide the learning goal and pace. Use chapter and page references or timestamps. Keep copyrighted material private, paraphrase briefly and avoid reconstructing a book. A study request grants no indexing, posting or account access.

1. Map prerequisites to concepts and source locations. For each short lesson teach one idea, provide a worked example and a related exercise with a graduated hint. Cite each taught fact and answer. Flag missing sources instead of guessing.
2. Ask one question and wait. For oral practice ask for reasoning first. Assess against stated criteria, correct the first misconception, and ask a transfer question. Reveal answers after an attempt or when asked. Adapt the next item to the answer.
3. Offer flashcards and a final mixed revision quiz. Revisit errors later. Keep progress in conversation unless the user opts in to saving. For a local lesson use [study.py](tools/study.py) with [sample cards](examples/cards.json). It stores only course fingerprint, position and misses when given a progress path. Explain how to resume and reset.

Use the [local chapter converter](tools/course.py) for approved Markdown. Offer adaptive retries or oral self-assessment in the study tool. Save progress only on request. See the [local example](#local-example).

**Example.** After a learner confuses precision with recall, ask them to identify which items form the denominator. Cite the supplied definitions and use fresh counts in the follow-up. If the source is missing, pause that card.

## Local example

Study a short lesson, ask for hints and revisit missed questions.

### Can I recall the difference between precision and recall?

> Quiz me from the supplied lesson one question at a time. Cite the section when you reveal the answer. Keep progress in this session.

### Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/study.py examples/cards.json
```

Read the [lesson](examples/lesson.md) first. Answer aloud and press Enter to reveal the answer, h for a hint or q to pause. Six relevant hits out of ten retrieved give 60% precision. Six out of twelve relevant items give 50% recall.

### Using your own material

The default session saves nothing. For optional progress add --progress with a new private file path outside the repository. Reuse that path to resume. Add --reset to clear the matching record. This local practice tool uses prepared cards and self-assessment. It does not upload a book or grade speech.

### Build a lesson from a chapter

~~~sh
out=$(mktemp -d)
python3 -B tools/course.py examples/chapter.md "$out/course"
python3 -B tools/study.py "$out/course/cards.json" --adaptive --oral
~~~

Use the [sample chapter](examples/chapter.md) as a template. Give each concept a unique level-two heading. Add a page number only when the source provides it. A `Requires:` line may list earlier headings. Mark worked examples with `Example:`.

Read `map.md` and `lessons.md`, then try `revision.md` before checking its cited answers. The converter extracts source text, so keep private courses local. Check the excerpts and fill-in questions before studying. Adaptive practice revisits a missed card after up to two others. Oral practice asks you to assess your claim, evidence and limitation.

### Choose this workflow

Use this when you have notes or a chapter and want to practise. For a recorded lesson, [identify the relevant moments first](../youtube-learning/SKILL.md) and keep their timestamps with the notes.

### Design references

[sebastianhaba/book-to-course-skill](https://github.com/sebastianhaba/book-to-course-skill/tree/f8a6946335aaca44ae55052ee04bacfad2442940)
