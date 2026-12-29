# Install and set up Demir Bot

[Install in ChatGPT](#install-in-chatgpt) · [Install in Codex](#before-you-start) · [Personalise your replies](#personalise-demir-bot) · [Try a task](#choose-a-skill) · [Update an existing installation](#use-an-existing-marketplace)

Already using version 2.3.0? Go straight to [setup](#personalise-demir-bot). You can use all [30 skills](skills.md) without a personal profile.

## Install in ChatGPT

1. [Download Demir-Bot-2.3.0.zip](https://github.com/demirakbal/Demir-bot/raw/refs/heads/main/downloads/Demir-Bot-2.3.0.zip). Keep it zipped. GitHub’s **Code → Download ZIP** includes the entire repository and won’t work for this step.
2. Open [ChatGPT on the web](https://chatgpt.com/), go to **Plugins → Add ZIP file** and select the downloaded file.
3. In a new chat, select **Demir Bot** and send **Set up Demir Bot.** Continue with [personalisation](#personalise-demir-bot).

If **Add ZIP file** is missing, check your workspace permissions and [OpenAI’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Each import is an independent copy. Updates are manual, and connected apps require their own permissions. The local commands below are only for Codex.

## Before you start

For a local Codex installation, use the GitHub repository. Use a terminal with Git and a Codex CLI that supports local marketplaces. The commands below use macOS or Linux shell syntax. You only need Python for the optional [offline questionnaire](#offline-questionnaire) and other [local tools](support-matrix.md).

```sh
git --version
codex plugin marketplace add --help
codex plugin add --help
```

If either Codex command is missing, check your CLI version before continuing. Installing the plugin does not add it to your ChatGPT account or connect any external services.

## Clone the repository

```sh
git clone https://github.com/demirakbal/Demir-bot.git
cd Demir-bot
```

Keep this folder where you want to maintain the plugin. Codex uses it as the source for updates. For a temporary trial, [use an isolated installation](#try-an-isolated-installation) instead of the next step.

## Install in your regular Codex environment

Already registered Demir Bot? [Use your existing marketplace](#use-an-existing-marketplace) to avoid a duplicate entry.

Run this block from the repository root. It creates a local marketplace called `demir-bot-local` in this checkout and stops if a marketplace file already exists.

```sh
(
set -euC
mkdir -p .agents/plugins
cat > .agents/plugins/marketplace.json <<'JSON'
{
  "name": "demir-bot-local",
  "interface": {"displayName": "Demir Bot local"},
  "plugins": [{
    "name": "demir-bot-pilot",
    "source": {"source": "local", "path": "./plugins/demir-bot-pilot"},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Productivity"
  }]
}
JSON
codex plugin marketplace add "$PWD"
codex plugin add demir-bot-pilot@demir-bot-local --json
codex plugin list --marketplace demir-bot-local --json
)
```

Look for `demir-bot-pilot@demir-bot-local` with `installed: true` and `enabled: true`. Version **2.3.0** includes the setup survey. If you see an earlier version, check the [source and marketplace](update-and-recovery.md#identify-the-installation).

## Personalise Demir Bot

Open a new chat, select **Demir Bot** in Plugins and send this message.

> Set up Demir Bot.

If you prefer an explicit shortcut, try `Use $demir-bot-pilot:demir-bot to set up my preferences.`

Setup starts when you ask for it. The first question is **“What do you usually use ChatGPT for?”** Give one or two examples. Mention anything you keep having to correct, such as getting a full solution when you wanted a hint. You can skip any question, change an answer or stop.

### Try it with a familiar task

Suppose you give this answer.

> I study programming and maintain a Python app at work. For coursework, give me one hint and wait. At work, show me the smallest fix first.

Demir Bot can ask a follow-up and show a sample reply. To check the difference yourself, try this question once as coursework and once as a work task.

> My loop uses `for i in range(len(items) - 1):`. Why does it skip the last item?

| Context | Illustrative reply |
| --- | --- |
| Coursework | If there are three items, which indices does `range(2)` visit? |
| Work | Use `for i in range(len(items)):`. Python stops before the upper bound. |

If a reply misses the mark, say what should change before saving. For example, “At work, show only the changed line unless I ask why.”

### Choose one topic

You can start with any row and finish there. For the full questionnaire, ask Demir Bot to walk you through all six topics.

| Topic | What to ask |
| --- | --- |
| Background and goals | Set up Demir Bot for my degree. Ask what I’m studying and how I practise. |
| Communication | Set up my preferences for replies. Give me the recommendation first and one sentence explaining why. |
| Coding | Set up my preferences for coding. Match the project style and keep each fix small. |
| [Email and LinkedIn](tone-setup.md) | “Set up my email tone” or “Start the LinkedIn tone survey.” |
| Memory and learning | Set up my preferences for feedback. Ask before turning a correction into a lasting rule. |
| Testing and automation | Set up my preferences for testing. Suggest the smallest relevant check and wait for me to request it. |

Email and LinkedIn each have six questions and a separate review. You can try two draft styles without connecting an account. Choosing a style never sends or publishes anything.

### Save, change or resume

After each topic, review the proposed changes. Choose what to keep.

- **This chat only.** Say “Use this here without saving.” If you want to reuse it elsewhere, ask for a short summary you can copy.
- **Save for later.** Ask to see the exact changes and destination. Approve only what you want saved. A local profile is available to sessions that can read the same directory.
- **Change one rule.** Say “For coursework, give me a worked example after my second attempt. Show me the revised rule before saving.”
- **Continue later.** Say “Resume Demir Bot setup.” With access to your saved answers, Demir Bot can pick up the unanswered questions. Unsaved answers are available only in the original conversation.

### Where preferences live

In Codex, the default [private profile](../plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md) lives in `~/.codex/demir-bot-private/`. A custom `CODEX_HOME` changes the base directory. `DEMIR_BOT_PROFILE_DIR` selects a specific profile. Keep it outside Git.

| File | What goes there |
| --- | --- |
| `facts.md` | Background and goals you choose to share |
| `preferences.md` | How you want replies, code changes and feedback handled |
| `tones/email.md` and `tones/linkedin.md` | Separate writing styles for each audience |

Local settings do not automatically sync to another device or to ChatGPT. Saving a preference never grants permission to run tests or start an automation.

## Choose a skill

Select **Demir Bot** and describe your task, or choose a [specialist](skills.md) directly. If your client supports namespaced shortcuts, try this request.

> Use $demir-bot-pilot:ai-rag-evaluation. My search reads the first two pages. It ranked the expected page third. What should I check first?

The expected page fell outside the two results supplied to the model. Check ranking first. To see which specialist ran, inspect the session’s skill activity. You can also [preview the choice offline](skills.md#preview-a-choice).

<details>
<summary>Optional project instructions for Codex</summary>

If your team wants Codex to select a specialist automatically, you can add this guidance to the project’s `AGENTS.md` file.

> For a substantive task, choose the most specific installed Demir Bot skill for the requested outcome. Use the coordinator for work spanning multiple skills. Skip skills for routine questions. If a skill is unavailable, say so and continue within the request. Skill selection alone gives no permission to run tests, publish, spend, change a profile or access private data.

</details>

## Offline questionnaire

On macOS or Linux with Python 3.11 or later, run the questionnaire from the repository root. It works without a model or network connection. It reviews answers and leaves draft generation to chat.

```sh
python3 -B plugins/demir-bot-pilot/skills/demir-bot/tools/setup_profile.py
```

Choose a topic or type `all`. For writing, choose `4a` for email, `4b` for LinkedIn or `4` for both. Enter `A`, `A+B` or your own answer. Press Enter to skip a question. Use `back` to revisit an answer, `next` to discard the current topic or `stop` to exit. At review, type `edit` to revise, `save` to write the displayed changes or press Enter to discard them.

To revisit one topic or continue an earlier setup, append an option to the command above.

| Option | Effect |
| --- | --- |
| `--section email` | Revisit email settings while leaving LinkedIn alone. |
| `--resume` | Ask only questions without saved answers. |
| `--profile /absolute/path/to/profile` | Use a separate private folder outside Git. Replace the example path with your own. |

The helper expects owner-only access to the profile directory (`700`) and files (`600`). It leaves skipped fields and unrelated notes intact.

## Try an isolated installation

Run the following block from the repository root to install a temporary copy of the committed source. The subshell keeps the temporary Codex home separate from your regular configuration. Keep the printed directory path if you want to inspect the result later.

```sh
(
  set -eu
  demo=$(mktemp -d "${TMPDIR:-/tmp}/demir-check.XXXXXXXX")
  printf 'Demo directory: %s\n' "$demo"
  git clone --quiet --no-local . "$demo/source"
  cd "$demo/source"
  export CODEX_HOME="$demo/codex"
  mkdir -p "$CODEX_HOME" .agents/plugins
  cat > .agents/plugins/marketplace.json <<'JSON'
{
  "name": "demir-check",
  "interface": {"displayName": "Demir Bot local demo"},
  "plugins": [{
    "name": "demir-bot-pilot",
    "source": {"source": "local", "path": "./plugins/demir-bot-pilot"},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Productivity"
  }]
}
JSON
  codex plugin marketplace add "$PWD"
  codex plugin add demir-bot-pilot@demir-check --json
  codex plugin list --json
)
```

Look for `demir-bot-pilot@demir-check`, `installed: true` and `enabled: true`. Copy the value of `installedPath` from the installation result. The temporary installation stays separate from your usual Codex sessions. For everyday use, follow the [regular installation](#install-in-your-regular-codex-environment).

## Verify the installation

From the original repository root, set `INSTALLED_PLUGIN` to the absolute `installedPath` returned by `codex plugin add`. The checker reads the two directories and reports missing, extra or changed files. It does not repair either directory.

```sh
# Replace this example with the installedPath from your installation.
INSTALLED_PLUGIN="/absolute/path/to/installed/plugin"
source_dir="$PWD/plugins/demir-bot-pilot"
python3 "$source_dir/skills/demir-bot/tools/installation_doctor.py" \
  --source "$source_dir" --installed "${INSTALLED_PLUGIN:?Set the installed plugin path}"
```

### Installation results

On 29 December 2026, Codex installed and enabled version 2.3.0 in an isolated Codex home on macOS. All 153 installed files matched the source byte for byte, including the 30 skill entry points. All 162 [offline tests](../tests/README.md) passed. The [live selection results](how-it-works.md#verification) cover an earlier version.

## Use an existing marketplace

Run `codex plugin list --json` in the environment you want to update. Use the marketplace name in that listing when you [refresh the plugin](update-and-recovery.md#refresh-a-local-install). Start a new session and [select a skill](#choose-a-skill).

[Installation help](update-and-recovery.md#troubleshooting) · [Compatibility and optional tools](support-matrix.md)
