# Install Demir Bot locally

Version 2.0.1 includes 30 skills, including [Haskell](../plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md) and [visual YouTube learning](youtube-learning.md). The [animated pet](../README.md#install-the-optional-pet) is a separate download. Installation requires no Python. The optional file comparison uses Python 3 and the Gemini helper uses Python 3.11+.

## Install in your regular Codex environment

Start with a [fresh clone](download-and-first-use.md). You need a Codex CLI with local marketplace support. If your marketplace already points to this plugin, follow [Use an existing marketplace](#use-an-existing-marketplace) instead.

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

## Choose a skill

Start a new session and choose Demir Bot from the plugin picker. For a specific workflow, select the specialist by name. In a Codex client with namespaced shortcuts, try the following request.

> Use $demir-bot-pilot:ai-rag-evaluation. My search reads the first two pages. It ranked the expected page third, even though the text was extracted correctly. What went wrong?

The expected page fell outside the two results supplied to the model. The first place to investigate is ranking. To check whether Codex used the specialist, inspect the session’s skill activity. A correct answer alone cannot establish that.

To choose from a plain-language request, [preview a route](skills.md#preview-a-choice) locally before using Codex.

The [optional launcher](../plugins/demir-bot-pilot/skills/demir-bot/references/automatic-selection.md) can choose a workflow without a project file. Codex controls automatic selection in ordinary chats. Execution Details is available only on explicit request. If your project uses an AGENTS.md file, you can add this optional instruction to encourage selection for the whole project.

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

To reproduce the missing-file demo, run this next block in the same shell. It moves one file in a new disposable copy and restores it after the comparison. The installed plugin stays intact.

```sh
(
  set -eu
  sample=$(mktemp -d "${TMPDIR:-/tmp}/demir-sample.XXXXXXXX")
  cp -R "$INSTALLED_PLUGIN" "$sample/copy"
  check_copy() {
    python3 "$source_dir/skills/demir-bot/tools/installation_doctor.py" \
      --source "$source_dir" --installed "$sample/copy"
  }
  file="$sample/copy/skills/project-requirements-discovery/SKILL.md"
  check_copy > "$sample/baseline.json"
  mv "$file" "$sample/held.md"
  check_copy
  mv "$sample/held.md" "$file"
  check_copy > "$sample/restored.json"
  cmp "$sample/baseline.json" "$sample/restored.json" && echo "Original report restored"
)
```

### Installation results

On 29 December 2026, Codex CLI 0.180.0-alpha.5.1 on macOS discovered and enabled all 30 skills in a fresh installation from a local clone. All installed files matched the package. A separate disposable marketplace exercised the upgrade from 0.1.5, rollback to the previous version and reinstall. Synthetic private profiles remained intact.

The [offline package suite](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md) passed 108 checks using Python 3.12 and the listed dependency versions. The 14 Buffer and Gemini example tests used simulated responses. These tests cover package structure, local helpers and examples. The [model evaluation](how-it-works.md#verification) covers a separate set of synthetic requests. The integration checks used no live provider accounts.

## Use an existing marketplace

If your Codex environment already lists this plugin, use the marketplace name shown by `codex plugin list --json`. For example, the maintainer’s configured local selector is `demir-bot-pilot@personal`. The demo above uses `demir-check` only in its temporary Codex home.

Start a new session in the environment where you installed the plugin. Check that the coordinator is available, then try the [first request](download-and-first-use.md#first-request). External services require separate setup. Avoid copying credentials or personal preferences into the repository.

See [troubleshooting](troubleshooting.md), [updates and recovery](update-and-recovery.md) and the [support matrix](support-matrix.md).
