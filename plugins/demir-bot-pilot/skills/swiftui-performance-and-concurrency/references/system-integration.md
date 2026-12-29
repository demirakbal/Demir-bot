# System features and background work

## App Intents and Shortcuts

Use for a requested app action exposed to Siri, Shortcuts, widgets or another supported system surface. Inspect the real app/extension targets, supported OS/SDK and existing domain operation first. Reuse that operation and its access rules instead of duplicating business logic inside an intent. Consult the target-compatible [AppIntent contract](https://developer.apple.com/documentation/appintents/appintent) before choosing syntax, execution modes or discovery APIs; newer declarations are not automatically available in the project.

Describe one action: localized title/summary, required and optional parameters, stable entity IDs, resolution/disambiguation, allowed execution context and success/failure result. Resolve an entity against current account access; a donated ID or inferred parameter is not authorization. Handle deleted records, unavailable accounts, cancellation and duplicate invocation. Avoid retaining view instances or a full private model as shortcut parameters; apply the parent's actor/lifetime guidance to the actual operation.

Review authentication and locked-device behavior explicitly. Apple's [authenticationPolicy documentation](https://developer.apple.com/documentation/appintents/appintent/authenticationpolicy) identifies a permissive default, so sensitive operations need a deliberate supported policy plus domain authorization. Keep discovery metadata, suggested entities and returned dialogs free of unnecessary private content. Confirmation of a destructive or external effect must match the actual action; discovery alone grants no permission to execute it.

Acceptance example: “open this saved note” resolves a stable ID, checks access, handles a deleted note and produces the intended route without changing the note. A separate edit/send action requires its own operation contract. No-action case: an internal function rename does not add a discoverable shortcut. Report saved source separately from actual discovery, parameter resolution and device invocation; no app, shortcut, donation, build or device operation is created by maintaining this guidance.

Official documentation reviewed 16 October 2026. Actual implementation still requires the app, selected action and target settings.

## Widgets and Live Activities

Use for a requested widget or ongoing-activity surface. Establish the app/extension targets, supported OS/device families, SDK/deployment settings, existing data owner and user-visible freshness requirement. Consult version-appropriate [WidgetKit](https://developer.apple.com/documentation/widgetkit) and [ActivityKit](https://developer.apple.com/documentation/activitykit) documentation before choosing concrete APIs. Framework presence does not establish support on every target.

Keep the app's authoritative data separate from the extension's minimal display snapshot. Inspect actual target membership, shared-container configuration and access policy if sharing is required; never add an App Group entitlement or copy a complete private store by default. Define unavailable, signed-out, deleted-record and stale states, including what can appear while locked. Reuse the existing privacy, storage and concurrency owners.

For widgets, define placeholder, snapshot and timeline content, dates and relevant reload policy using the supported provider model. Apple's [reload guidance](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date/) describes system-managed budgets: requesting reload does not guarantee an exact refresh time. Avoid per-second polling or treating an extension as a persistent background service. Preserve a useful dated/stale display if a requested update is delayed.

For Live Activities, define immutable identity/attributes, changing content, ownership and start/update/end conditions. Reconcile active activities on relevant app entry; prevent duplicate starts, stale updates and continued display after the underlying task ends. Distinguish ending an activity from its display-dismissal policy. [Apple's lifecycle guidance](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities) separates app-driven changes from APNs updates; server/token/push capability requires its own actual service and authorization. A timeline refresh is not a Live Activity update.

Acceptance example: a selected delivery-tracking app maps one active order to its activity, defines stale content and terminal state, and describes the supported widget fallback. This is an illustrative contract, not an observed implementation. No-action case: changing an ordinary in-app label does not add an extension or entitlement. App code needs its real targets/settings; this roadmap change saves reusable guidance only. No build, preview, push, device launch, provisioning or runtime evidence is implied.

Official references reviewed 16 October 2026; exact API availability remains target-specific.

## App background tasks

Use for an explicitly requested app feature that must finish or refresh outside foreground execution. Inspect the actual target, permitted background capabilities, SDK/deployment settings, existing task owner and user expectation. This concerns the selected app; it does not enable Demir Bot monitoring, learning or autonomous maintenance.

Choose the mechanism from the real workload. Apple's [background strategy guide](https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app) distinguishes finishing foreground work, deferred refresh/processing and background transfers. A general asynchronous task does not grant background runtime. The system chooses execution timing for scheduled tasks; an earliest date is not an exact schedule or guaranteed launch. Consult current target-compatible documentation before adopting a newer continued-processing API or a specialist mode.

Define the operation's durable inputs, bounded work, cancellation, restart and commit points. Inspect identifier registration and relevant configuration together; requesting work with an unregistered/mismatched identifier is a different problem from delayed scheduling. Keep authentication, network/power requirements and unavailable protected data explicit. Reuse existing transport/storage owners instead of starting polling or a new persistent worker.

Install expiration/cancellation handling before starting owned work. Apple's [expiration contract](https://developer.apple.com/documentation/backgroundtasks/bgtask/expirationhandler) calls for prompt cancellation and cleanup. Coordinate completion and expiration so the terminal callback occurs once, unfinished work remains recoverable, and an expired task is not reported successful. Make repeated delivery idempotent where the operation needs it, avoid overlapping ownership and preserve partial progress without corrupting the current store. Cancellation of a local task may not cancel a remote mutation; reconcile its outcome.

Acceptance example: a selected app refreshes a bounded set of records, can expire during a fetch without overwriting newer content, and keeps a visible last-updated state if deferred. These are proposed acceptance conditions, not executed checks. No-action case: changing view formatting does not add a background mode or recurring job. Report source/configuration prepared separately from actual scheduling, device behavior and completion. No build, launch, scheduling request, account change or background service is authorized by this guidance maintenance.

Official references reviewed 16 October 2026. App implementation requires the actual feature/target; no runtime timing guarantee is made.

## App push notifications

Use for an explicitly requested app notification feature or supplied delivery failure. Establish the app/bundle target, environment, supported OS, current permission state, provider service and intended notification type. Keep local notification scheduling, visible remote notifications, background updates and ActivityKit pushes distinct. Reuse signing/provisioning, background-task and link-routing references only when the actual flow needs them.

Trace app → provider → APNs → app/display, naming the evidence available at each boundary. Apple's [registration guide](https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns) distinguishes capability configuration, registration success/failure, current device token and forwarding to a provider. Obtain the current token through supported registration rather than assuming a cached token remains valid. Treat device tokens as sensitive routing data; bind registration to the correct user/device/app/environment, handle logout/account changes and invalid-token responses, and keep tokens out of logs, examples and skill files.

Use [permission guidance](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications) for a contextual request and a useful denied/changed-permission state. Permission to show notifications differs from registration, provider authentication and user's consent for the particular message. Do not repeatedly prompt, invent an entitlement or alter a developer account while writing guidance.

For the selected provider, inspect its real payload/header contract and environment, authentication/secret owner, expiry, duplicate/coalescing semantics and documented errors. [Apple's server overview](https://developer.apple.com/documentation/usernotifications/setting-up-a-remote-notification-server) separates provider submission from delivery; an accepted request does not prove display or user action. Keep the payload minimal; resolve protected content after authorization. Validate notification action/deep-link inputs, handle foreground/cold entry and prevent duplicate side effects. Reconcile an uncertain send before retrying.

Acceptance example: a selected app handles permission denial, token replacement, stale target data and notification entry without revealing another account's record. A delivery investigation reports the last observed boundary, rather than declaring APNs broken from one missing banner. No-action case: editing a settings label does not send a sample push. These are source-review conditions, not executed checks. No token registration, key creation, notification send, provisioning, build or device operation is performed by this roadmap update. Actual feature delivery needs the chosen app/provider and authorized access.

Official references reviewed 16 October 2026; recheck the selected SDK/provider contract for actual implementation.
