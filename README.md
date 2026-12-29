# <img src="plugins/demir-bot-pilot/demir-bot.png" alt="" width="56" height="56" align="center"> Demir Bot

Demir Bot is a Codex plugin with **one coordinator and 29 specialist skills**. Use it to turn a screen recording into a bug report, trace a missing answer through a search pipeline or build a quiz from your own notes.

**Version 2.0.1** · [Try the offline demo](docs/workflows.md#reproduce-the-retrieval-example) · [Preview automatic skill selection](docs/skills.md#preview-a-choice)

[Website](https://demir-bot-fieldnotes.demirakbal.chatgpt.site) · [Browse all 30 skills](docs/skills.md) · [Install the plugin](#get-started) · [Get the pet](#install-the-optional-pet) · [Roadmap](docs/roadmap.md)

## Why I built it

I kept repeating the same instructions when switching between university assignments and personal software projects. A course might restrict which functions I could use. A team project might require a specific coding style. I wanted Codex to carry those constraints through planning, implementation and review without having to restate them at every step.

## How it works

Ask the [coordinator](plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) to choose from **29 specialist skills** or [select one directly](docs/installation.md#choose-a-skill). Each skill provides instructions and supporting references. Codex supplies the model and tools. The [routing table](plugins/demir-bot-pilot/skills/demir-bot/references/routes.md) shows which skills apply to common tasks.

The optional [command-line launcher](plugins/demir-bot-pilot/skills/demir-bot/references/automatic-selection.md) selects a workflow from plain English and lets you preview the choice before sending it to Codex.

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

## Try a retrieval demo

A search assistant can miss an answer even when it has read the right document. In this [offline walkthrough](docs/workflows.md#reproduce-the-retrieval-example), the right page ranks third and the system only reads two pages. Run the Python scorer on three synthetic queries and open the interactive report. One of the two answerable queries succeeds. The third has no expected answer and is scored separately. You can also [export a one-page PDF or a 45-second silent replay](plugins/demir-bot-pilot/skills/project-demonstrations/README.md#export-the-walkthrough).

## Workflows to explore

| Try asking | Guide |
| --- | --- |
| Why did the search miss this slide? | [AI and RAG evaluation](plugins/demir-bot-pilot/skills/ai-rag-evaluation/README.md) |
| When did the pending save first appear as missing? | [Visual debugging](plugins/demir-bot-pilot/skills/visual-debugging/README.md) |
| Which steps in this recording are workarounds? | [Demonstration-based development](plugins/demir-bot-pilot/skills/demonstration-development/README.md) |
| Does this CLI actually support the flag in the tutorial? | [Repository to skill](plugins/demir-bot-pilot/skills/repository-to-skill/README.md) |
| Did the chart use the right denominators? | [Scientific visualization](plugins/demir-bot-pilot/skills/scientific-visualization/README.md) |
| Can a reviewer replay the result from a sample input? | [Project demonstrations](plugins/demir-bot-pilot/skills/project-demonstrations/README.md) |
| How does my idea compare with four anonymised studies? | [Research and citation tools](plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/README.md) |
| Quiz me from these pages and cite the answer. | [Interactive learning](plugins/demir-bot-pilot/skills/interactive-learning/README.md) |

[How the launcher was checked](docs/how-it-works.md#verification) · [Update older shortcuts](docs/workflows.md#update-older-shortcuts) · [Browse worked examples](examples/README.md)

## Skills and integrations

A single project can involve research, code and communication. For example, after shipping a feature, you can ask Demir Bot to use the merged pull request to draft a technical LinkedIn post and a shorter email for your team. Both drafts draw on the same changes, but each uses its own tone and level of detail.

| Workflow | Example request |
| --- | --- |
| [LinkedIn](plugins/demir-bot-pilot/skills/demir-linkedin/SKILL.md) and [email tone](plugins/demir-bot-pilot/skills/personal-writing/references/email/guide.md) | “Explain the engineering trade-off in my [LinkedIn style](plugins/demir-bot-pilot/skills/personal-writing/references/linkedin/guide.md). Keep the team email focused on what changed and what needs review.” |
| [Haskell](plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md) | “Find the first even number with `foldr`. Show why the function can stop at 4 in `[1, 4, 6]` without reading 6.” |
| [YouTube learning](plugins/demir-bot-pilot/skills/youtube-learning/SKILL.md) | “Find where the tutorial handles failed requests. Use timestamps and any visible code to explain how the approach would apply to my app.” |
| Firecrawl and [research](plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/SKILL.md) | “Compare two barcode APIs using their documentation. Cite the rate limits and explain how each handles missing products.” |
| GitHub and Superpowers | “Trace this regression to a recent change, work through the likely causes and propose a test that would catch it.” |
| Figma and [accessibility review](plugins/demir-bot-pilot/skills/frontend-quality-and-accessibility/SKILL.md) | “Compare the implementation with the design and check whether someone can complete the form using only a keyboard.” |

Demir Bot selects from [tools available in the current session](plugins/demir-bot-pilot/skills/demir-bot/references/plugin-routes.md). External tools such as Firecrawl, GitHub, Superpowers and Figma are optional and installed separately.

### Visual YouTube learning

A transcript can miss the most important step in a tutorial. Demir Bot can compare frames from an uploaded clip with the narration, follow a code edit or explain a diagram. An optional Gemini client handles selected intervals of public YouTube videos.

**Try it in four seconds.** Attach [this silent sample clip](examples/visual-check.mp4) on a host with video support and ask, “Which setting changed, when did it change and what confirmation appeared?”

In a direct frame review, one sample per second showed the retry delay dropping from 750 to 375 ms. A closer look caught “Updated 362” at 1.4 seconds. It disappeared just 0.4 seconds later.

[Visual walkthrough and Gemini setup](docs/youtube-learning.md) · [Python client](plugins/demir-bot-pilot/skills/youtube-learning/gemini_video.py) · [Offline checks](examples/test_gemini_video.py)

### Personalised writing

Use the [email and LinkedIn surveys](docs/tone-setup.md) to choose the audience, level of detail and voice for each channel. Compare two sample drafts, then save the preferences you approve separately for each channel in your private profile.

### LinkedIn integration

Demir Bot turns research and project updates into [LinkedIn drafts](plugins/demir-bot-pilot/skills/demir-linkedin/SKILL.md) in my writing style. My personal setup extends this workflow through a custom Python integration with Buffer’s GraphQL API, enabling approval-based publishing, scheduling and duplicate-post prevention using SQLite.

[Explore the portable Python client](examples/buffer_publisher.py) · [Set up Buffer or try it offline](docs/buffer.md) · [View the tests](examples/test_buffer_publisher.py)

## Get started

The public Codex plugin includes all 30 skills and the robot icon. The animated desktop pet is optional. You can install either one independently.

1. [Clone the repository](docs/download-and-first-use.md) and open its directory in a terminal.
2. Follow the [Codex CLI installation steps](docs/installation.md#install-in-your-regular-codex-environment) to register the local marketplace and install Demir Bot. For a temporary trial, use the [isolated setup](docs/installation.md#try-an-isolated-installation).
3. Start a new Codex session and try the barcode scanner request above. For a smaller example, try the [Haskell walkthrough](plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md#worked-example).

## Install the optional pet

<img src="demir-bot-preview.gif" alt="Demir Bot blinking in its animated pixel-art form" width="128">

[Download the Demir Bot pet (.zip)](https://github.com/demirakbal/Demir-bot/raw/refs/heads/main/demir-bot-pet.zip)

The companion has nine animation states and sixteen gaze directions. It uses the Codex v2 pet format.

1. Extract the ZIP. Keep `pet.json` and `spritesheet.webp` together inside the `demir-bot` folder.
2. Copy that folder into `~/.codex/pets/`, or the `pets` directory under your custom `CODEX_HOME`. On macOS, use **Go → Go to Folder** in Finder. Create the pets folder if needed.
3. Check that the manifest is at `~/.codex/pets/demir-bot/pet.json`. Restart Codex and select **demir-bot** in the pet picker on a client that supports local pets.

## Acknowledgements

Thanks to the maintainers and contributors of the [20 projects that informed these workflows](docs/credits.md). The credits link each idea to its source. [Bundled resources](RESOURCES.md) lists the files and retained upstream notices.

## Further reading

- [Example requests](docs/cookbook.md) and [everyday usage](docs/usage.md)
- [Architecture](docs/how-it-works.md) and [optional Codex profiles](plugins/demir-bot-pilot/skills/demir-bot/references/agent-profiles.md)
- [Troubleshooting](docs/troubleshooting.md) and [updates and recovery](docs/update-and-recovery.md)
- [Contributing](CONTRIBUTING.md), [security](SECURITY.md), [source credits](RESOURCES.md) and [licensing](docs/licensing.md)

Created by Demir Akbalıkcı, Computing Science student at the University of Groningen.
