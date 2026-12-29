# Contributing to Demir Bot

Start with the [catalogue](docs/skills.md). Prefer a change to an existing skill when the user’s goal and the required tools are the same.

## Where changes belong

- Put the selection description and main procedure in the skill’s `SKILL.md`. Use `references/` for specialist material that can be read separately. Keep attribution and licence files with the relevant skill.
- Keep installed tools and their inputs inside [the plugin](plugins/demir-bot-pilot/). Put standalone demonstrations in [examples](examples/README.md) and checks in [tests](tests/README.md).
- For a new skill, update the [inventory](tests/inventory.json), the [catalogue](docs/skills.md), routing and both manifests together. Keep existing shortcuts working when consolidating skills.

## Pull requests

Explain the problem and show one request that demonstrates the change. List the checks you ran, the result and any compatibility impact. Exclude private profiles, credentials, course materials and real messages. Use [private reporting](SECURITY.md) for security issues and follow the [code of conduct](CODE_OF_CONDUCT.md).

## Versioning

Use a patch for compatible fixes or packaging changes, a minor version for new compatible capabilities and a major version for breaking changes. Before publishing, check the exact files, installation steps, rollback path and [upstream notices](RESOURCES.md#licensing). Record user-visible changes in the [changelog](CHANGELOG.md).
