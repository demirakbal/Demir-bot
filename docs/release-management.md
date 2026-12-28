# Versioning and releases

The [changelog](../CHANGELOG.md) tracks the public Codex plugin. The plugin identifier is `demir-bot-pilot`. Both [portable](../plugins/demir-bot-pilot/plugin.json) and [Codex](../plugins/demir-bot-pilot/.codex-plugin/plugin.json) manifests use the same public version. Personal cloud installations follow a separate release history.

## Choosing a version

Use a patch for compatible fixes and packaging updates, a minor version for new compatible capabilities and a major version for a deliberate breaking change. Document how a user can migrate or return to the previous version. A documentation edit alone does not require a plugin version change.

## Preparing a release

1. Select the exact Git revision. Record the version and the files included in the proposed package. The optional pet and Buffer client are separate from the plugin.
2. Check both manifests, icon paths, skill inventory, references and third-party notices. Review the outgoing files for personal material.
3. Use the [release checklist](release-acceptance.md) to record the environment and observed results. Keep the previous source revision available for recovery.
4. Write release notes covering user-visible changes, compatibility, migration, known issues and rollback. Link only to published files.
5. Keep publication, local installation, website deployment and personal cloud updates separate. Each has its own destination and recovery steps.

For installation problems, start with [troubleshooting](troubleshooting.md). For a regression, include the last working revision and a minimal example in the report.
