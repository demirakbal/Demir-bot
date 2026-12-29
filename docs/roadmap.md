# Demir Bot roadmap

The [public plugin](../plugins/demir-bot-pilot/) includes 30 skills. Development priorities focus on how reliably those skills work together across projects.

[Explore workflows and update old shortcuts](workflows.md) · [See the design credits](credits.md)

## Available today

| Area | What you can explore |
| --- | --- |
| Skill selection | [Preview an example for each specialist](skills.md) with the local launcher. |
| Software engineering | [Trace a feature](../README.md#example-workflow--adding-a-barcode-scanner) from requirements to a testable design. |
| Research and coursework | Compare papers, plan assignments and [study a video](youtube-learning.md) using timestamps and visual evidence. |
| Personal writing | [Calibrate email and LinkedIn separately](tone-setup.md) using sample drafts. |
| Publishing | [Run a standalone Python example](buffer.md) with local approval, SQLite and a Buffer GraphQL client. |
| Installation | [Install locally](installation.md), compare the source and installed files, or [add the animated pet](../README.md#install-the-optional-pet). |

## Next priorities

1. **Skill selection.** Expand the [29-request check](how-it-works.md#verification) with paraphrases and requests that span several skills. Record unnecessary tool calls and missed constraints alongside successful outcomes.
2. **Visual learning.** Extend the [silent settings example](youtube-learning.md) to longer tutorials with multiple edits and diagrams. Compare the result against transcript-only notes.
3. **Installation and recovery.** Extend the upgrade and rollback checks to additional clients.
4. **Distribution.** Prepare a versioned plugin download with reproducible installation steps, source notices and a clear compatibility record.

## Longer-term questions

How much context should carry across unrelated projects? When does a specialist improve a result enough to justify an extra step? These questions guide future work on personalisation, retrieval and multi-step tasks.

[Changelog](../CHANGELOG.md) · [Compatibility](support-matrix.md) · [Detailed engineering plan from October 2026](roadmap/demir-bot-master-roadmap.md)

The detailed plan preserves earlier task IDs and decision history. Use the changelog and installation guide for current package information.
