# Release checklist

Use this checklist for a specific distribution package. The [public repository](../README.md) provides the development source. The [installation record](installation.md#results-from-28-december-2026) describes checks on particular snapshots.

## Before packaging

| Area | Acceptance check |
| --- | --- |
| Identity | Both manifests agree on the plugin name and version. Referenced artwork exists in the package. |
| Contents | Compare the included skill names with the expected inventory. Inspect local references and retained upstream notices. |
| Privacy | Exclude personal profiles, credentials, real drafts, queues, private tools and backups. Review the actual archive. |
| Compatibility | State the supported clients and prerequisites. Record the CLI, OS and dependency versions used. |
| Installation | Install in a disposable environment. Compare files, confirm discovery and try a representative request. |
| Behaviour | Record the original input, expected outcome, observed result and any missing evidence for each selected scenario. |
| Recovery | Exercise update, rollback and removal with a disposable profile. Confirm unrelated settings survive. |
| Distribution | Review [licensing](licensing.md), verify download links and check that setup steps match the distributed files. |

## If a check fails

Record the affected revision, reproduction steps and impact. Hold the affected package if the failure could expose private material, cause an unintended action or prevent recovery. For a documentation problem, identify which instructions need correction and repeat the affected check.

## Rollback

Preserve the previous version and the user’s private settings. Restore the affected source, refresh the exact registration and compare the installed files again. A Git rollback leaves separate cloud and website deployments unchanged. Follow the [recovery guide](update-and-recovery.md) for the selected installation.
