# Workflow cookbook

Each example pairs a request with a way to judge the answer. Replace the sample material with your own notes or files.

## Planning and design

> Plan a barcode scanner for a food diary. What should happen if the product is unknown, the record is incomplete or the request times out?

Look for three distinct outcomes. The [barcode walkthrough](../examples/barcode-scanner/walkthrough.md) shows what a reviewer should be able to check for each one.

## Software development

> Trace how the settings loader handles an explicit zero and a missing value. Explain the smallest fix, then wait before editing.

A useful answer identifies the condition that conflates the two cases. [Follow the example](../examples/zero-default/walkthrough.md).

## Testing and review

> Review the diff against the issue and draft a pull request description. Explain how to reproduce the original problem and list the checks that ran. Leave the branch untouched.

Compare the draft with the diff and the recorded results. The [Git recipes](git-recipes.md) cover other review and publication requests.

## Research and analysis

> Compare the evaluation methods in these two papers. Show where the datasets, metrics or assumptions make a direct comparison unreliable.

Look for a source location for each claim and a clear distinction between reported results and interpretation. See the [research guide](../plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/README.md).

## Learning and coursework

> Review my second exercise against the attached rubric. Identify any prohibited functions, then explain the first discrepancy without solving the rest.

The review should stay within the requested exercise and connect each finding to a specific rule. For video material, [work through the silent clip](youtube-learning.md#a-four-second-demo) and identify the change using timestamps.

## Writing and sharing

> Turn these project notes into an email asking my supervisor for feedback and a LinkedIn post about one design decision. Leave both as drafts.

The email should make the request easy to answer. The post should explain the trade-off in terms a reader outside the project can follow. Try the [two tone surveys](tone-setup.md) or a [sample email brief](../examples/professor-email/brief.md).
