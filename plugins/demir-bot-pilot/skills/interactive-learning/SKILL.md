---
name: interactive-learning
description: "Turn supplied course or book material into interactive lessons, exercises, flashcards or oral practice. Exclude single factual questions."
---

# Interactive Learning and Course Generation

Use approved material with stable source IDs. Decide the learning goal and pace. Use chapter and page references or timestamps. Keep copyrighted material private, paraphrase briefly and avoid reconstructing a book. A study request grants no indexing, posting or account access.

1. Map prerequisites to concepts and source locations. For each short lesson teach one idea, provide a worked example and a related exercise with a graduated hint. Cite each taught fact and answer. Flag missing sources instead of guessing.
2. Ask one question and wait. For oral practice ask for reasoning first. Assess against stated criteria, correct the first misconception, and ask a transfer question. Reveal answers after an attempt or when asked. Adapt the next item to the answer.
3. Offer flashcards and a final mixed revision quiz. Revisit errors later. Keep progress in conversation unless the user opts in to saving. For a local lesson use [study.py](tools/study.py) with [sample cards](examples/cards.json). It stores only course fingerprint, position and misses when given a progress path. Explain how to resume and reset.

Use the [local chapter converter](tools/course.py) for approved Markdown. Offer adaptive retries or oral self-assessment in the study tool. Save progress only on request. See the [local example](README.md).

**Example.** After a learner confuses precision with recall, ask them to identify which items form the denominator. Cite the supplied definitions and use fresh counts in the follow-up. If the source is missing, pause that card.
