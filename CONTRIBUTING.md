# Contributing to Demir Bot

Start with a request the plugin should handle better. A good issue includes a short example, what you expected and what actually happened. Use invented data when the original request involves a private project.

## Decide where the change belongs

| Symptom | Start here |
| --- | --- |
| The wrong skill handles the task | [Coordinator routing](plugins/demir-bot-pilot/skills/demir-bot/references/routes.md) |
| The right skill misses a constraint | Its `SKILL.md` and the relevant reference in the [resource index](RESOURCES.md) |
| An installation differs from its source | [Installation guide](docs/installation.md) and [troubleshooting](docs/troubleshooting.md) |
| A workflow needs another tool | [Optional tool selection](plugins/demir-bot-pilot/skills/demir-bot/references/plugin-routes.md) |

## Prepare a change

1. Read [AGENTS.md](AGENTS.md) and work in the source checkout. Installed copies can be replaced during an update.
2. Keep the change focused. Extend an existing skill when the user’s goal is the same. For a new skill, describe when it should be selected and give a counterexample where another skill fits better.
3. Keep the two plugin manifests consistent. If the skill list changes, update the [inventory](plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/inventory.json), routing, examples and counts.
4. Preserve attribution and record upstream sources. See [licensing](docs/licensing.md) before including third-party material.
5. Review the diff for private files, credentials, personal writing samples and generated caches.

## Open a pull request

Explain the behaviour change with one before-and-after example. Include the environment and results for any checks you ran, and call out changes to setup or compatibility. The [check guide](plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md) covers the optional local suite. When working through Demir Bot, specify which checks you want it to run.

Use the [security reporting process](SECURITY.md) for sensitive issues and follow the [code of conduct](CODE_OF_CONDUCT.md).
