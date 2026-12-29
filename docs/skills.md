# Demir Bot skill catalogue

The [coordinator](../plugins/demir-bot-pilot/skills/demir-bot/SKILL.md) helps when a request spans several tasks. To choose a specialist yourself, find your task below. Each name opens the instructions that ship with the plugin.

[Planning and design](#planning-and-design) · [Software development](#software-development) · [Testing and review](#testing-and-review) · [Research and analysis](#research-and-analysis) · [Learning and coursework](#learning-and-coursework) · [Writing and sharing](#writing-and-sharing)

## Planning and design

| Specialist | Example request |
| --- | --- |
| [Requirements discovery](../plugins/demir-bot-pilot/skills/project-requirements-discovery/SKILL.md) | Run a discovery interview about room booking. Ask one question at a time. |
| [From demo to requirements](../plugins/demir-bot-pilot/skills/demonstration-development/SKILL.md) | Turn this app walkthrough into acceptance criteria. |
| [Traceability](../plugins/demir-bot-pilot/skills/requirements-and-traceability/SKILL.md) | Trace the requirement for a timeout message to acceptance criteria. |
| [Architecture review](../plugins/demir-bot-pilot/skills/architecture-review/SKILL.md) | Review the architecture of a booking service that writes directly to billing tables. |

## Software development

| Specialist | Example request |
| --- | --- |
| [Refactoring](../plugins/demir-bot-pilot/skills/code-refactoring-refactor-clean/SKILL.md) | Refactor this function while preserving its handling of zero. |
| [Frontend accessibility](../plugins/demir-bot-pilot/skills/frontend-quality-and-accessibility/SKILL.md) | Review keyboard navigation in a dialog that ignores Escape. |
| [SwiftUI performance](../plugins/demir-bot-pilot/skills/swiftui-performance-and-concurrency/SKILL.md) | Why does my SwiftUI list freeze while decoding a response? |
| [Haskell](../plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md) | Give me a hint for implementing length with foldr in Haskell. |
| [Machine learning](../plugins/demir-bot-pilot/skills/ml-training-specialist/SKILL.md) | Plan how to fine-tune a classifier on 300 labelled examples. |
| [Git and GitHub](../plugins/demir-bot-pilot/skills/git-and-github-workflow/SKILL.md) | Explain this Git merge conflict without changing my working tree. |

## Testing and review

| Specialist | Example request |
| --- | --- |
| [Visual debugging](../plugins/demir-bot-pilot/skills/visual-debugging/SKILL.md) | Use the recording to write a timestamped bug report. |
| [Retrieval evaluation](../plugins/demir-bot-pilot/skills/ai-rag-evaluation/SKILL.md) | Evaluate a retriever that ranks the expected page third but returns two results. |
| [Testing](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/SKILL.md) | Propose a regression check for duplicate saves. |
| [Agent configuration](../plugins/demir-bot-pilot/skills/agent-configuration-review/SKILL.md) | Review the proposed agent configuration for duplicate skills. |
| [Privacy review](../plugins/demir-bot-pilot/skills/privacy-review/SKILL.md) | Review the privacy implications of retaining names in analytics logs. |
| [Release readiness](../plugins/demir-bot-pilot/skills/release-readiness-and-observability/SKILL.md) | Outline a rollback plan for a deployment that doubled the error rate. |
| [Execution details](../plugins/demir-bot-pilot/skills/execution-details/SKILL.md) | Show execution details for the previous task using observable actions only. |

## Research and analysis

| Specialist | Example request |
| --- | --- |
| [Research and idea validation](../plugins/demir-bot-pilot/skills/deep-research-and-idea-validation/SKILL.md) | Compare my thesis idea with these studies. What question is still open? |
| [Scientific figures](../plugins/demir-bot-pilot/skills/scientific-visualization/SKILL.md) | Check the chart labels against the original denominators. |
| [Legal feasibility](../plugins/demir-bot-pilot/skills/jurisdiction-specific-legal-feasibility/SKILL.md) | Which jurisdiction and user details do you need to scope this review? |

## Learning and coursework

| Specialist | Example request |
| --- | --- |
| [Video learning](../plugins/demir-bot-pilot/skills/youtube-learning/SKILL.md) | Explain the silent code edit in this YouTube tutorial. |
| [Interactive learning](../plugins/demir-bot-pilot/skills/interactive-learning/SKILL.md) | Quiz me on my notes one question at a time. |
| [Assignment planning](../plugins/demir-bot-pilot/skills/assignment-planning-and-delivery/SKILL.md) | Plan my assignment from the rubric. |
| [Submission review](../plugins/demir-bot-pilot/skills/assignment-deliverables-checker/SKILL.md) | Check my submission against the rubric and list any missing files. |

## Writing and sharing

| Specialist | Example request |
| --- | --- |
| [Documentation](../plugins/demir-bot-pilot/skills/documentation-and-adrs/SKILL.md) | Write a decision record for choosing SQLite for an offline app. |
| [From repository to skill](../plugins/demir-bot-pilot/skills/repository-to-skill/SKILL.md) | Draft a reusable skill for this repository. Leave it uninstalled. |
| [Project demonstrations](../plugins/demir-bot-pilot/skills/project-demonstrations/SKILL.md) | Plan a recruiter demo of our search prototype. |
| [Personal writing](../plugins/demir-bot-pilot/skills/personal-writing/SKILL.md) | Draft an email asking for feedback on my report. |
| [LinkedIn planning](../plugins/demir-bot-pilot/skills/demir-linkedin/SKILL.md) | Explain what I need to schedule a LinkedIn post. Take no action. |

## Preview a choice

Run this from the repository root with Python 3.11 or later. The preview needs no account or model call.

~~~sh
python3 -B plugins/demir-bot-pilot/skills/demir-bot/tools/route.py --json "Quiz me on my notes one question at a time."
~~~

The `skill` field should contain `interactive-learning`. Try another request from the tables above. The launcher checks phrases and picks one matching workflow. You can [override the choice](installation.md#choose-a-skill) when a request has more than one goal.

The [launcher](../plugins/demir-bot-pilot/skills/demir-bot/references/automatic-selection.md) sends a request to Codex only with `--run`. Ordinary chats use the host’s own picker. Execution Details requires an explicit request. Selecting a skill grants no permission to send a message or publish a post.

[Worked examples](../examples/README.md) · [Earlier shortcuts](update-and-recovery.md#update-older-shortcuts) · [How selection was checked](how-it-works.md#verification)
