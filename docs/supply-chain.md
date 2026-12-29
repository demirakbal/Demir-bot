# Source and dependency inventory

The public plugin uses the files under [plugins/demir-bot-pilot](../plugins/demir-bot-pilot/). The repository also contains optional examples, project profiles and artwork.

| Component | Source | Requirements |
| --- | --- | --- |
| 30 instruction skills | [Skills](../plugins/demir-bot-pilot/skills/) | A compatible Codex host. References and skill metadata are included. |
| Plugin identity and artwork | [Portable manifest](../plugins/demir-bot-pilot/plugin.json) and [Codex manifest](../plugins/demir-bot-pilot/.codex-plugin/plugin.json) | Public version 2.0.1. Both manifests use the same local robot PNG. |
| Launcher and demonstrations | [Selection preview](skills.md#preview-a-choice) and [demo generator](../plugins/demir-bot-pilot/skills/project-demonstrations/README.md) | Python 3.11+. See [optional media dependencies](support-matrix.md) for PDF and video. Sending a prompt requires Codex CLI. |
| Local diagnostics | [Python helpers](../plugins/demir-bot-pilot/skills/demir-bot/tools/) | Python standard library, including SQLite for notification records. |
| QA checks | [Requirements](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/requirements.txt) and [guide](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md) | Separate pinned environment for package checks. Ordinary skill use does not need these packages. |
| LinkedIn publishing example | [Python client](../examples/buffer_publisher.py) and [tests](../examples/test_buffer_publisher.py) | Python 3.11+ with SQLite. Live commands use Buffer’s GraphQL API. |
| Optional pet | [Companion download](../README.md#install-the-optional-pet) | A client supporting the v2 pet format. The ZIP contains the manifest and WebP sprite sheet. |

External tools and model access belong to the host environment. See the [support matrix](support-matrix.md) for what each workflow needs.

## Attribution

The [resource index](../RESOURCES.md) links to the original notices for architecture review, clarification, refactoring, context efficiency, documentation, Git workflows, QA and requirements tracing. Preserve each notice with the material it covers. See the [licensing record](licensing.md) for outstanding questions about redistribution.
