---
name: git-and-github-workflow
description: "Inspect a Git checkout or perform requested branch, commit, pull request and recovery work."
---

# Git and GitHub workflow

1. Check the actual repository, branch, remote, base and uncommitted changes. Protect unrelated edits. Use explicit paths. Inspect the staged patch and outgoing commits for private material and scope.

2. For a CI failure, separate the observed failure from plausible causes. Offer a specific hypothesis and the log line or timing evidence that could distinguish it from alternatives. Avoid diagnosing from the final exit code. Keep analysis separate from a rerun.

3. Confirm the intended destination and authority before remote changes. Verify the resulting head. For divergence, release or recovery load only the matching detailed section. Avoid destructive history edits.

Use the [detailed procedure](workflow.md) for relevant constraints and exceptions. Preserve the [execution scope](../demir-bot/references/execution-scope.md).
