# Platform and infrastructure choices

## Selective language and framework adapters

Use for an authorized implementation/review in an actual active stack. A list of frameworks is not a request to install or migrate to all of them. Select the target repository/component, user outcome, current source and relevant manifest/lockfile; record the actual runtime/compiler/framework version and deployment consumers. If target/version evidence is unavailable, return the precise missing dependency rather than inventing a pack's operational support.

### Discovery and ownership

| Stack family | Inspect the actual source/metadata | Main contract to preserve |
| --- | --- | --- |
| Go | go.mod/go.sum, package APIs, context/error paths | Cancellation, goroutine/resource ownership, error contract and module compatibility. |
| Rust | Cargo manifests/lock and relevant crate APIs | Ownership/lifetimes, error conversion, async cancellation and unsafe boundaries. |
| Java/Spring/JPA/Quarkus | Maven/Gradle manifests, runtime/framework config and entities/services | Transaction ownership, lazy/data access, validation, API/error shape and migrations. |
| Kotlin/Ktor/Exposed | Gradle manifests, coroutines/routes/data access | Structured task lifecycle, dispatcher/transaction boundaries and serialization. |
| C++ | Existing build metadata, compiler standard and source interfaces | RAII/lifetimes, ownership, ABI and error/resource behavior. |
| C#/F# | Solution/project manifests and actual .NET/framework targets | Async/cancellation/disposal, nullability, result/error and serialization contracts. |
| PHP/Laravel, Ruby/Rails, Perl | Existing dependency locks, runtime version and entrypoints | Request/job lifecycle, input validation, transaction/error handling and resource limits. |
| Python/Django/Celery | Actual interpreter/dependency metadata, settings/tasks and database schema | Request/job/transaction boundaries, idempotency, async/blocking work and retry ownership. |
| NestJS/Bun | Package/lock/runtime config and module boundaries | Actual runtime compatibility, injection/lifecycle, typed transport and cancellation. |
| Vue/Nuxt/Angular | Package locks, routing/render/state modules and supported targets | State ownership, server/client boundary, effects, accessible interactions and hydration. |
| Vite/Next tooling | Actual app/tool version, scripts and build/runtime separation | Environment exposure, module resolution, caching and server/client deployment assumptions. |

These rows locate evidence, not certify support for every version. Prefer the versioned official project documentation for changed APIs and actual repository conventions. Reuse backend/API, database, error/type, frontend and QA owners; do not copy generic architecture or testing rules into a new coordinator. The current Demir Bot tool source is Python/Markdown/configuration; no Go/Rust/Java/etc. application target was selected by this batch.

### Adapter delivery contract

For a selected stack, identify the trigger and relevant version, affected module/callers, actual input/output/failure contract, dependencies and compatibility constraint. Inspect known-good behavior and implement only the requested gap. Name resource/concurrency/error ownership, data validation, cancellation, migration and rollback where relevant. Provide a small source-grounded expected example and a no-action case; do not fill a framework tutorial merely to satisfy inventory.

A framework-specific reference should state the official source/version it used and which existing owner it extends. Installing compilers/packages, rewriting build systems, generating a sample app, running checks and deploying are separate operations. Keep secrets out of source/config examples. Missing runtime access limits proof; source implementation is not a compilation/device/integration pass.

Expected example: for a selected Django endpoint change, inspect its actual model/transaction and serializer contracts, make the scoped source change and describe compatibility; do not introduce Celery because it appears in this table. No-action case: revising a supplied email does not load any framework adapter. Additional concrete packs remain pending selected repository/version evidence.

## Workload-specific infrastructure selection

Use for a concrete project bottleneck or an explicitly requested infrastructure decision. Resolve the actual workload, consistency/latency/availability needs, current schema/API consumers, operational owner, environment and cost envelope from evidence. Compare the existing service and a simpler configuration first. A database/product list is not permission to provision systems or copy data.

