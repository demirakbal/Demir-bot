# Changelog

## 2.0.1 · 29 December 2026

- Fixed a routing error that treated “report” as “repo” when a request also mentioned a skill. Added checks for both terms.
- Updated package checks to tolerate empty folders left by migrated skills while flagging stale files.
- Added a [catalogue](docs/skills.md) with one example for each specialist and instructions for previewing a route.

## 2.0.0 · Development history

- Added seven workflows with local examples for retrieval evaluation, visual debugging, demonstration requirements, repository guides, scientific figures, project walkthroughs and interactive lessons.
- Added an optional [local launcher](docs/skills.md#preview-a-choice), citation and blind review tools, adaptive study sessions, chart checks, draft skill generation and optional PDF and video exports.
- Consolidated five entry points into the coordinator, assignment planner and personal writing. See the [replacement names](docs/update-and-recovery.md#update-older-shortcuts).
- Updated trigger descriptions, checks, test packets and both manifests. The package now exposes 30 skills.
- Recorded [20 design references](docs/credits.md) and preserved existing upstream notices.

Versions refer to the public Codex plugin manifests. The [roadmap](docs/roadmap.md) covers upcoming work.

## 0.1.5 · 28 December 2026

- Added [Haskell and functional programming](plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md) for type errors, evaluation traces and exercises with constraints. The plugin now includes one coordinator and 27 specialists.
- Updated the skill inventory and review cases for Haskell and project requirements discovery.

## 0.1.4 · 28 December 2026

- Added a white outline to the robot so the plugin logo and composer icon stay visible on dark backgrounds.

## 0.1.3 · 28 December 2026

- Added direct frame inspection guidance for uploaded clips and an optional [Gemini client for public YouTube segments](docs/youtube-learning.md). The client previews each request offline by default.
- Verified the timing of a silent settings change in a [four-second sample](examples/visual-check.mp4). Added seven [offline Gemini client checks](examples/test_gemini_video.py).

## Examples and guides · 28 December 2026

- Added separate email and LinkedIn tone surveys, a guide to visual learning and a [public roadmap](docs/roadmap.md).
- Added a standalone [Buffer publishing example](docs/buffer.md) with an interactive approval step and seven offline tests. The example runs separately from the plugin.

## 0.1.2 · 28 December 2026

- Added the original robot artwork as the plugin logo and composer icon in both manifests.
- Published an optional [animated companion](README.md#install-the-optional-pet) with nine animation states and sixteen gaze directions.
- Added regular and isolated installation instructions, a barcode scanner example and a guide to optional integrations.
- Verified that a clean local installation contained all 224 files, including the artwork.

[View the source snapshot](https://github.com/demirakbal/Demir-bot/tree/8c7a54316c6b0c621289ec85f4d1835640f85941) · [Installation results](docs/installation.md#installation-results)

## 0.1.1 · October 2026

- Added Project Requirements Discovery, bringing the plugin to one coordinator and 26 specialists. The skill turns interviews into requirements and acceptance criteria.
- Expanded guidance for engineering, research, coursework and writing. Added four optional project profiles for Codex.
- Added local tools for comparing installations, summarising available skills, recording file fingerprints and tracking notification attempts.
- Documented how to review a proposed preference change, approve a revision and restore an earlier version.
- Added local checks, worked examples and contributor guides.

[View the October source](https://github.com/demirakbal/Demir-bot/tree/dad08c41a9ca41ac429d126fa980aa2b3d58fd1c) · [Earlier development notes](https://github.com/demirakbal/Demir-bot/blob/dad08c41a9ca41ac429d126fa980aa2b3d58fd1c/CHANGELOG.md)
