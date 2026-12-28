# Install Demir Bot locally

Version 0.1.5 includes 28 skills, including [Haskell](../plugins/demir-bot-pilot/skills/haskell-functional-programming/SKILL.md) and [visual video learning](youtube-learning.md). The [animated pet](../README.md#install-the-optional-pet) is a separate download. Installation requires no Python. The optional file comparison uses Python 3 and the Gemini helper uses Python 3.11+.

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
  demo=$(mktemp -d)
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
  sample=$(mktemp -d)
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

### Results from 28 December 2026

Version 0.1.5 was enabled in a clean, isolated Codex home. All 227 files matched, including the Gemini helper. The earlier 0.1.3 checks covered the request preview and mocked responses offline. Live Gemini analysis requires separate credentials and was not exercised.

Version 0.1.2 installed and was enabled in an isolated Codex home. All 224 installed files matched, including the robot PNG.

The earlier 0.1.1 installation used Codex CLI 0.180.0-alpha.5.1 and [source revision dad08c4](https://github.com/demirakbal/Demir-bot/commit/dad08c41a9ca41ac429d126fa980aa2b3d58fd1c). All 223 installed files matched. The checker identified the single missing file and returned to the original report after restoration. The dashboard listed 27 skills.

The [offline suite](../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md) passed 80 of 82 checks on Python 3.14.7 using available dependencies that differed from the pinned environment.

- The expected skill inventory omitted Project Requirements Discovery. The installed package contained the skill.
- The circular symlink fixture produced symlink and local-link errors. The test expected a link-resolution error.

These results cover local installation and helper behaviour. Automatic routing in a fresh model session, external integrations and the full upgrade and rollback process still need separate testing.

## Use an existing marketplace

If your Codex environment already lists this plugin, use the marketplace name shown by `codex plugin list --json`. For example, the maintainer’s configured local selector is `demir-bot-pilot@personal`. The demo above uses `demir-check` only in its temporary Codex home.

Start a new session in the environment where you installed the plugin. Check that the coordinator is available, then try the [first request](download-and-first-use.md#first-request). External services require separate setup. Avoid copying credentials or personal preferences into the repository.

See [troubleshooting](troubleshooting.md), [updates and recovery](update-and-recovery.md) and the [support matrix](support-matrix.md).