| Candidate | Concrete reason to consider it | Contracts that need explicit ownership |
| --- | --- | --- |
| Redis/cache/coordination | A measured/requested cache, short-lived state or coordination need | Authoritative source, TTL/invalidation, eviction, durable fallback, atomicity, retries and failure behavior. A cache is not automatically a durable database or permission store. |
| MySQL/relational alternatives | Actual transactional/schema/compatibility requirement | Transaction/isolation behavior, indexes/query consumers, migrations, backup/restore and driver/runtime compatibility; reuse existing database handoff guidance. |
| ClickHouse/analytical stores | Actual analytical workload/data shape and ingestion/query needs | Ingest/idempotency, ordering/updates/deletion semantics, retention, schema evolution and result freshness; no assumption of relational transactional parity. |
| Kubernetes/orchestration | A justified deployment/operations need beyond current hosting | Workload/namespace identities, least-privilege access, configuration/secrets, resource/cost bounds, health signals, rollout/rollback and on-call ownership. |
| Hosting/environment tooling | A named application/runtime and actual unsupported requirement | Build versus runtime configuration, region/data destination, secrets, network/access, deploy identity, logs, backup and shutdown/rollback. |

Use official documentation for the actual product/version and preserve provider-specific semantics. Record a source-backed keep/adapt/add decision, real dependencies and what would change it; do not claim performance or availability from vendor promises. Benchmarking, load generation, credentials, data migration, cloud provisioning and spend remain separately authorized. A setup request must identify the actual project/account/region and allowed operations before writes.

For implementation in a selected project, use the existing backend/data/release owners for request/error contracts, secret handling, migration and recovery. A timeout may leave an operation uncertain; reconcile rather than blindly retrying destructive or chargeable actions. Do not import a second deployment framework by default or assume backup existence means recoverability.

Expected example, not an executed migration: a named repeated-read bottleneck may justify a bounded cache with an explicit invalidation source and uncached fallback; losing Redis does not lose the authoritative record. No-action case: a Markdown-only skill update does not provision a cluster or add a database. Current item has no selected workload/account target; reusable decision and delivery guidance is saved, actual infrastructure remains pending that evidence and authority.

## Target-specific mobile extension contract

Use for a named Android, React Native, Flutter, Compose Multiplatform or Apple app feature. Inspect actual repository targets/manifests/dependency locks and supported OS/device matrix first; framework presence does not prove native capability parity. Do not migrate a SwiftUI app or create a second app just to use this guide.

| Target | Establish before implementation | Preserve and return |
| --- | --- | --- |
| Android/native Compose | Actual app/modules, Android/plugin/Kotlin/dependency versions, lifecycle and permission requirements | State/lifecycle ownership, process death/restoration, navigation, persistence and cancellation; actual device/runtime evidence separately. |
| React Native | Actual framework/native module versions, platform targets and JS/native bridge ownership | Platform-specific permissions, async/event/subscription cleanup, error/cancellation and native fallback; no assumption every dependency works on both OSes. |
| Flutter | Actual SDK/platform targets, package versions and plugin support | Widget/state/disposal and async ownership, native plugin boundary, accessibility and fallback behavior. |
| Compose Multiplatform | Actual shared/platform source sets and supported toolchain/targets | Shared business/data contracts versus platform lifecycle/permissions/interop; no blanket Android/iOS parity claim. |
| SwiftUI/Apple | Actual Xcode/Swift/OS targets, app/extensions, persistence and concurrency settings | Reuse existing SwiftUI, navigation, persistence/migration, privacy and QA references; do not duplicate them here. |
| On-device models | Actual model license/artifact, OS/device support, preprocessing and task need | Availability/resource/privacy constraints and disclosed fallback; training, downloads and provider setup remain separate. |

For the selected feature, trace user action and data across UI/state, domain/data boundary and native platform APIs. Define supported input/output and error states, cancellation, background/foreground transitions, resource/session disposal, offline behavior and durable-state migration only where the real requirement needs them. Private data and permission prompts stay with the platform/account owner. Avoid storing tokens/raw personal data in sample logs or committing target credentials.

Select the existing stack's official versioned documentation for changed APIs. Implement only the actual target and necessary compatibility adapter; document unsupported platforms or missing native plugins rather than inventing behavior. Shared UI or a successful build on one platform is not evidence for every target. Testing/device launches/builds remain separately scoped; platform instructions do not trigger them.

Expected example, not a run: a selected cross-platform sensor feature declares each native permission and subscription lifecycle, handles unavailable sensors, and returns a disclosed unsupported state on an unimplemented target. No-action case: an existing SwiftUI navigation fix does not create Android/Flutter apps. No mobile app/target was selected by this item; reusable procedure is saved, project implementation and device proof remain pending.
