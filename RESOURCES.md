# Source and dependency inventory

The public plugin uses the files under [plugins/demir-bot-pilot](plugins/demir-bot-pilot). The repository also contains optional examples, project profiles and artwork.

| Component | Source | Requirements |
| --- | --- | --- |
| 30 instruction skills | [Skills](plugins/demir-bot-pilot/skills) | A compatible Codex host. References and skill metadata are included. |
| Plugin identity and artwork | [Portable manifest](plugins/demir-bot-pilot/plugin.json) and [Codex manifest](plugins/demir-bot-pilot/.codex-plugin/plugin.json) | Package version 2.3.0. The [ChatGPT ZIP](downloads/Demir-Bot-2.3.0.zip) uses the public name Demir Bot and generalises creator-specific instructions. Both manifests use the same local robot PNG. |
| Launcher and demonstrations | [Selection preview](docs/skills.md#preview-a-choice) and [demo generator](plugins/demir-bot-pilot/skills/project-demonstrations/SKILL.md#local-example) | Python 3.11+. See [optional media dependencies](docs/support-matrix.md) for PDF and video. Sending a prompt requires Codex CLI. |
| Local diagnostics | [Python helpers](plugins/demir-bot-pilot/skills/demir-bot/tools) | Python standard library, including SQLite for notification records. |
| QA checks | [Requirements](tests/requirements.txt) and [guide](tests/README.md) | Separate pinned environment for package checks. Ordinary skill use does not need these packages. |
| LinkedIn publishing example | [Python client](examples/buffer_publisher.py) and [tests](tests/test_buffer_publisher.py) | Python 3.11+ with SQLite. Live commands use Buffer’s GraphQL API. |
| Optional pet | [Companion download](README.md#install-the-optional-pet) | A client supporting the v2 pet format. The ZIP contains the manifest and WebP sprite sheet. |

External tools and model access belong to the host environment. See the [support matrix](docs/support-matrix.md) for what each workflow needs.

## Licensing

The repository is public and has no blanket licence. The notices below apply to the material they cover. See [design credits](docs/credits.md) and the [adaptation record](plugins/demir-bot-pilot/skills/demir-bot/references/upstream-adaptations.md) for sources, scope and exclusions. Referenced services and tools retain their own terms.

| Component | Retained notice |
| --- | --- |
| Architecture review | [LICENSE](plugins/demir-bot-pilot/skills/architecture-review/LICENSE) |
| Code refactoring refactor clean | [LICENSE](plugins/demir-bot-pilot/skills/code-refactoring-refactor-clean/LICENSE) |
| Clarification | [LICENSE.upstream](plugins/demir-bot-pilot/skills/demir-bot/references/clarification/LICENSE.upstream) |
| Context | [LICENSE.upstream](plugins/demir-bot-pilot/skills/demir-bot/references/context/LICENSE.upstream) |
| Documentation and adrs | [LICENSE](plugins/demir-bot-pilot/skills/documentation-and-adrs/LICENSE) |
| Git and github workflow | [LICENSE.upstream](plugins/demir-bot-pilot/skills/git-and-github-workflow/LICENSE.upstream) |
| Qa and test evidence | [LICENSE](plugins/demir-bot-pilot/skills/qa-and-test-evidence/LICENSE) |
| Requirements and traceability | [LICENSE](plugins/demir-bot-pilot/skills/requirements-and-traceability/LICENSE) |
