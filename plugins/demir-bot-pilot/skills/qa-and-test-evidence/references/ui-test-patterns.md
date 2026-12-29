# Interface and snapshot tests

## UI test patterns

Original roadmap item 021 guidance. Use for explicitly requested iOS UI-testing instruction work, a focused review of supplied UI-test evidence or separately authorised UI-test implementation. Reuse [XCTest patterns](swift-testing-patterns.md#xctest-patterns) for assertions, async completion and cleanup, and the [SwiftUI accessibility guidance](../../swiftui-performance-and-concurrency/references/interface.md#ios-accessibility-review) for accessibility semantics. Do not introduce a new framework or broad UI campaign.

### Establish the project and scope

For project work, identify the named app, actual Xcode/Swift/SDK versions, deployment targets, UI-test target/scheme, required user journey and supplied source or failure evidence. Follow existing project conventions and verify version-sensitive APIs against official documentation. Reuse the [project navigation reference](../../swiftui-performance-and-concurrency/references/project-setup.md#focused-ios-project-navigation) rather than loading a full repository map.

Instruction maintenance authorises prose only, not test suites, fixtures, checks, builds or app/simulator launches. Without project evidence, save reusable guidance and state which project decisions remain unknown; do not invent a target, runner, device or successful result.

### Stable identifiers and meaningful queries

Prefer explicit accessibility identifiers that describe a control's stable role within a feature, independent of translated display text, layout position and transient content. Follow existing naming conventions. For repeated rows, use synthetic stable record identity and scope queries to the relevant container; avoid private names, account identifiers or secrets in identifiers and diagnostics.

Keep identifiers separate from user-facing accessibility labels, values and hints. Do not change VoiceOver grouping or add misleading spoken labels solely to make a selector convenient. SwiftUI source modifiers do not prove the runtime accessibility tree exposes the expected element; grouping, containers and platform versions may affect exposure.

Resolve ambiguity deliberately. Avoid using first-match selection, row indexes or screen coordinates to hide duplicate identifiers or unstable ordering. Require uniqueness within the intended scope, or explain the requirement that makes a positional query meaningful. If supplied evidence shows a missing element, distinguish incorrect query scope, screen state, accessibility exposure and availability before proposing a fix. A reliable selector is not evidence of an accessible experience.

### Observable asynchronous states

Describe the journey as initial state, user action and required outcome, including loading, empty, success and recoverable failure states where relevant. Use bounded waits for the observable condition that permits the next step. Check timeout results; do not silently skip an action/assertion when waiting fails, retry until a failure disappears or use arbitrary sleeps as synchronization.

Apple's [XCUIElement documentation](https://developer.apple.com/documentation/xcuiautomation/xcuielement) distinguishes existence, hittability and property-based waits. Existence alone does not establish readiness for interaction or completion of the user's operation. Choose supported waits for the relevant state; a hidden spinner does not establish that saving succeeded. Preserve a meaningful final assertion derived from the requirement, not merely absence of an error.

After navigation or replacement of a screen, query the current intended element rather than assuming an old match still represents it. Bound any scrolling or recovery strategy and retain diagnostic failures. Handle expected system alerts explicitly within the authorised scenario; do not add blanket permission acceptance or interruption suppression. Do not capture private screenshots, element dumps or logs merely to enrich a report.

### Process and data isolation

Treat the UI-test runner and app as separate processes. Test-runner dependency substitution does not automatically replace an app service. Reuse existing app injection boundaries and controlled launch configuration only when app/test implementation is separately authorised. Document which configuration the app actually consumes; arbitrary arguments do not create an isolation mechanism.

Apple's [launchArguments](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/launcharguments) take effect on a subsequent launch when changed during a session. Set any authorised scenario configuration before the intended launch. Keep configuration synthetic and free of credentials; never introduce a production authentication bypass or a destructive reset switch as a default testing convenience.

A fresh app process does not guarantee fresh persistent data, Keychain contents, permissions, account state or remote data. Name those dependencies and distinguish isolated substitutes from genuine integration coverage. For separately authorised implementation, keep resources owned by each scenario, avoid reliance on execution order, and account for parallel runners sharing backend or device state. Scope cleanup to owned synthetic resources and account for partial setup; never reset user data, accounts or device contents to obtain a clean test.

Prefer controlled responses through existing seams for timing and failure scenarios. Do not perform purchases, send messages, change accounts or contact live services implicitly. If a required isolation seam, project or access is missing, explain the dependency and stop the affected operational work; do not fabricate coverage.

### Acceptance examples and evidence boundaries

These are instruction examples, not executable checks or fixtures:

- Trigger: a supplied review shows a button selected by translated text and a fixed delay. Expected action: propose a stable scoped identifier and a bounded wait for the required UI state, followed by the actual outcome assertion. No-action case: no app source or runtime tree is supplied; do not claim the selector works or launch the app to discover it.
- Trigger: supplied failures suggest one scenario inherits another's saved state. Expected action: trace process, persistent-state and dependency ownership and propose a narrowly scoped synthetic isolation boundary. No-action case: only real user storage is available; do not open, copy, reset or migrate it.
- Trigger: instruction-only roadmap maintenance. Expected action: save this guidance and its owner links. No-action case: do not create test code or fixtures, run checks, install tools or expand into a broad UI campaign.

Report saved guidance separately from supplied/observed evidence and unverified project behaviour. Source review does not demonstrate selector stability, wait reliability, cleanup, accessibility quality or passing UI tests. Keep installed-cache and QMD refreshes, cloud synchronization, university RAG, training and background automation inactive; no delegation, commits, publication or provider installation is implied.

### Source basis

Original synthesis for the existing QA and SwiftUI routes, reusing roadmap items 014 and 019. Official Apple XCUIElement and launchArguments documentation consulted on 27 September 2026; API choices still require the actual project's toolchain and deployment compatibility. No runtime validation performed.

## Snapshot-testing guidance

Original roadmap item 022 guidance. Use for instruction maintenance or a requested visual-regression review tied to a concrete risk, such as clipped translated text, a missing validation message or unintended layout changes at supported text sizes. For project implementation, identify the actual risk before proposing snapshots. Do not add a broad screenshot campaign merely because a screen exists.

Reuse [UI test patterns](ui-test-patterns.md) for observable screen states and isolation, [XCTest patterns](swift-testing-patterns.md#xctest-patterns) for meaningful assertions and ownership, and the SwiftUI specialist's [accessibility](../../swiftui-performance-and-concurrency/references/interface.md#ios-accessibility-review) and [localization](../../swiftui-performance-and-concurrency/references/interface.md#ios-localisation) guidance. Keep this capability in the existing QA and SwiftUI routes; no additional specialist or framework is required by this reference.

### Establish the risk and comparison boundary

For project work, require a named project, actual Xcode/Swift/SDK versions, deployment support, relevant source/design requirements, existing snapshot tooling and operation-specific access. Identify the component or screen, state, expected visual contract and regression a comparison should expose. Use existing tooling and conventions if suitable; do not install a provider, change CI or invent compatibility. Consult the actual tool's official documentation before prescribing version-sensitive capture or comparison options.

Choose the smallest useful set of states and rendering environments based on risk. Explain whether a component render or full-screen capture covers the requirement; an isolated component does not establish navigation, keyboard, safe-area or integration behavior. Prefer semantic assertions for logic and data correctness when images add no meaningful confidence. Do not migrate frameworks merely for snapshot support.

No named app, toolchain or visual evidence is supplied by this roadmap instruction. Saving reusable guidance is complete work in this scope; app-specific configuration and results remain unknown. This instruction-only request does not authorise test files, fixtures, checks, baseline images, capture scripts, builds, app launches or execution.

### Control and record rendering conditions

Describe the comparison environment alongside any separately authorised baseline: source revision, renderer/tool version, device model or simulator configuration, OS version, viewport and scale, orientation, safe-area treatment and capture boundary. Compare like with like; do not assume baselines transfer unchanged between OS or rendering engines.

Specify fonts and their availability, fallback behavior, Dynamic Type size, locale, calendar/time zone where relevant, layout direction, appearance, contrast and motion settings. Select supported variations that expose the named risk rather than multiplying every combination. Missing custom fonts or changed system typography may explain a difference but must not be dismissed without review.

Use owned synthetic content and controlled time, randomness, images and service responses when separately authorised. Reuse existing dependency seams. Settle the intended asynchronous state through observable completion; arbitrary sleeps or a vanished spinner do not prove readiness. Define how animation, transitions, caret/focus, scrolling, loading placeholders and remote assets affect the capture. Avoid disabling behavior that is itself the regression under review.

Control irrelevant status-bar or transient content only through supported project/tool mechanisms. Any crop or mask must be narrow, documented and outside the asserted contract; it must not conceal an error message, clipping or missing control. Do not open real user stores or capture private screens to obtain representative images. Screenshots and difference artifacts require the same privacy care as logs.

### Compare without hiding regressions

When supplied evidence exists, inspect expected, actual and difference images with their environment metadata. Classify the difference as a suspected product regression, intentional design change, environment mismatch or unresolved rendering variability. Separate observed image differences from inferred causes. A capture failure or missing baseline is not a passing comparison.

Use tolerances only when justified by the actual renderer and visual contract. Do not widen thresholds, mask more pixels, change the reference or retry until green to suppress an unexplained failure. Small pixel differences can still hide a meaningful glyph or contrast change; a numeric score alone does not establish acceptability. If conditions differ, retain the evidence and describe the controlled comparison needed, without running it automatically.

### Explicit baseline approval

Initial baseline creation and replacement are review decisions, not automatic consequences of a failing comparison. For any separately authorised baseline proposal, present the affected states, relevant environment, before/after/difference images where available, intended change and requirement or design basis. Name the approving person or established approval process. Approval to write test code or generate a candidate does not imply approval to accept that candidate as correct.

Keep candidate images separate from accepted references until explicit approval covers the exact affected baseline set. Preserve the prior baseline and rationale through the project's existing history process when authorised; do not overwrite references wholesale. A new OS/font/tool version may warrant a reviewed baseline change, but does not automatically justify it. Do not record all failures as new expected output or claim approval that was not supplied.

If approval is missing, report the proposed change and pending decision; do not promote the candidate. This guidance does not authorise generating candidates, committing artifacts, uploading images or publishing anything.

### Acceptance examples and evidence limits

These are prose examples, not test suites, fixtures or executable checks:

- Trigger: supplied evidence shows truncation of a translated validation message at a supported large text size. Expected action: scope a visual comparison to that message and state, specifying locale, font, text size and device/OS conditions, while retaining semantic validation assertions. No-action case: no actual project/risk evidence is supplied; save guidance without inventing snapshots or running an app.
- Trigger: an OS update changes text rendering in supplied differences. Expected action: identify environment mismatch, preserve the differences and propose a controlled review. No-action case: the change is unexplained or approval is absent; do not widen tolerances or replace accepted images.
- Trigger: a design change intentionally moves a control. Expected action: explain the affected baseline set and seek explicit approval for the concrete proposed images when image work is authorised. No-action case: permission covers instruction maintenance only; do not capture images or produce test code.

Report saved guidance, operations actually observed and unverified project behavior separately. A matching snapshot does not prove accessibility semantics, interaction, persistence or release readiness. Source review alone does not prove rendering stability or a passing visual comparison.

Keep installed caches and QMD indexes unchanged; no tests, builds, evaluations, benchmarks, delegation, provider installation, commits/push, spending, account changes or private-data modification is implied. Cloud synchronization, university RAG, training and background automation remain inactive.

### Source basis

Original instruction synthesis from roadmap item 022 and the existing QA, UI-testing, accessibility and localization references. No snapshot library/API compatibility, baseline approval or runtime behavior was verified by this guidance change.
