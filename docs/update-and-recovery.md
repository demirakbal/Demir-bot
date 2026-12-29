# Updates and recovery

## Identify the installation

Run `codex plugin list --json`. Record the current version, marketplace and source path. Check for local edits and retain a copy of the last working revision. Keep private profiles and queues outside the source checkout.

## Moving to 2.3.0

[Refresh your existing installation](#refresh-a-local-install) and start a new session. Your existing private profile stays in place. To try the [personal setup](installation.md#personalise-demir-bot), select Demir Bot and ask “Set up Demir Bot.” You can skip questions you already answered.

## Moving to 2.2.0

Refresh the plugin using your existing marketplace. [Feedback suggestions](../plugins/demir-bot-pilot/skills/demir-bot/references/learning-proposals.md#conversation-mode) and [maintenance checks](../plugins/demir-bot-pilot/skills/demir-bot/references/capability-maintenance.md#local-monitor) are optional. No profile migration or automatic activation runs. Before switching versions, pause any monitor and remove its host schedule. Keep the approved private state and proposal files outside the checkout. Use the previous checkout and reinstall from its marketplace to roll back.

## Moving to 2.1.0

Refresh the plugin using your existing marketplace. [Shared memory](../plugins/demir-bot-pilot/skills/demir-bot/references/shared-memory.md) is optional. Your old profiles stay in place. There is no automatic migration or account connection.

## Moving from 2.0.1 to 2.0.2

The skills keep their names and selection rules. In the source checkout, use [tests/](../tests/README.md) for offline checks and evaluation cases. Open each skill’s `SKILL.md` for instructions and examples. Existing private profiles and tool paths are unchanged.

## Moving from 0.1.5 to 2.0.2

Version 2.0.2 has 30 skills, up from 28 in 0.1.5. Seven skills were added and five older shortcuts moved into existing workflows.

## Update older shortcuts

Use these names in the Codex picker. The local launcher also [recognises previous shortcuts](../plugins/demir-bot-pilot/skills/demir-bot/references/legacy-routes.json).

| Previous shortcut | Choose now | What to request |
| --- | --- | --- |
| clarify-and-execute | demir-bot | Resolve material ambiguities before proceeding. |
| context-efficiency | demir-bot | Reuse relevant sources or prepare a handoff. |
| automated-assignment-completer | assignment-planning-and-delivery | Complete agreed stages in order within course rules. |
| email-tone | personal-writing | Apply the email profile to a draft. |
| linkedin-tone | personal-writing | Apply the LinkedIn profile. For account actions use demir-linkedin. |

Your separate email and LinkedIn [writing profiles](tone-setup.md) can stay where they are.

## Refresh a local install

For a clean clone following the public main branch, update the source using a fast-forward only. Review any local changes before proceeding. The example below uses the marketplace from [regular installation](installation.md#install-in-your-regular-codex-environment).

```sh
git status --short --branch
git pull --ff-only
codex plugin add demir-bot-pilot@demir-bot-local --json
codex plugin list --json
```

Substitute the marketplace shown in your own listing if it differs. A temporary trial uses a separate Codex home. Check the [installed files](installation.md#verify-the-installation) and start a fresh session. Editing the cache directly can leave the next update out of sync.

## Roll back

Use the last known working source revision in a separate checkout if the current one contains changes you want to keep. Check the marketplace source pointer before reinstalling. Confirm the restored version and compare the files. A separate local index, cloud plugin and website each retain their own state.

## Uninstall

If you want to remove the local registration used in the example, verify the selector first and run the following in that Codex environment.

```sh
codex plugin remove demir-bot-pilot@demir-bot-local --json
codex plugin list --json
```

The pet, personal preferences and optional Buffer queue have separate storage. Preserve them unless you explicitly intend to remove those records. See [troubleshooting](#troubleshooting) for duplicate registrations.

## Troubleshooting

### The plugin is missing or listed twice

Run `codex plugin list --json` in the same environment where you installed the plugin. Compare the plugin ID, marketplace name, source path and enabled state. A personal cloud copy and a local copy can share a display name. Check the source before removing anything.

If the plugin appears only in the temporary example, the installation belongs to that temporary Codex home. Use [regular installation](installation.md#install-in-your-regular-codex-environment) for everyday use.

### A skill or icon is missing

1. Confirm that the checkout contains the [plugin files](../plugins/demir-bot-pilot). Both manifests should point to the same artwork.
2. Compare the source and installed directories with the [installation checker](installation.md#verify-the-installation).
3. If files differ, refresh the correct registration. Start a new session and check the skill catalogue. The client decides where to display artwork.

### A draft sounds wrong

Check which [tone profile](tone-setup.md) is in use. Email and LinkedIn have separate settings. If a profile is unavailable in this client, supply a short example or an approved preference summary.

### A tool or video is unavailable

Confirm the tool is connected and supports the requested action. For a missing diagram or silent step in a tutorial, provide a timestamped screenshot or a short clip. See [visual learning](youtube-learning.md).

### A Buffer submission has no receipt

Inspect the job with `show`. If it is held, check the exact destination, text and schedule in Buffer before acting. Follow [reconciliation](buffer.md#what-happens-after-approval). A missing response does not establish that the submission failed.

### Reporting an issue

Include the relevant version, environment, a minimal example and the observed result. Remove personal data and secrets. See [contributing](../CONTRIBUTING.md) or [security reporting](../SECURITY.md).
