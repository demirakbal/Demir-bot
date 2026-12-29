# Changelog

## 2.3.0 · 29 December 2026

- Added [optional setup](docs/installation.md#personalise-demir-bot) with six topics, separate writing styles and an offline questionnaire that can resume from approved answers.

## 2.2.0 · 29 December 2026

- [Local maintenance](plugins/demir-bot-pilot/skills/demir-bot/references/capability-maintenance.md#local-monitor) checks selected installations, local files and dated evidence. It keeps a private inbox and can export a macOS schedule.

- [Learning from feedback](plugins/demir-bot-pilot/skills/demir-bot/references/learning-proposals.md#conversation-mode) can suggest a preference during an opted-in conversation. Each change needs approval. An optional local helper supports review, revision, rejection and undo.

## 2.1.0 · 29 December 2026

- Added optional [shared memory](plugins/demir-bot-pilot/skills/demir-bot/references/shared-memory.md) for approved notes in a private Library or local folder. The coordinator handles recall, changes and removal across the same 30 skills.

## 2.0.2 · 29 December 2026

- Each specialist now keeps its instructions and local examples together. The installation path, 30 skill names and five older shortcuts remain unchanged.
- Moved offline checks and response reviews to [tests](tests/README.md). Use the runner’s `--manual` option to assemble the 16 manual cases from current sources.
- Consolidated [setup](docs/installation.md), [updates](docs/update-and-recovery.md) and [runnable examples](examples/README.md).

## 2.0.1 · 29 December 2026

Fixed a launcher error that confused “report” with “repo”. Package checks now accept empty directories left by retired skills and still flag stale files.

## 2.0.0 · 29 December 2026

Added retrieval evaluation, visual debugging, requirements from recordings, repository guides, scientific figures, project demonstrations and interactive learning. Added the optional [local launcher](docs/skills.md#preview-a-choice) and consolidated five [older shortcuts](docs/update-and-recovery.md#update-older-shortcuts).

## 0.1 · 2026

Introduced the coordinator, specialist workflows, Haskell support, visual YouTube learning, personal writing preferences and the optional companion.

[Earlier version notes](https://github.com/demirakbal/Demir-bot/blob/96d14a29dddad6e34b929f7ce4470a3e742f5b69/CHANGELOG.md) · [Commit history](https://github.com/demirakbal/Demir-bot/commits/main/)
