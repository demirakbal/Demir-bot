# Workflow cookbook

Try each request as written, then compare the answer with the example below it.

## Planning and design

> A food diary looks up a scanned barcode. The service can return a product without nutrition data, confirm there’s no match or time out. What should the app show in each case?

Preserve the product name when nutrition data is missing. Offer manual entry after a confirmed miss. If the lookup times out, let the user retry with the same barcode. [See the acceptance criteria](../examples/barcode-scanner/walkthrough.md).

## Software development

> My settings screen uses `return amount or fallback`. I set the number of recent items to 0 and it jumped back to 10. Only `None` means missing. Why did this happen?

Python treats zero as false, so `or` picks the fallback. An explicit `None` check preserves zero. [Compare the two versions](../examples/zero-default/walkthrough.md).

## Testing and review

> A search assistant receives the first two results. The correct page ranks second for question A and third for B. The source has no answer for C. What’s the hit rate at two results? Explain which questions count.

One of the two answerable questions is a hit, giving **50%**. Score C separately because there is no correct page to retrieve. [Run the offline demo](workflows.md#reproduce-the-retrieval-example).

## Research and analysis

> One study reports 90 correct predictions out of 100. Another reports 850 out of 1,000 on a different dataset. Which model should I choose for my app?

The first study reports 90% accuracy and the second 85%. The datasets differ, so the five-point gap alone cannot settle the choice. Compare both models on the same examples from the app and check which mistakes matter most. [Explore the research workflow](../plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/README.md).

## Learning and coursework

> My Haskell exercise bans indexing with `!!`. I wrote `second xs = xs !! 1`. Point out the violation and give me one hint without solving it.

The expression `xs !! 1` uses the forbidden operator. Which list pattern would let you skip the first element and name the next one? [Explore Haskell guidance](../plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md).

## Writing and sharing

> My search demo passes two results to an assistant. The right page ranked second for one question and third for another. The source couldn’t answer a third question. Draft an email to Professor Ellis about my attached report. Ask whether Section 2 explains why only the two answerable questions count towards the hit rate. Close with “Kind regards,” and put “Demir Akbalikci” on the next line. Then draft a LinkedIn post about the page that ranked third.

The [email](../examples/professor-email/representative-output.md) asks the professor to review one passage. The [LinkedIn post](../examples/professor-email/linkedin.md) gives developers a debugging tip. [See the full brief](../examples/professor-email/brief.md).
