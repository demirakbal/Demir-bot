# Get the source and try Demir Bot

The [Demir Bot repository](https://github.com/demirakbal/Demir-bot) is public. You can inspect the code on GitHub or clone it locally.

```sh
git clone https://github.com/demirakbal/Demir-bot.git
cd Demir-bot
```

The public plugin lives in [plugins/demir-bot-pilot](../plugins/demir-bot-pilot/). Version 2.0.1 includes the robot icon, 30 instruction skills, supporting references and optional Python tools. The repository also contains documentation, examples and four optional project profiles. Personal profiles and credentials stay outside the package.

## Choose a starting point

- **Preview selection offline.** The [launcher example](skills.md#preview-a-choice) shows the prompt and chosen skill before any model call.
- **Explore the architecture.** Read the [coordinator](../plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) and follow a request through the [routing table](../plugins/demir-bot-pilot/skills/demir-bot/references/routes.md).
- **Try the plugin.** Follow the [local installation guide](installation.md). A clone gives you the files. Codex needs a marketplace entry to discover and install the plugin.
- **Check compatibility.** Review the [support matrix](support-matrix.md) for client and optional provider requirements.

- **Add the optional pet.** Follow the [pet instructions](../README.md#install-the-optional-pet) to install the animated companion independently of the plugin.

## First request

After installation, start a new Codex session with the plugin enabled. Paste this self-contained example.

> Use Demir Bot to review this feature request. A student can import a course timetable twice without creating duplicate events. Identify two edge cases and write one acceptance criterion for each. Do not edit files or run tests.

Look for a distinction between an unchanged event and a rescheduled event. A useful answer should explain how to recognise the same event across imports and flag missing information about identifiers. This is an example of expected behaviour. See the [installation results](installation.md#verify-the-installation) for what has been tested.

The public repository is a development snapshot. A separate reviewed release package is pending. See [licensing](licensing.md) for reuse terms and [source credits](../RESOURCES.md) for upstream material.
