# Architecture

Demir Bot runs inside Codex. The plugin supplies instructions and reference material. Codex supplies the model, file access and any connected tools.

## How a request moves through the plugin

```mermaid
flowchart TD
    A["Request and project context"] --> B["Coordinator"]
    B --> C["Select relevant skills"]
    C --> D{"Tool needed?"}
    D -->|Yes| E["Use a permitted tool"]
    D -->|No| F["Prepare the response"]
    E --> F
    F --> G["Return the work and observed results"]
```

The [coordinator](../plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) identifies the intended outcome and selects guidance from the [routing table](../plugins/demir-bot-pilot/skills/demir-bot/references/routes.md). Each of the 29 specialists has a `SKILL.md` entry point. References hold details that only some tasks need.

### Example — one bug, two possible requests

A settings screen replaces a valid value of zero with the default. If the user asks for an explanation, the assistant can trace the condition that treats zero as missing. If the user asks for a fix and tests, it can also change the condition and check both zero and missing input. The source is the same in both cases. The requested outcome determines which steps belong in the response.

[Follow the worked example](../examples/zero-default/walkthrough.md) or [explore the barcode scanner workflow](../README.md#example-workflow--adding-a-barcode-scanner).

## Where each part lives

| Component | Responsibility |
| --- | --- |
| [Plugin manifests](../plugins/demir-bot-pilot/) | Identify the package, version, skill directory and artwork. |
| [Specialist instructions](../plugins/demir-bot-pilot/skills/) | Describe how to approach a task and which references to consult. |
| [Project profiles](../.codex/agents/) | Define optional coding, research, university and career roles for hosts that support delegation. |
| [Private profile](tone-setup.md) | Store approved preferences separately from shareable project files. |
| [Provider routing](../plugins/demir-bot-pilot/skills/demir-bot/references/plugin-routes.md) | Match a task to tools available in the session. The host controls access. |
| [Local helpers](../plugins/demir-bot-pilot/skills/demir-bot/tools/) | Inspect installations, catalogue skills, fingerprint files and track notification attempts. |

## From a draft to an external action

A writing skill can produce a draft without access to an account. Publishing requires a separate integration. The [Buffer example](buffer.md) shows where an instruction becomes an enforceable software check. The client presents the destination and delivery settings, then reserves a reviewed draft in a SQLite transaction before contacting Buffer. If the response is lost, the record stays on hold.

## Verification

The [installation guide](installation.md#verify-the-installation) covers source comparison. The [QA suite](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md) checks package structure and local behaviour. The [evaluation runner](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/runner/README.md) pairs each request with the relevant instructions. It measures how the model applies the supplied guidance.

In the first GPT-6.3 Astra run, 62 of 69 responses met the criteria. Four missed a requirement and three were inconclusive. The misses involved focus verification, CI timeouts, conflicting requirements and reduced motion. Two tasks lacked necessary example data. The event recorder could not distinguish a warning from a tool action in the first case.

After revising the instructions and inputs, all nine affected cases met the criteria in a separate run. The two runs used different inputs. Neither establishes automatic skill selection. For a specific workflow, [select the named specialist](installation.md#choose-a-skill).
