# Installation and maintenance

## Read-only installation doctor

Use for a requested scoped local source/cache inspection, not on every task or after each edit. `tools/installation_doctor.py` accepts an explicit absolute `--source` plugin directory and optional absolute `--installed` directory. It reads regular source files, compares filename/content hashes, reports local manifest name/version and portable identity agreement, skill/metadata presence and a source snapshot. Missing/extra/changed files are distinct. It never calls Codex, QMD, a shell, credential helper, package manager or provider, and never writes, repairs, installs or indexes anything.

A file comparison does not certify the host schema, all links/routes, semantic instruction correctness, installation registration or effective discovery. Those require their actual evidence. Metadata presence cannot establish activation. Optional-tool availability/authentication and behavior stay uninspected/unverified; the doctor does not probe accounts or read a private profile. Reuse existing structural checks only under separate execution authority, rather than pretending this narrow tool replaces them.

Limits: at most 2,000 files, 6,000 visited entries, 2 MiB per file and 20 MiB total. It rejects encountered symlinks/nonregular entries and malformed/duplicate-key JSON, emitting a sanitized error with exit 2 and no partial success report. A valid inspection returns exit 0 even when differences are found: inspect the explicit difference/state fields. These are trusted, stable, explicitly selected plugin trees; this is not a hostile-filesystem sandbox or race-proof reader. Ancestor aliases and concurrent replacements are outside its guarantee. Filenames/hashes can be sensitive: select only portable source/cache roots and keep the output private unless sharing is authorized.

An optional `--qmd-evidence` file may contain exactly `collection`, `source_snapshot`, `indexed_at` (timezone-bearing ISO date) and `documents` (integer count). It compares the supplied source snapshot only; live index state and collection scope coverage always remain unverified. Do not invent a matching snapshot or call that supplied record a fresh QMD query. The snapshot algorithm is SHA-256 of compact sorted JSON mapping package-relative file names to SHA-256 values, matching the local structural inventory convention. A collection can intentionally exclude some source; a package hash mismatch alone does not identify which indexed entries are stale.

Acceptance example: selected source/cache bytes differ, so the report names changed files and suggests the supported refresh as a separate operation. A missing cache leaves installed state not provided; it must not report a successful install. No-action case: reading a skill needs no doctor run. Recovery is a reviewable proposal: identify canonical source/registration, preserve unrelated work, then perform only an authorized supported refresh/repair. Never edit installed caches, reconnect accounts or silently rebuild an index.

## On-demand local status dashboard

Use for an explicitly requested read-only view of the local plugin catalogue and approved provider-evidence summaries. It is optional tooling, not a service, discovery probe or permission engine. The stdlib-only implementation is `tools/status_dashboard.py` relative to this skill. Running it is an explicit program operation; authoring/installing the file does not launch it.

### Inputs and operation

For a separately requested monitoring workflow, use [item 064's maintenance contract](capability-maintenance.md#bounded-maintenance-and-monitoring--item-064). This dashboard only renders a snapshot; scheduling, baseline comparison, notifications, repair permissions and disable controls belong to that contract and a real supported host runtime.

Pass `--plugin-root` as the actual approved plugin source or installed package. The tool reads its portable manifest and the immediate regular `skills/*/SKILL.md` paths only. It displays definition names/version/count, not profile contents or source paths. It makes no network request and reads no account/configuration/environment secrets. Skill entries and manifests using symlinks are excluded/rejected; the selected root itself is resolved to its actual location.

Optional `--evidence` is a bounded regular JSON file containing only approved non-private summaries. Schema: one `providers` array; each entry has exactly `name`, `installed`, `available`, `authenticated`, `operation`, `approval`, `observed_at`. Names are short service identifiers, never people/email/token values. Installation/access states are `unknown`, `yes`, `no`; operation is `unknown`, `unverified`, `observed`, `failed`; approval is `unknown`, `not-required`, `pending`, `recorded`, `expired`. Timestamps require a timezone or null. Duplicate names, unsupported fields/states, oversize input and materially future timestamps are rejected without printing raw data. The caller must approve the summary's content; label validation is not a universal secret classifier.

Without supplied evidence, access/approval remain unknown. `--stale-days` controls an explicit display window (default 30); recent recording is not fresh authentication or current action authority. Stale facts stay visibly stale. The output is standalone HTML on stdout with no remote assets, scripts, forms, active controls or action tokens. Open/save it only to the user's requested private destination; do not publish it by implication. A dashboard status cannot authorize an operation.

An explicitly requested run can use Python 3 with this script, `--plugin-root` and optionally the approved evidence file; redirect stdout to the user's chosen HTML output. No dependencies, browser launch, account connection, index, watcher or package install is required. Input errors return exit 2; success returns 0. Stop at failure and correct the named input boundary rather than broadening source access or retrying indefinitely.

Expected example, not an observed run: a source-only snapshot lists the included skills and displays provider access as unknown. Supplied old Gmail evidence stays stale and does not become permission to send mail. No-action case: an ordinary email draft does not render or refresh the dashboard. Source saved; execution and visual behavior remain unverified until a scoped run/review is authorized.

## Local maintenance and optional cloud synchronization

Resolve the actual installed skill packages and the active private profile via profile-loading.md. Use private local-setup.md for environment-specific working roots, QMD commands, backup location and any confirmed cloud identities. Do not assume Desktop downloads, a fixed home directory, a binary or cloud account exists.

After an authorized edit preserve the affected package's references/metadata, inspect the saved changes and keep scoped private rollback copies. Apply the QMD authorization rule below before any indexing; source maintenance does not imply an installed-cache refresh or cloud synchronization.

### QMD refresh authorization

This is the canonical QMD-refresh permission rule for skill maintenance, corrections, rollback and related freshness guidance. Editing a skill alone does not authorize indexing. Refresh only when the user has explicitly authorized that QMD operation and collection scope for the current task. Reuse explicit authorization already provided in the task; do not ask again while it remains applicable. A later prohibition or deferral takes precedence. Without applicable authorization, leave refresh pending and report that state without executing commands or turning it into a mandatory approval request.

When authorized and available, use the existing configured commands for only the affected keyword/semantic entries in the authorized collection. Never expand indexed folders or include private profile data, credentials, messages, coursework or rollback copies merely because a reference points to them. Distinguish indexing from testing/retrieval evaluation; authorization for either does not imply the other. If access, configuration or scoped-update support is unavailable, report the specific dependency and leave refresh pending; do not install tools or silently broaden to a full rebuild.

### Optional cloud synchronization

Honor the active user's cloud deferral before any access attempt. When synchronization is explicitly active and supported, read the EXISTING cloud skill, reconcile independent edits, preserve identity/ownership/sharing, save and read back the affected content. An upload attempt is not verified synchronization. Do not create duplicates, widen access, publish or grant permissions. If unsupported, report pending; create an export only when requested. Private profiles, account/runtime history, credentials and rollback copies are never included automatically. No watcher or background retry.
