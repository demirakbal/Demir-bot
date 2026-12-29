# Private profile boundary

Resolve an explicitly supplied profile directory first, then a configured DEMIR_BOT_PROFILE_DIR, otherwise `demir-bot-private` under the current CODEX_HOME (default `~/.codex`). These are path conventions; use the actual host/home, never another user's absolute path. Do not search other users' profiles or enumerate environment secrets. Explicit task instructions override saved preferences.

For cross-surface project/Space/Page context, use [Documentation Officer consistency checks](../../documentation-and-adrs/SKILL.md#documentation-officer-consistency-checks) for canonical-source ownership; do not assume shared visibility or migrate private context. Read preferences.md once when using the coordinator. Apply only the defaults that match the current task. Never treat a preference as permission. Then load only relevant files thereafter: facts.md for approved background, usual tasks, goals and restrictions when relevant, tones/<channel>.md for channel voice, projects.md for project context, capabilities.md for operation-specific evidence, local-setup.md for local commands and cloud deferrals. On updates write the canonical private file, not a copy in the skill. If absent or inaccessible, use current user context; do not infer Demir's identity, biography, accounts or tone for a different user, or create a profile without authorization.

The private profile is outside skill packages and their QMD collection. Never bundle it, follow its pointers into an export, index it, upload it or migrate it to cloud as part of plugin packaging. Keep local directories owner-only and files owner-readable/writable. This boundary is a storage convention, not encryption or enforced multi-user isolation. Backups and old indexes may still contain historical copies; do not claim removal from them without evidence.

The development source keeps all 30 skills as sibling directories under skills/. Resolve a bare bundled skill name to demir-bot-pilot:<skill-name> in the current catalogue, then locate that skill's SKILL.md and references. Do not select the standalone copy when using this pilot. Relative ../ sibling paths preserve the same layout after installation; references inside a reference document resolve from that document unless explicitly described as skill-root or skills-root paths. A missing bundled file is a package limitation, not permission to import another version. Inspect the installed package and source/cache equality after each supported refresh; source counts alone do not establish installation or session exposure. Automatic routing and behavioral quality require separate observed evidence.

Authorized future package edits target the local source plugin identified in the private capability record, not a generated plugin cache. Preserve rollback and use the supported local-plugin update/reinstall flow only when requested. Do not change standalone copies or export private data as an incidental part of a pilot update. Public redistribution and license compatibility require separate review.

For explicitly requested profile setup, start with [interactive setup](setup.md) and apply [private onboarding](#minimal-private-profile-onboarding) when saving. Its synthetic templates are optional and must never replace existing user data or create a profile without authorization.

## Minimal private-profile onboarding

Use only when the user requests profile setup or a specific persistent preference change. Follow [profile-loading.md](profile-loading.md) for directory resolution, precedence, selected-file loading and missing-profile fallback. Setup is optional: supplied task facts and provisional tone work without any profile. Do not create a profile, copy another user's facts or change a personal record merely because this template exists.

### Prepare the user's exact scope

Confirm the intended private directory from the existing loader convention or explicit user destination. Keep it outside the plugin, repository, QMD collection and cloud exports. Use owner-only directory/file permissions on the supported local filesystem; do not promise encryption or isolation from the host/account. Inspect an existing target before writing and merge only approved fields; never replace a profile with this template. Ordinary source installation is separate from private-profile creation.

Start with only the requested `preferences.md`; create other files only when actual approved information needs an owner. Do not require a name, employer, contact address, biography, API key or complete task history. The synthetic formats below are examples, not approved facts or defaults for another user.

```markdown
# Preferences
- Approved preference: <exact requested behavior>
- Scope: <project/channel/personal and relevant exceptions>
- Decision: <date or non-sensitive approval reference>
```

For explicitly requested project-location setup, keep the parent root and Git checkout distinct in `local-setup.md`:

```markdown
# Local setup
- Project root: <approved absolute parent directory>
- Git checkout: <approved absolute repository directory>
- Plugin development source: <approved plugin source directory>
- Roadmap source: <approved canonical roadmap directory/file>
- Deferred operations: <only the user's actual deferrals>
```

Do not fill placeholders from a guessed home directory, another user's installation or a filename. A directory's existence does not establish it is the canonical source; use the actual user's decision and inspect the selected path when relevant. Personal claims belong in `facts.md` only when approved for reuse; channel examples belong in the relevant tone file. Projects/capabilities remain selected scoped pointers/evidence, not a duplicate transcript or secret store.

### Correct, withdraw and recover

Reuse capability-maintenance.md's canonical inspect/revise/forget/rollback contract. Preserve a private scoped pre-edit version for authorized ordinary changes where permitted, without copying unrelated facts. A request to erase a rule must not create a new backup containing it by default. Keep backup locators/retention in their existing private owner. Source rollback, installed-cache refresh, index removal and cloud deletion are different operations with separate evidence.

Acceptance example: a user approves one project-specific brevity preference; save that rule at its private owner without inventing a biography or overwriting email tone. Missing/inaccessible profiles fall back to current supplied facts and report material gaps. No-action case: plugin installation or a one-time response correction does not silently create a persistent profile.

## Personal context: compatibility entrypoint

Resolve profile-loading.md. Read private projects.md only for relevant university/project context, facts.md for approved claims and restrictions, and the relevant tones file for writing. Historical project notes are not current public biography. Do not export this private context with skills.

## Capability evidence: private canonical record

Resolve profile-loading.md, then read only relevant sections of private capabilities.md. Update that file with scoped evidence from authorized work; no global discovery or tests merely to populate it. Do not append personal account IDs, paths or operation history to this portable entrypoint. Missing profile means status unknown, not installed/authenticated by default. Follow capability-maintenance.md for the evidence model. Native surface routing and optional role definitions are documented in plugin-routes.md and agent-profiles.md; those source instructions are not installation/authentication or runtime evidence. Keep roadmap dispositions separate from completed capability claims, and update only the implicated private operation record when its write is actually authorized.
