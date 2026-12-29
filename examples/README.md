# Examples

| Example | What to look for |
| --- | --- |
| [Preserve a valid zero](zero-default/walkthrough.md) | Distinguish a missing value from a valid numeric input. |
| [Email brief](professor-email/brief.md) and [sample draft](professor-email/representative-output.md) | Turn a short request into a focused email without adding facts. |
| [Buffer publisher](buffer_publisher.py) and [offline tests](test_buffer_publisher.py) | Use a SQLite reservation to protect an approved LinkedIn post against duplicate submission. |
| [Silent settings change](visual-check.mp4) and [offline Gemini checks](test_gemini_video.py) | [Compare two sampling rates](../docs/youtube-learning.md) to spot a brief confirmation without a transcript. |

The first two examples use fictional inputs. The Python client is runnable and separate from the plugin. Follow the [setup guide](../docs/buffer.md) to try it offline before connecting your own account. Only the explicit dispatch command can submit a post.

See the [cookbook](../docs/cookbook.md) for more requests and [tone setup](../docs/tone-setup.md) for reusable writing preferences.

## Reproduce a workflow

[Run the retrieval demo](../docs/workflows.md#reproduce-the-retrieval-example) with Python 3.11 or later. Open the generated page and follow the links from input to report. The [workflow guides](../docs/workflows.md) include a research comparison, a chart audit and an adaptive quiz. To try automatic selection without sending a prompt, use the [local preview](../docs/skills.md#preview-a-choice).
