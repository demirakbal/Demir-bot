# Updates and recovery

## Identify the installation

Run `codex plugin list --json`. Record the current version, marketplace and source path. Check for local edits and retain a copy of the last working revision. Keep private profiles and queues outside the source checkout.

## Moving from 0.1.5 to 2.0.1

Version 2.0.1 has 30 skills, up from 28 in 0.1.5. Seven skills were added and five older shortcuts moved into existing workflows.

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

The pet, personal preferences and optional Buffer queue have separate storage. Preserve them unless you explicitly intend to remove those records. See [troubleshooting](troubleshooting.md) for duplicate registrations.
