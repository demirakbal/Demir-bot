# Demir Bot

A Codex plugin that helps turn a project brief into requirements, implementation tasks and a review of the finished work.

[Website](https://demir-bot-fieldnotes.demirakbal.chatgpt.site) · [Browse the 27 skills](plugins/demir-bot-pilot/skills/) · [Try it locally](docs/installation.md) · [Roadmap](docs/roadmap/demir-bot-master-roadmap.md)

## Why I built it

I kept repeating the same instructions when switching between university assignments and personal software projects. A course might restrict which functions I could use. A team project might require a specific coding style. I wanted Codex to carry those constraints through planning, implementation and review without having to restate them at every step.

## How it works

The public plugin contains **one coordinator and 26 specialist skills**. Each skill is a set of instructions with supporting references. Codex supplies the model and tools.

For example, consider a request to add a barcode scanner to a nutrition app.

| Step | What the workflow does |
| --- | --- |
| [Discover requirements](plugins/demir-bot-pilot/skills/project-requirements-discovery/SKILL.md) | Ask what happens when the barcode is unknown or the product data is incomplete. |
| [Define acceptance criteria](plugins/demir-bot-pilot/skills/requirements-and-traceability/SKILL.md) | If the user chooses manual entry, specify which scanned values the form should preserve. |
| [Plan the iOS implementation](plugins/demir-bot-pilot/skills/swiftui-performance-and-concurrency/SKILL.md) | Identify where camera state, product lookup and editable fields belong. |
| [Verify on request](plugins/demir-bot-pilot/skills/qa-and-test-evidence/SKILL.md) | Check the unknown-product path and report which outcomes were actually observed. |

This example illustrates how the [coordinator](plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) selects relevant guidance. The [routing table](plugins/demir-bot-pilot/skills/demir-bot/references/routes.md) shows how other requests map to skills.

Project instructions stay in the repository. Personal preferences can live in a [separate local profile](plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md). External services require their own connections and permissions.

## Demo — catching an incomplete installation

Codex can report that a plugin is enabled even if a file later goes missing. The bundled [installation checker](plugins/demir-bot-pilot/skills/demir-bot/tools/installation_doctor.py) compares a selected installation with its source. Here is what happened during a local run on 28 December 2026.

| Step | Observed result |
| --- | --- |
| Install version 0.1.1 in a clean Codex home | Codex reported the plugin enabled. All 223 files matched. |
| Move one file out of a disposable copy | The checker reported only `skills/project-requirements-discovery/SKILL.md` as missing. |
| Restore the file and run the comparison again | The report matched the original byte for byte. |

[Reproduce the check and see the test results](docs/installation.md#verify-the-installation). The offline suite passed 80 of 82 checks. The two failures concern the expected skill list and the diagnostic for a circular file link. Automatic skill selection in a fresh model session remains unverified.

## Get started

The [development source](docs/download-and-first-use.md) is public. The plugin is in pilot testing. The [installation guide](docs/installation.md) includes a temporary local marketplace setup. A packaged release is pending.

- [Example requests](docs/cookbook.md) and [everyday usage](docs/usage.md)
- [Architecture](docs/how-it-works.md) and [optional Codex profiles](plugins/demir-bot-pilot/skills/demir-bot/references/agent-profiles.md)
- [Troubleshooting](docs/troubleshooting.md) and [updates and recovery](docs/update-and-recovery.md)
- [Contributing](CONTRIBUTING.md), [security](SECURITY.md), [source credits](RESOURCES.md) and [licensing](docs/licensing.md)

Created by Demir Akbalıkcı, Computing Science student at the University of Groningen.
