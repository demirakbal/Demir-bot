# Navigation and accessible interfaces

## SwiftUI navigation

Original roadmap item 005 guidance. Use for requested navigation changes or an identified route, restoration or deep-link problem. Reuse the parent skill's state, identity and task-lifetime guidance and [iOS architecture patterns](../../architecture-review/references/ios-architecture-patterns.md) for ownership decisions. This reference does not introduce a router framework or a separate specialist.

### Establish compatibility and the affected flow

Inspect the relevant navigation root, destination declarations, route/state owner and supplied symptom. Use [project navigation](project-setup.md#focused-ios-project-navigation) only when target or configuration ownership is unclear. Establish deployment targets, SDK/toolchain evidence and the navigation APIs actually used, including UIKit interoperability where present. Do not infer minimum OS support from the development machine or replace an existing navigation approach solely because newer APIs exist. Consult current official Apple documentation before prescribing version-sensitive APIs or availability fallbacks.

Without app source and target settings, save reusable guidance but do not invent a working route, specific migration or compilation result. Review one relevant path through entry, selection, destination and back/dismiss behavior rather than mapping every screen.

### Navigation state and routes

- Identify the source of truth for each stack, tab, split-view selection and modal presentation involved. Match ownership to the relevant feature or scene; do not accidentally share one navigation history across independent windows. A separate router object is optional, not a prerequisite.
- Follow project conventions for route values and destination registration. Prefer stable identifiers or small route values over retained view instances, live services or full mutable records. Resolve current data at the appropriate boundary and define behavior when it is missing or inaccessible.
- Keep push/pop, tab selection and modal presentation semantics distinct. Trace user-driven back navigation and dismissal as well as programmatic changes so the recorded state stays consistent with the displayed interface. Avoid multiple independent flags that can request contradictory destinations.
- Define whether a request appends, replaces, selects or returns to an existing route. Preserve drafts and navigation identity unless the requested behavior requires a reset. Do not use changing view IDs as a general cure for stale route state.
- Apply the parent skill's isolation and cancellation guidance to asynchronous route resolution. An older lookup must not overwrite a newer route request or mutate navigation after its owning scene/session has ended. Source review alone does not prove those behaviors.

### Restoration

Restore navigation only when required. Identify what should survive view recreation, scene recreation or application relaunch; these are different lifetimes. Reuse the project's existing storage and privacy conventions rather than adding persistence automatically.

Persist only a minimal, versioned representation of restorable routes and selections, where authorised. Do not serialize live objects, services, credentials or sensitive content into navigation state. Establish the intended scene and account scope without copying private identifiers into reports.

Decode and validate saved state before applying it. Check supported route versions, record existence and current access. Define a safe fallback for obsolete, corrupt, missing or inaccessible destinations: for example a supported ancestor or the app's normal starting screen. Do not claim a saved path guarantees that its destinations remain valid. Do not migrate or delete real stored data as part of a guidance review.

Define precedence when restoration competes with an explicit incoming link or a newer user action. Avoid applying a late restoration result over the user's current navigation. Describe the expected back stack and tab/modal state after restoration instead of merely saying that a screen opens.

### Incoming links

Treat URLs and external route payloads as untrusted input. Parse with supported URL components and the app's explicit route contract; validate allowed schemes/hosts, path shape, parameter types and identifiers. Reject malformed or unsupported routes without executing embedded actions. Keep sensitive query values out of logs and retained navigation state.

Separate parsing a link into a route intent from resolving data, checking access and changing navigation. A URL identifying a record does not grant permission to read it. Use existing authentication/authorization boundaries; preserve a pending intent only within the intended scope, then revalidate it before use. Do not open protected content merely because a link parsed successfully.

Specify behavior for cold and already-running entry, duplicate delivery, unresolved data, expired sessions and an unavailable destination. Choose the relevant scene/tab/stack using actual app requirements. Define safe failure and back/dismiss behavior, and prevent repeated delivery from stacking duplicate destinations or triggering repeated side effects.

App-level parsing and routing do not prove universal-link delivery. When required, identify associated-domain, entitlement, URL registration or server association dependencies from actual configuration. Missing domain access or platform delivery evidence remains explicit. Do not provision domains, change accounts, edit server configuration or launch a device merely to complete this guidance. Deeper domain-association work belongs to the separately scoped universal-links item.

### Universal-link association and delivery

For a requested universal-link feature, establish the actual app identifier, controlled domain/subdomains, supported target and exact URL patterns. Inspect the associated-domain entitlement and the corresponding server association source together. Apple's [associated-domain guide](https://developer.apple.com/documentation/xcode/supporting-associated-domains) requires matching app/site configuration and an HTTPS association file without redirects. Use its current schema for the real target; do not invent a team ID, deployment domain or broad wildcard. Each host and exclusion must reflect intended content ownership.

Reuse Incoming links above for parsing, current authorization, scene choice and duplicate handling. Keep domain association, OS delivery and app route resolution as separate evidence boundaries. A valid association file in source does not prove it is hosted, cached or accepted by a device; successful parsing does not prove OS delivery. Apple's [diagnostic note](https://developer.apple.com/documentation/technotes/tn3155-debugging-universal-links) explains context-sensitive browser behavior and CDN considerations. Use supplied evidence first; do not launch its diagnostic commands or change hosting/developer modes without applicable authority.

Define web fallback for an uninstalled app, excluded URL, unsupported content or unavailable association. Custom URL schemes need separate registration and trust analysis; do not treat them as ownership-verified universal links. Avoid automatic destructive actions, credentials in query strings, arbitrary redirects and forwarding an untrusted URL to privileged operations. Revalidate a pending route after sign-in/account change.

Acceptance example: the selected app and controlled host agree on one record path, the app validates its ID/access, and an unsupported path retains a useful web destination. Record cold/warm delivery and browser fallback as unverified until observed. No-action case: an in-app navigation change does not edit a server association file or domain entitlement. Actual hosting/account changes and device checks remain separate from source preparation. Official references reviewed 16 October 2026.

### Acceptance and delivery

Illustrative acceptance examples, not executable checks:

- **Trigger:** a supplied app must open a linked record in the correct tab after sign-in. **Expected action:** inspect the route owner and existing link/auth flow; validate the intent, resolve current access, apply it once to the intended scene and define the resulting back stack. Do not assume access or live link delivery from source alone.
- **Restoration case:** a saved destination names a deleted record. **Expected action:** specify a safe fallback while preserving valid navigation where appropriate; do not restore an unusable screen or overwrite a newer user choice.
- **No-action case:** a local view edit leaves existing routes, ownership and supported APIs unchanged. Do not introduce a router, persist history or migrate the navigation system.

Report saved guidance or authorised code changes separately from source observations and unverified behavior. App-specific work needs the actual project and target settings. No tests, fixtures, builds, previews, device launches, evaluations, benchmarks, delegation, installations, index refreshes or background activity are authorised by this reference. Keep the coordinator unchanged and reuse existing architecture/privacy guidance only for a concrete question.

## iOS accessibility review

Original roadmap item 014 guidance. Use for an explicitly requested iOS accessibility review or an accessibility issue in the authorised UI change. Reuse [frontend accessibility guidance](../../frontend-quality-and-accessibility/SKILL.md) for meaningful labels, preserved input, reachable actions, responsive layout and honest evidence. Apply native Apple semantics rather than translating DOM, ARIA or browser focus rules mechanically. Reuse [navigation](#swiftui-navigation) and [error handling](ios-error-handling.md) for their existing ownership contracts.

### Bound the review

Identify the named screen/task, relevant SwiftUI/UIKit source, supported deployment targets, component conventions and supplied accessibility evidence. Trace the requested user flow and its loading, empty, failure and presentation states where relevant. Do not expand a local fix into a whole-app audit or introduce another design system.

Source inspection can identify declarations and plausible barriers; screenshots show only a particular visual state. Neither proves the spoken output, traversal order, touch targets or interaction of the running app. Without a project, save reusable guidance and state that actual screen findings need source or supplied evidence. Consult current official Apple documentation before choosing version-sensitive modifiers or interoperability behavior.

### VoiceOver and semantics

Prefer native controls with appropriate actions and state. Inspect custom gestures and icon-only controls for an accessible purpose, value and operable action. Preserve visible wording in accessible names where practical. Avoid redundant labels that repeat traits already supplied by the control. Hints should explain a non-obvious outcome, not replace the name or repeat generic interaction instructions.

Review grouping deliberately: combining a row may improve comprehension but must not hide independently meaningful actions. Exclude purely decorative elements only; do not hide content or controls to reduce announcement clutter. Provide meaningful alternatives for images, charts and status indicators, and communicate selection, errors and progress without relying solely on colour or motion.

Inspect custom adjustable controls and gesture-only actions for equivalent accessible operations. Do not assume a tap gesture receives all native button semantics. Use [Apple's accessible controls guidance](https://developer.apple.com/documentation/swiftui/accessible-controls) for the selected platform/API. Actual VoiceOver discovery, wording and activation remain unverified until observed.

### Dynamic Type and layout

Review semantic text styles, custom-font scaling choices and layout constraints against the supported text-size range. Look for fixed heights, single-line truncation, clipping, overlapping elements and actions pushed outside reachable content. Consider long localised text, narrow layouts and accessibility sizes; preserve reading order when content reflows.

Do not solve clipping by globally disabling Dynamic Type, clamping accessibility sizes or shrinking essential text without a justified product requirement and usable alternative. Keep important labels and actions available, with appropriate wrapping or scrolling. Source can expose restrictive constraints but does not establish that every size fits. Apple's [accessibility testing guidance](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app) describes the runtime scenarios; reading it does not authorise running them.

### Focus and navigation

Distinguish text-input/keyboard focus from accessibility focus. [AccessibilityFocusState](https://developer.apple.com/documentation/swiftui/accessibilityfocusstate) is a platform mechanism for requesting or observing assistive-technology focus, not proof of successful placement. Check availability before recommending it.

Inspect expected focus after navigation, sheet presentation/dismissal, validation, deletion and asynchronous content changes. Identify a logical surviving target when the old one disappears. Prefer existing native behavior; request focus only when necessary, and avoid repeatedly stealing it during refresh. Preserve stable element identity and do not impose sort priority merely to conceal a poorly ordered layout.

Review keyboard dismissal, modal escape paths and meaningful status feedback without importing browser-specific trapping rules. Avoid duplicate or overly frequent announcements; retain entered data and a clear correction path after errors. Source findings should identify the intended transition and unresolved runtime behavior, including interaction with UIKit components where present.

### Contrast and motion

Inspect foreground/background choices, semantic colours, opacity, materials and state indicators across the supported appearances. Account for increased contrast, differentiation without colour and reduced transparency where relevant. A named semantic colour or screenshot alone does not prove adequate contrast in every state; do not invent a ratio or declare standards conformance without the appropriate evidence and scope.

Use [Apple's accessible appearance guidance](https://developer.apple.com/documentation/swiftui/accessible-appearance) for native preferences. Inspect animation ownership and how the interface responds to [Reduce Motion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion). Provide a less motion-intensive presentation while preserving the same information and available actions. Avoid animation as the only feedback, unnecessary large movement and uncontrolled flashing/autoplay. Do not claim motion preferences work merely because a preference is read somewhere in source.

### Findings and acceptance

For each material finding, identify the affected user action, source locator or supplied evidence, likely barrier, smallest authorised correction and what still needs runtime observation. Label conclusions as source-supported, inferred risk or observed behavior with its specific device/OS/settings evidence. Do not present a source review as an Accessibility Inspector run, full accessibility audit or certification; even a separately authorised automated scan would not establish complete accessibility.

Illustrative acceptance examples, not executable checks:

- **VoiceOver:** supplied source uses an unlabeled custom icon gesture for an essential action. Identify the missing semantic/action support and a suitable native correction; do not claim the corrected announcement was heard.
- **Dynamic Type:** source fixes a multi-line form row to a small height. Identify the clipping risk and propose adaptive layout while retaining accessible text sizes; runtime fit remains unverified.
- **Focus/motion:** a sheet closes after an animated save. Trace the intended focus destination and reduced-motion branch without launching the app or assuming the modifier works on every target.
- **No-action case:** an unrelated model-only edit changes no accessibility behavior. Do not initiate a UI audit or add decorative accessibility modifiers.

Source basis: official Apple resources linked above, consulted 27 September 2026; original guidance reusing the bundled frontend specialist. No code examples or checks imported.

Report saved guidance separately from unverified project behavior. This scope authorises no app/simulator/device launches, accessibility setting changes, screenshots, inspectors, scans, checks/fixtures, tests, builds, evaluations, benchmarks, delegation, commits, installations, package operations, index refreshes, cache deletion or background activity. Preserve private data, account/container restrictions and the deferrals for cloud sync, university RAG and training; leave the installed plugin unchanged.

## iOS localisation

Original roadmap item 015 guidance. Use for requested localisation work or a demonstrated issue with translated text, plural selection, locale formatting or right-to-left layout. Reuse [project navigation](project-setup.md#focused-ios-project-navigation) and [Swift package management](project-setup.md#swift-package-management) for resource ownership, [iOS accessibility](#ios-accessibility-review) for reflow and meaningful labels, and [error handling](ios-error-handling.md) for user messages. Do not create a translation service or audit unrelated screens.

### Establish the localisation contract

Inspect relevant source, localisation resources and project settings as text. Identify source language, approved target languages/regions, supported toolchain/deployment targets, owning target/bundle and existing key/table conventions. Distinguish display language from region, calendar, time zone, currency and measurement preferences; one language does not imply one regional format.

Use supplied approved translations and terminology. If absent, implement authorised localisation structure without presenting invented translations as approved. Any requested translation draft stays labelled for review. Do not silently replace reviewed wording, mark drafts approved or send strings/private content to external translation providers. Missing source, target settings or approved wording remains explicit rather than blocking unrelated reusable guidance.

### String catalogs and text ownership

Follow the project's existing resource format. Apple's [plural localisation guidance](https://developer.apple.com/documentation/xcode/localizing-strings-that-contain-plurals) recommends string catalogs for Xcode 15 and later and describes strings/stringsdict for earlier tooling. Distinguish authoring-tool support from availability of the runtime APIs used by the app. Do not automatically migrate legacy resources or prescribe newly introduced generated symbols without checking compatibility.

Trace each affected string from its source call to the correct table/catalog and bundle. A literal, runtime String, key and verbatim user content can take different paths through localisation APIs; inspect the actual initializer rather than assuming all visible text is extracted. Preserve user-entered content and technical identifiers as data unless translation is expressly intended.

Keep complete localisable phrases with contextual comments and meaningful interpolation, instead of concatenating translated fragments in an English word order. Preserve placeholder identity, type, formatting intent and translator ability to reorder content. Separate keys when identical source words have different meanings. Include affected accessibility labels, hints and error messages without duplicating unnecessarily the native control's spoken semantics.

Preserve unrelated entries, developer comments, review state and existing translations. A stale/unreferenced marker alone does not authorise deletion. Missing language variants need an explicit fallback/pending status, not a claim of complete translation. Apple's [string catalog guidance](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) describes extraction and variants; its build instructions do not authorise building, exporting or regenerating catalogs in this task.

### Plurals and variable content

Use the selected resource system's language-specific plural variants for count-bearing messages. Do not implement pluralisation as count equals one versus everything else for all languages. Preserve the numeric input needed for plural selection instead of supplying only a preformatted string.

Review the required categories and placeholders for each approved language, including messages with more than one count. Do not fabricate grammatical forms or treat copying the source language into every category as approved localisation. Optional variants should reflect the actual message contract; preserve meaningful empty/zero states without assuming every language uses the same grammatical category.

### Dates, numbers, currencies and units

Use supported Foundation format styles/formatters for user-facing dates, numbers, percentages, currencies, lists and measurements, following [Apple's formatting guidance](https://developer.apple.com/documentation/xcode/preparing-dates-numbers-with-formatters/). Keep underlying values typed; do not build display formats with manual separator substitution or parse a localised display string as a stable storage/wire format.

Preserve the operation's semantic currency, unit, calendar and time-zone requirements separately from presentation preferences. Locale formatting does not convert money between currencies or determine the event's intended time zone. Do not change amounts, precision or business rounding rules as an incidental localisation fix. Distinguish numeric-input parsing from display formatting and report unsupported/ambiguous input through existing error handling.

Trace explicit locale overrides and any cached formatting state only where relevant. Do not force one locale globally to repair a single fixed-format protocol field. Keep storage/network representations governed by their own contracts. Current source can establish selected formatting APIs; actual rendered output remains unverified without authorised observations.

### Right-to-left layout and text expansion

Use semantic leading/trailing alignment and platform layout conventions where appropriate. Apple's [LayoutDirection documentation](https://developer.apple.com/documentation/swiftui/layoutdirection) describes SwiftUI's direction support; inspect custom coordinates, offsets and gestures instead of blindly reversing arrays or applying a whole-screen transform.

Distinguish directional navigation artwork from logos, media, charts and content whose direction carries another meaning. Do not mirror every image. Review mixed-direction text such as names alongside numbers or identifiers using platform-supported text behavior, without altering the stored user content or inserting arbitrary direction characters as a blanket fix.

Account for longer translated phrases, wrapping and Dynamic Type while preserving reachable actions and logical reading order. Inspect truncation and fixed-size constraints; do not solve expansion by globally reducing font size or removing accessibility support. Language, locale and layout-direction settings are related but distinct; a changed locale in a preview declaration is not proof of a functioning RTL layout. Do not run previews or change device settings under this scope.

### Acceptance and delivery

Illustrative acceptance examples, not executable checks:

- **Plural:** source concatenates a count with an English noun. Replace that approach within authorised code scope with the existing resource system's complete message and approved plural variants; leave missing translations explicitly pending.
- **Formatting:** an amount uses a hard-coded separator and currency symbol. Identify the actual currency and numeric contract, then propose compatible locale-aware display without changing its value.
- **RTL:** a custom row hard-codes left/right spacing and a directional arrow. Review semantic alignment and the arrow's purpose; do not mirror unrelated artwork or claim visual success from source alone.
- **No-action case:** an internal machine identifier is deliberately nonlocalised and no user-facing change is requested. Preserve it; do not translate protocol keys or migrate catalogs for novelty.

Report source edits/saved guidance, approved versus pending language content and unverified linguistic/rendered behavior separately. A source review is not native-language approval or device-tested localisation. No additional report, catalog export or check suite is implied.

Source basis: official Apple resources linked above, consulted 27 September 2026. Original guidance; no translations or implementation code imported. App-specific work requires actual source/settings and approved translations.

Preserve instruction-only restrictions: no apps, simulators, previews, settings changes, checks/fixtures, tests, builds, evaluations, benchmarks, delegation, commits, installations, package operations, index refreshes, cache deletion or background activity. Do not access accounts, alter containers, enable sync or open/copy/migrate real databases. Leave private data, installed plugin, cloud skill sync, university RAG and training unchanged.
