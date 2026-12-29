# <img src="plugins/demir-bot-pilot/demir-bot.png" alt="" width="56" height="56" align="center"> Demir Bot

A plugin for ChatGPT and Codex that helps you plan, build and explain a project. Its [30 skills](docs/skills.md) include one coordinator and 29 specialists.

[Get started](#get-started) · [Setup guide](docs/installation.md) · [Skills](#skills) · [Try the offline demo](examples/README.md#reproduce-the-retrieval-example) · [Website](https://demir-bot-fieldnotes.demirakbal.chatgpt.site)

## Why I built it

I kept repeating the same instructions whenever I switched between university assignments and personal projects. One course might restrict which functions I could use. A team project might have its own coding conventions. I built Demir Bot to carry those decisions from the first planning conversation through code review.

## Get started

[![Install in ChatGPT](downloads/install-chatgpt.svg)](https://github.com/demirakbal/Demir-bot/raw/refs/heads/main/downloads/Demir-Bot-2.3.0.zip)

The button downloads [Demir Bot 2.3.0](docs/installation.md#install-in-chatgpt). Keep the ZIP intact. On ChatGPT web, choose **Plugins → Add ZIP file** and select the download. Availability depends on your account and workspace.

Using Codex? [Install locally](docs/installation.md#before-you-start) or [try it in a temporary environment](docs/installation.md#try-an-isolated-installation).

Open a new chat, select **Demir Bot** in Plugins and send this message.

> Set up Demir Bot.

Tell it what you use ChatGPT for. You might ask for a hint when you’re doing coursework and the smallest working fix when you’re coding at work.

[See how the replies differ](docs/installation.md#try-it-with-a-familiar-task). You can save the preferences you approve, use them just for this chat or skip setup and [try a task](docs/skills.md).

## Skills

Ask the [coordinator](plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) to choose a specialist or select one yourself. Each area below links to the relevant skills and example requests.

| Area | What you can do |
| --- | --- |
| [Planning and design](docs/skills.md#planning-and-design) | Turn an interview or a recording into requirements, acceptance criteria and design decisions. |
| [Software development](docs/skills.md#software-development) | Refactor code, review an interface or work through a SwiftUI, Haskell or machine learning problem. |
| [Testing and review](docs/skills.md#testing-and-review) | Reproduce a bug from video, diagnose a retrieval miss or check a deployment plan. |
| [Research and analysis](docs/skills.md#research-and-analysis) | Compare a thesis idea with published studies, audit a chart or scope a legal question. |
| [Learning and coursework](docs/skills.md#learning-and-coursework) | Study a YouTube tutorial frame by frame, practise with quizzes or check a submission against a rubric. |
| [Writing and sharing](docs/skills.md#writing-and-sharing) | Write documentation, turn a repository into a skill, prepare a project demo or draft an email or LinkedIn post. |

The optional [command-line launcher](docs/skills.md#preview-a-choice) previews which skill it would use for a plain-language request. In a regular chat, Codex controls automatic selection.

## Pick up where you left off

Ask Demir Bot to remember a project decision and recall it in a later session. [Shared memory](plugins/demir-bot-pilot/skills/demir-bot/references/shared-memory.md) is optional. Use your own private ChatGPT Library across supported clients or keep notes in a private local folder. Installing the plugin creates no notes and connects no accounts.

## Optional workflows

- **[Learn from feedback](plugins/demir-bot-pilot/skills/demir-bot/references/learning-proposals.md#conversation-mode).** Ask Demir Bot to notice repeated corrections during a conversation. Review the proposed preference before saving it.
- **[Monitor an installation](plugins/demir-bot-pilot/skills/demir-bot/references/capability-maintenance.md#local-monitor).** Compare the installed plugin with your checkout on a schedule you choose. Read a local alert when files differ or a check fails.

## Optional integrations

Demir Bot can use Firecrawl, GitHub, Figma and Superpowers when they’re available in your [Codex environment](docs/support-matrix.md). An optional [Gemini client](docs/youtube-learning.md) can analyse selected intervals of public YouTube videos.

For my own setup, I built a [Python client for Buffer’s GraphQL API](docs/buffer.md). It can schedule approved LinkedIn posts and uses SQLite to help prevent duplicate submissions. You can try it offline. The [tone surveys](docs/tone-setup.md) let you personalise email and LinkedIn drafts separately.

## Install the optional pet

<img src="demir-bot-preview.gif" alt="The animated Demir Bot companion" width="96" align="right">

[Download the pet ZIP](https://github.com/demirakbal/Demir-bot/raw/refs/heads/main/demir-bot-pet.zip) for Codex clients that support local v2 pets. The companion installs separately from the plugin.

<details>
<summary>Show pet installation steps</summary>

1. Extract the ZIP. Keep `pet.json` and `spritesheet.webp` together in the `demir-bot` folder.
2. Copy the folder into `~/.codex/pets/` or the `pets` directory under your custom `CODEX_HOME`. Create the directory if needed.
3. Check that the manifest is at `~/.codex/pets/demir-bot/pet.json`. Restart Codex and choose **demir-bot** in the pet picker.

The companion has nine animation states and sixteen gaze directions.

</details>

<br clear="right">

## Repository guide

| Directory | Contents |
| --- | --- |
| [Plugin](plugins/demir-bot-pilot) | The installable package, including [30 skills](docs/skills.md), artwork and local tools. |
| [Examples](examples/README.md) | Run the retrieval demo, inspect a four-second clip or try the Buffer client offline. |
| [Tests](tests/README.md) | Offline checks, test data and a separate runner for response reviews. |
| [Docs](docs) | [Installation and setup](docs/installation.md), [architecture](docs/how-it-works.md), [updates and troubleshooting](docs/update-and-recovery.md) and the [roadmap](docs/roadmap/demir-bot-master-roadmap.md). |

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [Credits](docs/credits.md) · [Licensing and notices](RESOURCES.md#licensing)

Created by Demir Akbalıkcı, Computing Science student at the University of Groningen.
