# Demir Bot

A modular Codex plugin for software engineering, research, coursework and writing. It brings project rules and personal preferences into each task, from reviewing code to explaining the results.

[Website](https://demir-bot-fieldnotes.demirakbal.chatgpt.site) · [Browse the 27 skills](plugins/demir-bot-pilot/skills/) · [Try it locally](docs/installation.md) · [Roadmap](docs/roadmap/demir-bot-master-roadmap.md)

## Why I built it

I kept repeating the same instructions when switching between university assignments and personal software projects. A course might restrict which functions I could use. A team project might require a specific coding style. I wanted Codex to carry those constraints through planning, implementation and review without having to restate them at every step.

## How it works

The [coordinator](plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) selects from **26 specialist skills** based on the request. Each skill provides instructions and supporting references. Codex supplies the model and tools. The [routing table](plugins/demir-bot-pilot/skills/demir-bot/references/routes.md) shows which skills apply to common tasks.

Project instructions stay in the repository. Personal preferences can live in a [separate local profile](plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md). External services require their own connections and permissions.

## Example workflow — adding a barcode scanner

Try this request in a SwiftUI nutrition app project.

> Use Demir Bot to plan a barcode scanner for logging food. Users should be able to add an unknown product manually and correct incomplete results. Write acceptance criteria before changing any code.

The first decision is what counts as an unknown product. A successful lookup with no match and a failed network request can both leave the screen empty. They need different actions.

### Sample acceptance criteria

| Scenario | Expected behaviour |
| --- | --- |
| The barcode has no match | Offer manual entry with the scanned barcode already filled in. |
| The product has a name but no nutrition data | Keep the name and barcode, and let the user fill in the missing values. |
| The lookup times out | Offer a retry without requiring another scan. Avoid marking the product as unknown. |

### How the skills work together

[Requirements discovery](plugins/demir-bot-pilot/skills/project-requirements-discovery/SKILL.md) surfaces edge cases like the timeout. [Requirements and traceability](plugins/demir-bot-pilot/skills/requirements-and-traceability/SKILL.md) turns each decision into a checkable outcome. If you request implementation, the [SwiftUI skill](plugins/demir-bot-pilot/skills/swiftui-performance-and-concurrency/SKILL.md) guides how the app handles camera state and asynchronous lookups. For a test review, the [QA skill](plugins/demir-bot-pilot/skills/qa-and-test-evidence/SKILL.md) maps the results back to the same criteria.

## Skills and integrations

A single project can involve research, code and communication. For example, after shipping a feature, you can ask Demir Bot to use the merged pull request to draft a technical LinkedIn post and a shorter email for your team. Both drafts draw on the same changes, but each uses its own tone and level of detail.

| Workflow | Example request |
| --- | --- |
| [LinkedIn](plugins/demir-bot-pilot/skills/demir-linkedin/SKILL.md) and [email tone](plugins/demir-bot-pilot/skills/email-tone/SKILL.md) | “Explain the engineering trade-off in my [LinkedIn style](plugins/demir-bot-pilot/skills/linkedin-tone/SKILL.md). Keep the team email focused on what changed and what needs review.” |
| [YouTube learning](plugins/demir-bot-pilot/skills/youtube-learning/SKILL.md) | “Find where the tutorial handles failed requests. Use timestamps and any visible code to explain how the approach would apply to my app.” |
| Firecrawl and [research](plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/SKILL.md) | “Compare two barcode APIs using their documentation. Cite the rate limits and explain how each handles missing products.” |
| GitHub and Superpowers | “Trace this regression to a recent change, work through the likely causes and propose a test that would catch it.” |
| Figma and [accessibility review](plugins/demir-bot-pilot/skills/frontend-quality-and-accessibility/SKILL.md) | “Compare the implementation with the design and check whether someone can complete the form using only a keyboard.” |

Demir Bot selects from [tools available in the current session](plugins/demir-bot-pilot/skills/demir-bot/references/plugin-routes.md). External tools such as Firecrawl, GitHub, Superpowers and Figma are optional and installed separately.

### LinkedIn publishing through Buffer

I built a separate Python command-line tool for my local setup that uses Buffer’s GraphQL API to queue, schedule or publish text posts on LinkedIn. A SQLite queue ties approval to the exact draft and delivery settings. Editing the draft invalidates its approval. If the API response is lost, the tool holds the job for manual review instead of retrying automatically, reducing the risk of duplicate posts.

The public plugin includes the [drafting and approval workflow](plugins/demir-bot-pilot/skills/demir-linkedin/references/actions.md). The publisher and account credentials stay outside this repository.

## Get started

The [development source](docs/download-and-first-use.md) is public. The plugin is in pilot testing. The [installation guide](docs/installation.md) includes a temporary local marketplace setup. A packaged release is pending.

- [Example requests](docs/cookbook.md) and [everyday usage](docs/usage.md)
- [Architecture](docs/how-it-works.md) and [optional Codex profiles](plugins/demir-bot-pilot/skills/demir-bot/references/agent-profiles.md)
- [Troubleshooting](docs/troubleshooting.md) and [updates and recovery](docs/update-and-recovery.md)
- [Contributing](CONTRIBUTING.md), [security](SECURITY.md), [source credits](RESOURCES.md) and [licensing](docs/licensing.md)

Created by Demir Akbalıkcı, Computing Science student at the University of Groningen.
