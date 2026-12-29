# Project structure and tooling

## Focused iOS project navigation

Original roadmap item 002 guidance. Reuse architecture-review's [repository onboarding](../../architecture-review/references/review-checklist.md#repository-onboarding) for general scope, source evidence and flow tracing. This reference adds iOS-specific navigation, not another architecture workflow or executable mapper.

### Trigger and boundaries

Use when the user asks how a named iOS project is organised or a requested change requires identifying its target, scheme, package, resource ownership or configuration. Start from the supplied project root and task. If no app source is available, state that a concrete map needs the project path or supplied project files; do not substitute this plugin's layout or search unrelated projects.

Inspect existing files only within the authorised scope. Do not invoke Xcode, resolve packages, evaluate manifests, run build scripts, regenerate projects, launch devices or create indexes merely to discover structure. No account access is required for local source orientation; unavailable dependencies or generated settings remain explicit gaps.

### Build the smallest useful map

1. **Project entry:** locate the relevant workspace/project or package manifest and existing project documentation. If configuration is generated, identify the maintained source and its relationship to generated files; do not edit generated output by default.
2. **Targets and schemes:** inspect relevant project declarations and available scheme files to connect the requested feature to its app, extension, framework or test target. Record the applicable scheme action and configuration when declared. Do not assume a scheme name identifies one target or that absent shared scheme files prove no scheme exists; local/generated schemes may be unavailable.
3. **Source ownership:** follow the target's source membership and app entry point to the affected view, model or service. Use declarations and applicable membership rules, not folder names alone. Treat missing generated sources or ambiguous membership as unresolved rather than guessing.
4. **Packages:** inspect relevant package declarations, product references and available resolution records. Distinguish a declared version range, a recorded resolved version and source actually available for inspection. Trace only products used by the affected target; do not fetch dependencies or load their entire source trees.
5. **Resources:** locate relevant asset catalogs, localisation files, data models and other resources. Identify the owning target/package and inclusion evidence where available. Distinguish a file's presence from inclusion in the intended bundle; retain uncertainty when generated rules or unavailable configuration control it.
6. **Configuration:** follow relevant project/target settings, configuration selections and xcconfig references. Locate Info.plist and entitlement configuration only as needed. Record declared deployment and Swift settings separately from the actual installed toolchain and effective build settings, which may be unknown. Do not print signing identifiers, secret values, private endpoints or local environment contents into the map.
7. **Useful flow:** connect the selected target to one task-relevant entry point and its source/resource/configuration dependencies. Stop at unsupported links. Reuse architecture-review for substantive boundary decisions; mapping alone does not authorise restructuring.

### Compact navigation reference and reuse

Keep the result in the conversation unless a persistent project reference was requested. Prefer an existing suitable map over creating another document. Include only rows needed for the user's next action:

| Concern | Relevant name/path and source locator | Relationship or next location | Evidence gap |
|---|---|---|---|
| Project, target and scheme | Actual inspected declarations | Selected task context | Unknown selection or generated settings |
| Source and package | Actual entry point/product | Affected view, model or service | Unavailable dependency or ambiguous membership |
| Resource and configuration | Actual resource owner/settings source | Inclusion or configuration relationship | Effective value or bundle inclusion unconfirmed |

These are output fields, not example project facts; omit irrelevant rows and use real locators. State inspected scope and important unknowns. A source map does not prove successful compilation, resource loading, signing or runtime execution.

Reuse the map during the task. Re-read only affected entries when project declarations, schemes, manifests, resolution records, resource membership or relevant configuration change, or when the requested scope moves elsewhere. Do not load the complete repository map every turn. Missing freshness evidence means a focused source re-read, not an automatic rebuild or indexing operation.

### Acceptance examples — illustrative, not executed checks

