# Troubleshooting

## The plugin is missing or listed twice

Run `codex plugin list --json` in the same environment where you installed the plugin. Compare the plugin ID, marketplace name, source path and enabled state. A personal cloud copy and a local copy can share a display name. Check the source before removing anything.

If the plugin appears only in the temporary example, the installation belongs to that temporary Codex home. Use [regular installation](installation.md#install-in-your-regular-codex-environment) for everyday use.

## A skill or icon is missing

1. Confirm that the checkout contains the [plugin files](../plugins/demir-bot-pilot/). Both manifests should point to the same artwork.
2. Compare the source and installed directories with the [installation checker](installation.md#verify-the-installation).
3. If files differ, refresh the correct registration. Start a new session and check the skill catalogue. The client decides where to display artwork.

## A draft sounds wrong

Check which [tone profile](tone-setup.md) is in use. Email and LinkedIn have separate settings. If a profile is unavailable in this client, supply a short example or an approved preference summary.

## A tool or video is unavailable

Confirm the tool is connected and supports the requested action. For a missing diagram or silent step in a tutorial, provide a timestamped screenshot or a short clip. See [visual learning](youtube-learning.md).

## A Buffer submission has no receipt

Inspect the job with `show`. If it is held, check the exact destination, text and schedule in Buffer before acting. Follow [reconciliation](buffer.md#what-happens-after-approval). A missing response does not establish that the submission failed.

## Reporting an issue

Include the relevant version, environment, a minimal example and the observed result. Remove personal data and secrets. See [contributing](../CONTRIBUTING.md) or [security reporting](../SECURITY.md).
