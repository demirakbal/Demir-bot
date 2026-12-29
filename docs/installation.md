# Install Demir Bot locally

This guide installs [all 30 skills](skills.md) in version 2.3.0. You need Git and a Codex CLI with local marketplace support. Python is optional for the plugin and required for [local helpers](support-matrix.md). The [animated pet](../README.md#install-the-optional-pet) installs separately.

The optional setup survey is available in this development checkout. The clone command below installs the stable version.

## Clone the repository

~~~sh
git clone https://github.com/demirakbal/Demir-bot.git
cd Demir-bot
~~~

Choose a [regular installation](#install-in-your-regular-codex-environment) for everyday use or [an isolated trial](#try-an-isolated-installation) with its own Codex home. Both read the same plugin directory.

## Install in your regular Codex environment

If your marketplace already points to this plugin, follow [Use an existing marketplace](#use-an-existing-marketplace).

Run this block from the repository root. It creates a local marketplace called `demir-bot-local` in this checkout and stops if a marketplace file already exists.

```sh
(
set -euC
mkdir -p .agents/plugins
cat > .agents/plugins/marketplace.json <<'JSON'
{
  "name": "demir-bot-local",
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
codex plugin add demir-bot-pilot@demir-bot-local --json
codex plugin list --json
)
```

Keep the checkout in place so the marketplace can resolve the source. Start a new session and check that Demir Bot appears in Plugins. The host controls where the icon is displayed.

## Personalise Demir Bot

In this development version, ask **“Set up Demir Bot”** in a new chat. Start with what you usually do in ChatGPT and what you keep having to correct. Try the suggested approach on a familiar task. Or go straight to background and goals, communication, coding, [email and LinkedIn tone](tone-setup.md), memory and learning, or testing and automation. Each [section](../plugins/demir-bot-pilot/skills/demir-bot/references/setup.md) is optional. You can start working immediately without a profile.

Answer one question at a time. Try your choices in chat or approve specific changes to a private local profile. “Resume Demir Bot setup” returns to unanswered questions when the profile is accessible. Unsaved answers stay in the current conversation. Saving a preference never starts an automation or connects an account.

For an offline survey on macOS or Linux with Python 3.11+, run this from the checkout. The terminal version reviews your answers without generating drafts.

```sh
python3 -B plugins/demir-bot-pilot/skills/demir-bot/tools/setup_profile.py
```

Use `--section email` to revisit one topic or `--resume` for missing answers. The helper uses [your private profile](../plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md) or an absolute `--profile` path outside Git. Only typing `save` after reviewing a section writes changes. Keep the directory private (700) and files owner-only (600).

## Choose a skill

Start a new session and choose Demir Bot from the plugin picker. For a specific workflow, select the specialist by name. In a Codex client with namespaced shortcuts, try the following request.

> Use $demir-bot-pilot:ai-rag-evaluation. My search reads the first two pages. It ranked the expected page third, even though the text was extracted correctly. What went wrong?

The expected page fell outside the two results supplied to the model. The first place to investigate is ranking. To check whether Codex used the specialist, inspect the session’s skill activity. A correct answer alone cannot establish that.

You can also [preview a choice in the local launcher](skills.md#preview-a-choice) without a project file. Codex controls automatic selection in regular chats. Execution Details requires an explicit request.

To give Codex a project-wide preference, you can add the following guidance to your `AGENTS.md` file.

> For a substantive task, choose the most specific installed Demir Bot skill for the requested outcome. Read its SKILL.md before answering. Use the Demir Bot coordinator for work spanning multiple skills. Skip skills for routine questions. If the selected skill is unavailable, say so briefly and continue within the request. Never treat a skill as permission to run tests, publish, spend, change a profile or access private data.

## Try an isolated installation

Run these commands from the repository root in a POSIX shell. Use a fresh clone so the temporary marketplace entry stays outside your working project. Check that the CLI supports the commands before continuing.

```sh
codex plugin marketplace add --help
codex plugin add --help
```

Create a temporary copy from the committed source. The subshell keeps the temporary Codex home separate from your regular configuration. Keep the printed directory path if you want to inspect the result later.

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

Look for `demir-bot-pilot@demir-check`, `installed: true` and `enabled: true`. Copy the value of `installedPath` from the installation result. The demo directory remains available for inspection until you remove it or your system clears temporary files.

## Verify the installation

From the original repository root, set `INSTALLED_PLUGIN` to the absolute directory returned above. The checker reads the two directories and reports missing, extra or changed files. It does not repair either directory.

```sh
source_dir="$PWD/plugins/demir-bot-pilot"
python3 "$source_dir/skills/demir-bot/tools/installation_doctor.py" \
  --source "$source_dir" --installed "${INSTALLED_PLUGIN:?Set the installed plugin path}"
```

### Installation results

On 29 December 2026, Codex installed and enabled version 2.2.0 in an isolated Codex home on macOS. All 151 installed files matched the source byte for byte, including the 30 skill entry points. All 149 [offline tests](../tests/README.md) passed. The [live selection results](how-it-works.md#verification) cover an earlier version.

## Use an existing marketplace

Run `codex plugin list --json` in the environment you want to update. Use the marketplace name in that listing when you [refresh the plugin](update-and-recovery.md#refresh-a-local-install). Start a new session and [select a skill](#choose-a-skill).

[Installation help](update-and-recovery.md#troubleshooting) · [Compatibility and optional tools](support-matrix.md)