- **Trigger:** a user supplies an iOS repository and asks where to change a widget's shared image. **Expected action:** inspect the relevant app/extension declarations and resource configuration, then return source-backed locations for the affected target, image and any shared package, with unresolved inclusion clearly marked. Do not infer sharing from a similarly named folder.
- **No-action case:** a small edit already has a current, source-backed target and file location. Reuse that context and inspect the affected file; do not produce a new repository inventory.
- **Missing dependency:** the user requests a map without app source. State which project files are needed; do not fabricate target names, schemes, tool versions or a successful build.

This reference is saved instruction guidance. Application to a real project and its effectiveness remain unverified until observed within authorised scope.

## Swift package management

Original roadmap item 009 guidance. Use for a requested package change or a supplied dependency, resource or binary-target problem. Reuse [project navigation](#focused-ios-project-navigation) to identify the consuming target/product and [Xcode diagnostic classification](xcodebuild-error-taxonomy.md) to distinguish compiler/linker symptoms from resolution failures. Do not add a package-management framework or perform a broad dependency audit.

### Establish the dependency context

Inspect the relevant Package.swift, project package references, available Package.resolved and existing configuration/documentation as text. Identify the workspace/project/package that owns each record rather than assuming all resolution files belong to the same operation. Use supplied toolchain, SDK, destination and deployment evidence; keep unavailable settings explicit.

Separate the manifest's tools-version requirement, language settings, deployment declarations and the actual compiler used. Consult current official Swift/Apple documentation before prescribing version-dependent manifest syntax or compatibility rules. Reading a manifest does not authorise evaluating it, invoking package plugins or running tools to obtain a dependency graph.

Trace only the affected chain: `declared dependency -> product -> target consumer -> available resolution/source evidence`. Package identity, product name and imported module name need not be interchangeable. Do not diagnose a fetch failure merely because a compiler cannot import a module.

### Versions and resolution

- Record the declared requirement type and value, such as a version range, exact version, branch, revision or local path, from actual source. Compare it with the relevant recorded version/revision without assuming that a declaration is the currently used dependency.
- Distinguish declared constraints, a saved resolution record, locally available content and a successfully built integration. None alone establishes all the others. A missing lockfile is an evidence gap, not permission to create one or resolve dependencies.
- For a supplied conflict, trace direct and relevant transitive constraints using available records/source. Identify which requirement is incompatible and what remains unknown. Do not relax ranges, upgrade everything, remove a pin or select an arbitrary older version as a default remedy.
- Preserve existing lockfiles, local path overrides and unrelated pins. If a future dependency edit is authorised, keep it scoped and explain any expected resolution work separately. Do not hand-edit a resolved revision to simulate a successful resolver outcome or delete the file to force a fresh graph. Explain reproducibility trade-offs for moving branches and local paths without claiming a pin proves trust or availability.
- Existing resolution failures may reflect authentication, network access, missing versions, manifest/toolchain incompatibility or conflicting requirements. Classify supplied evidence and name missing access rather than trying credentials, mirrors, account changes or downloads.

### Package resources

Locate the target's resource declarations, relevant files and consuming code. Distinguish source presence, declared inclusion and observed runtime loading. Review processing/copying intent, exclusions, localisation and bundle lookup against the actual supported tooling; do not assume the app's main bundle owns package resources.

Trace the resource through the package target and exposed product to its consumer. Keep ownership at the appropriate boundary and avoid copying the resource into the app as an unexplained workaround. Case/path differences, naming collisions and generated resources are hypotheses to investigate with source evidence. If generated outputs are unavailable, identify the producing step without running it. Do not claim resources are bundled or load successfully without operational evidence.

### Binary targets and compatibility

Inspect the declared local artifact path or remote artifact reference and any recorded integrity metadata. Use only already available, authorised metadata/source; do not download, unpack or execute an unknown artifact merely to complete this review. Identify the supplier and relevant provenance evidence, leaving unavailable contents unknown.

For an available binary, inspect relevant metadata for platform/device-versus-simulator coverage, architecture and declared compatibility. A matching CPU architecture alone does not establish the correct platform variant or Swift/toolchain compatibility. Do not promise compatibility from a filename, change excluded architectures as a blanket fix or substitute an unverified binary. Consult current official documentation for the actual artifact format and toolchain before recommending a concrete change.

Preserve recorded integrity checks. A checksum can establish correspondence with an expected artifact when actually verified; it does not prove that the supplier or code is safe. Never replace a checksum just to bypass a mismatch. Distinguish declared metadata from independently observed verification, signing or successful linkage.

### Provenance and scoped decisions

For the affected dependency, inspect available evidence of source location, publisher, revision, licence/provenance and any executable plugins or build steps. Distinguish first-party claims from verified facts. A package declaration or trusted hosting domain is not a full supply-chain assessment. Flag material unknowns without inventing vulnerabilities, redistribution rights or permission to run scans.

Reuse architecture-review for an actual boundary/design question and existing security/privacy/release specialists only for their relevant requested scope. Keep private repository addresses, tokens, signing information and private source out of public outputs and the plugin package.

### Acceptance and reporting

Illustrative acceptance examples, not executable checks:

- **Version conflict:** supplied manifests and resolution evidence show incompatible requirements. Identify the conflicting constraints and smallest supported change to consider; preserve the lockfile and do not run resolution.
- **Missing resource:** package code looks in the app bundle while the supplied declarations place the resource in a package target. Explain the ownership/lookup mismatch and deployment-dependent correction; do not claim runtime loading has succeeded.
- **Binary mismatch:** supplied metadata identifies a device variant while the failure concerns a simulator build. Distinguish the platform mismatch from a generic missing-package error; do not download a replacement or disable architecture checks.
- **No-action case:** dependency declarations and available records fit the requested task with no demonstrated gap. Retain versions and wiring; do not update packages just because newer versions may exist.
- **Missing evidence:** no app manifest, resolution record or diagnostic is supplied. State which inputs a concrete investigation needs; do not invent a graph or compatibility result.

Report saved guidance or authorised source edits separately from inspected declarations, unresolved dependencies and unverified build/runtime behavior. This instruction-only scope permits no fetching, resolution, updating, resetting, cache deletion, manifest execution, tests, fixtures, builds, evaluations, benchmarks, delegation, commits, installations, index refreshes or background activity. Leave the installed plugin, private data, cloud sync, university RAG and training unchanged.

## Swift lint and formatting

Original roadmap item 023 guidance. Use for instruction maintenance, a requested review of supplied Swift lint/format diagnostics, or separately authorised scoped formatting work. Reuse [project navigation](#focused-ios-project-navigation) for relevant targets and configuration and [architecture review](../../architecture-review/SKILL.md) for actual boundaries and project conventions. Do not introduce another specialist, formatter or style policy by default.

### Establish configuration and authority

For project implementation, identify the named project, affected files, actual Swift/Xcode and tool versions, applicable repository instructions and operation-specific access. Inspect existing configuration and invocation definitions before proposing an operation. Distinguish SwiftLint, SwiftFormat and any other configured Swift formatter by their actual tool identity; similar names do not establish interchangeable configuration or flags.

Follow evidence to relevant configuration files, inherited/nested settings, include/exclude paths, language-version settings and existing package, script or CI integration. Record the working directory and explicit configuration selection where these affect scope. A configuration file's presence does not prove an invocation loads it. Preserve generated/vendor files and project exclusions. Do not read secrets or expand a focused inspection into a full repository inventory.

Use recorded version pins and supplied diagnostics rather than invoking binaries to discover versions in instruction-only work. Before prescribing version-sensitive rules, flags, precedence or autocorrection behavior, consult the identified tool version's official documentation. Do not install, update, resolve packages or fetch remote configuration to fill an evidence gap. If configuration depends on unavailable external material, name that dependency.

This roadmap request authorises prose only. It does not authorise lint/format execution, test suites, fixtures, checks, scripts, build phases, configuration changes or app launches. No named iOS project, tool versions or diagnostics are supplied here; save reusable guidance without inventing project settings or results.

### Interpret findings accurately

Separate formatting/style conventions from maintainability findings and suspected correctness issues. A style warning is not proof of a runtime defect; clean lint output is not proof of correct behavior, actor isolation, accessibility or successful compilation. If a rule identifies a plausible correctness concern, trace it through the actual source and requirements, reusing the SwiftUI specialist or architecture review rather than treating the rule name as a diagnosis.

For supplied diagnostics, record the rule, source location, effective configuration evidence and proposed remedy. Distinguish a source violation from unsupported syntax, configuration parsing, missing tooling or an environment/version mismatch. Preserve the original failure; do not disable a rule globally, blanket-suppress warnings or change thresholds merely to obtain a clean result. A justified local exception should have a narrow scope and reason under project conventions, and requires authority to edit that source/configuration.

Formatting is a source mutation even when a tool offers automatic correction. Review whether a proposed rule can affect expression structure, imports, directives, generated markers or behavior-sensitive code. Do not assume every correction is cosmetic or that formatter output establishes semantic equivalence.

### Keep any separately authorised operation narrow

Differentiate read-only diagnostic review, lint execution, formatter comparison mode, correction and source editing. Confirm the actual tool mode's effects before any authorised invocation; a command called lint or format is not necessarily non-mutating. Inspect relevant wrappers for additional actions. A request to review instructions does not authorise any of these executions.

When execution or formatting is explicitly requested, use the existing configuration and the smallest supported file scope matching that request. Do not format the whole repository to fix one file. If the tool cannot isolate the requested scope, state that limit before expanding it. Preserve unrelated edits, comments, license notices, generated files and private data. Do not combine opportunistic renames, architecture changes or concurrency migrations with style cleanup.

Keep formatting-only changes distinguishable from behavior changes so reviewers can assess each. Inspect the resulting affected diff when edits are authorised; unexpected changes require investigation, not wholesale acceptance or a reset that discards the user's work. A formatter conflict should be resolved from existing project policy and version/configuration evidence, not by repeatedly alternating tools.

Do not enable format-on-save, editor hooks, Git hooks, new CI gates or build plugins automatically. Existing hooks are configuration evidence, not permission to trigger them. Tool execution, fixes and reruns each remain within explicit scope; no automatic fix/rerun loop or additional tests/builds follows a formatting request.

### Acceptance examples and reporting

These are instruction examples, not executable checks or fixtures:

- Trigger: supplied diagnostics report a style violation in one Swift file. Expected action: identify the applicable configuration/version, explain the finding and propose a scoped remedy. No-action case: execution is not authorised; do not run lint or autocorrection.
- Trigger: an authorised formatting request concerns a small change in a project with existing configuration. Expected action: use the supported narrow scope and preserve unrelated work. No-action case: only repository-wide correction is available; do not silently expand the operation or enable a save hook.
- Trigger: tool output rejects syntax used by the project. Expected action: distinguish a suspected tool/version or configuration mismatch from a source defect, stating missing evidence. No-action case: versions are unknown; do not install a newer tool, rewrite valid source or claim compatibility.
- Trigger: instruction-only roadmap maintenance. Expected action: save this reference and its existing specialist route. No-action case: do not create checks, configuration, test code or automation.

Report saved guidance separately from supplied evidence, observed operations and unverified project behavior. For later authorised operations, state the actual scope, configuration/version evidence, changes and failures; never claim lint passed, formatting is stable or behavior is unchanged without appropriate evidence. Missing project/access dependencies do not prevent saving reusable instructions, but do prevent project-specific claims.

Keep installed caches and QMD indexes unchanged. No tests, builds, evaluations, benchmarks, delegation, commits/push, publication, provider installation, spending, account changes or private-data modification is implied. Cloud synchronization, university RAG, training and background automation remain inactive.

### Source basis

Original synthesis from roadmap item 023 and existing SwiftUI, project-navigation and architecture guidance. No tool-specific command, rule compatibility or project execution has been verified by this instruction change.
