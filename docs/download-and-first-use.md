# Get the source and try Demir Bot

The [Demir Bot repository](https://github.com/demirakbal/Demir-bot) is public. You can inspect the code on GitHub or clone it locally.

```sh
git clone https://github.com/demirakbal/Demir-bot.git
cd Demir-bot
```

The public plugin lives in [plugins/demir-bot-pilot](../plugins/demir-bot-pilot/). Version 2.0.1 includes the robot icon, 30 instruction skills, supporting references and optional Python tools. The repository also contains documentation, examples and four optional project profiles. Personal profiles and credentials stay outside the package.

## Choose a starting point

| Goal | Next step |
| --- | --- |
| See how the plugin works | [Trace a request](how-it-works.md) from the coordinator to a specialist. |
| Try a request offline | [Preview skill selection](skills.md#preview-a-choice) with Python 3.11 or later. |
| Use Demir Bot in Codex | [Install locally](installation.md) or [try a temporary setup](installation.md#try-an-isolated-installation). |
| Connect an external tool | Check the [compatibility guide](support-matrix.md) for access and dependencies. |
| Install the companion | Follow the [pet instructions](../README.md#install-the-optional-pet). |

## First request

After installation, start a new Codex session with the plugin enabled. Paste this self-contained example.

> Use Demir Bot to review this feature request. A student can import a course timetable twice without creating duplicate events. Identify two edge cases and write one acceptance criterion for each. Do not edit files or run tests.

Look for a distinction between an unchanged event and a rescheduled event. A useful answer should explain how to recognise the same event across imports and flag missing information about identifiers. This is an example of expected behaviour. See the [installation results](installation.md#verify-the-installation) for what has been tested.

The public repository is a development snapshot. A separate reviewed release package is pending. See [licensing](licensing.md) for reuse terms and [source credits](../RESOURCES.md) for upstream material.
