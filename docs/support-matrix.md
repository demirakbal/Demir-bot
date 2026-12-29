# Compatibility and dependencies

This checkout contains `demir-bot-pilot` version **2.3.0**. It contains one coordinator, 29 specialists and the robot artwork.

| Feature | What you need | What is included |
| --- | --- | --- |
| [ChatGPT ZIP](installation.md#install-in-chatgpt) | ChatGPT on the web with plugin uploads enabled | 30 skills and the robot icon. Updates are manual. Local helpers need a compatible environment. |
| Local plugin | Codex with local marketplace support | [Two manifests, skills and artwork](../plugins/demir-bot-pilot). The [setup guide](installation.md) creates a local marketplace. |
| [Routing preview](skills.md#preview-a-choice) | Python 3.11+ | Local matching for 29 specialists and the coordinator. Sending a request also requires Codex CLI and access to a model. |
| [Offline workflows](../examples/README.md) | Python 3.11+ and Git for repository inspection | Sample data, local scoring, citation review, charts and study materials. |
| [Demo exports](../plugins/demir-bot-pilot/skills/project-demonstrations/SKILL.md#export-the-walkthrough) | ReportLab for PDF. Pillow, FFmpeg with libx264 and a supported font for MP4. | Optional exports of the synthetic retrieval example. |
| Project roles | A host with project profile support | Four [role definitions](../.codex/agents) in the repository. They are separate from the installed plugin. |
| [Shared memory](../plugins/demir-bot-pilot/skills/demir-bot/references/shared-memory.md) | Python 3.11+ on macOS or Linux for the helper. Library writes require a client with versioned file access. | Optional personal and project notes. Each installer selects their own storage. |
| [Learning from feedback](../plugins/demir-bot-pilot/skills/demir-bot/references/learning-proposals.md#conversation-mode) | Opt in for the current conversation. Optional local queue on macOS or Linux with Python 3.11+. | Review a proposed preference, revise it and approve or reject it. |
| [Maintenance](../plugins/demir-bot-pilot/skills/demir-bot/references/capability-maintenance.md#local-monitor) | Python 3.11+ on macOS or Linux, a private state directory and selected local inputs. | Local change alerts, optional macOS banners and a LaunchAgent export. Scheduling is opt-in. |
| [Personal setup](installation.md#personalise-demir-bot) | Chat or an offline helper with Python 3.11+ on macOS or Linux | Six optional topics. Resume from approved answers in a local profile. |
| Personal writing | A sample or an accessible private profile | [Email and LinkedIn surveys](tone-setup.md). Your answers stay outside the package. |
| Research and video | Supplied material or a supported provider | [Visual walkthrough](youtube-learning.md) with direct frame inspection where supported. Optional Gemini client requires Python 3.11+ and a key for live use. Coverage depends on source access. |
| Connected tools | Separate connections for GitHub, Firecrawl, Figma and other providers | [Routing guidance](../plugins/demir-bot-pilot/skills/demir-bot/references/plugin-routes.md). Each service controls its own permissions and costs. |
| Installation and local diagnostics | Python 3 for the optional helpers | [Source comparison, dashboard and file fingerprints](../plugins/demir-bot-pilot/skills/demir-bot/tools). |
| Offline package checks | A separate Python environment | [Declared dependencies and instructions](../tests/README.md). |
| Buffer example | Python 3.11+ with SQLite. Live actions require a Buffer account. | [Standalone client](buffer.md) with mocked tests. |
| Animated pet | A client supporting local Codex v2 pets | [Separate ZIP and instructions](../README.md#install-the-optional-pet). |

## Tested configuration

See [installation results](installation.md#installation-results) for the tested CLI, offline checks and limits.

Plugin discovery, icon placement and external tools can vary by client. Local installation does not synchronise it.

## Optional infrastructure

RTK and QMD are external utilities. Neither is required to use the core skills. A project that uses SwiftUI, machine learning or a third-party API needs its own build environment, data and accounts. See the [dependency inventory](../RESOURCES.md) for the distinction between bundled files and optional tools.
