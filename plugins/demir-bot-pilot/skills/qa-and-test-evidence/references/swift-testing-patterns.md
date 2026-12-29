# Testing Swift code

## Swift Testing patterns

Original roadmap item 020 guidance. Use for explicit Swift Testing instruction work or authorised work in a project that supports it. Reuse [XCTest patterns](#xctest-patterns) for requirement-derived assertions, isolated synthetic state, cleanup ownership and honest evidence; translate concepts rather than copying XCTest lifecycle APIs into another framework. Reuse the [SwiftUI specialist](../../swiftui-performance-and-concurrency/SKILL.md) for actual actor isolation and task lifetime.

### Establish compatibility and value

Inspect the existing test target, imports, toolchain, deployment settings and relevant test conventions as source. Distinguish installed compiler support from the project's actual runner/discovery and CI configuration. Do not invoke builds or runner discovery merely to establish support. If evidence is missing, name it and keep the implementation recommendation provisional.

Preserve working XCTest coverage. Choose Swift Testing for a concrete benefit in the requested scope, not novelty. Consult Apple's current [migration guidance](https://developer.apple.com/documentation/testing/migratingfromxctest) before mixing assertions, lifecycle assumptions or interoperability features; their availability is toolchain-dependent. Do not imply that translating macros preserves fixture lifecycle, scheduling or test discovery. Retain existing framework-specific UI/performance workflows unless replacement is separately requested and supported.

### Parameterisation

Use [parameterised tests](https://developer.apple.com/documentation/testing/parameterizedtesting) when several inputs exercise the same behavioral contract. Each case needs a meaningful input and independently derived expected outcome; avoid a loop that conceals which case failed. Keep distinct behaviors separate when one parameterised function would require unrelated branches.

Decide whether multiple collections represent every combination or intentionally paired inputs. Check the actual API's combination semantics before choosing the argument representation; do not accidentally multiply cases or silently truncate paired data. Keep argument construction deterministic, bounded and free of network, database or credential access. Discovery should not create live resources as a side effect.

Preserve case identity and useful diagnostic descriptions without exposing secrets. An empty argument collection is not evidence of coverage. Parameterisation reduces repetition, not the need for meaningful boundaries, invalid inputs and justified expected results. This instruction task creates no case data or fixtures.

### Traits and assertions

Use supported [traits](https://developer.apple.com/documentation/testing/traits) for an explicit purpose: grouping, relevant conditions, known constraints or bounded execution. A disabled/skipped test is not passing coverage. Record the reason and unresolved requirement; do not disable a failing test or mark a real regression expected merely to produce a green result. Distinguish a runtime condition from compile-time availability requirements.

Choose #expect for an observable condition and #require when continuing without the prerequisite would be meaningless or unsafe, using the supported API contract. Apple's [expectation guidance](https://developer.apple.com/documentation/testing/expectations) distinguishes continued execution from a thrown requirement failure. Preserve error semantics and data assertions; do not replace a precise XCTest assertion with a weaker non-nil or any-error condition during an authorised conversion.

Time limits bound execution, not prove performance. Tags, issue references and traits do not themselves establish test quality or CI selection. Do not install a helper library merely because an example uses it.

### Concurrency and lifecycle

Apple documents [parallel execution by default](https://developer.apple.com/documentation/testing/parallelization). Treat mutable global state, shared files, service singletons and process-wide settings as potential cross-case interference. Use independently owned state and the existing dependency-injection boundaries. A separate suite instance does not isolate a global dependency.

The serialized trait controls the relevant suite's contained tests or a parameterised function's cases; it does not exclude unrelated tests. Do not treat it as a process-wide lock or promise a fixed execution order. Prefer removing unjustified sharing; use serialisation only for a demonstrated requirement with its remaining scope limits explicit.

Await the real asynchronous operation and preserve its actor requirements. Do not use arbitrary sleeps, block an executor waiting for its own callback, or spawn unowned work that outlives the test. An actor-isolated test is not automatically a serial suite across suspension points. Do not add blanket MainActor or unsafe annotations merely to silence diagnostics.

For event/callback assertions, consult the actual supported confirmation or async API contract. Do not mechanically translate XCTest expectations: determine whether the selected API waits or checks events within an awaited scope. Ensure the operation's lifecycle includes the event being assessed, with explicit count/order only where contractual. Reuse cancellation and stale-result principles without launching races to discover behavior.

Use supported suite initialisation and explicitly owned cleanup rather than assuming XCTest setUp/tearDown methods run. Account for failed setup, thrown requirements and asynchronous resource release. A synchronous destructor or defer cannot be assumed to perform awaited cleanup. Do not migrate live stores, alter global account state or create fixtures under instruction-only authority.

### Acceptance and reporting

Illustrative acceptance examples, not executable checks:

- **Parameterisation:** repeated examples share a contract but have paired expected values. Propose identifiable bounded cases that preserve pairing, not an unintended Cartesian product.
- **Concurrency:** a serialized suite and an unrelated suite both mutate a singleton. Explain the remaining shared-state risk; do not claim the trait guarantees global isolation.
- **Traits:** an existing test is disabled without an applicable requirement. Describe the lost coverage and missing rationale; do not quietly count it as passed or change it under review-only scope.
- **No-action case:** existing XCTest coverage is adequate and the project has no supported migration need. Retain it; do not introduce Swift Testing merely because it exists.

Report saved instructions separately from test creation, discovery, compilation and execution evidence. A source review or trait declaration does not prove passing tests, race freedom or preserved coverage. No extra test report is implied.

Source basis: official Apple resources linked above, consulted 27 September 2026. Original guidance; no test suite, fixture or executable sample imported.

Preserve instruction-only restrictions: no test suites, fixtures, checks, tests, builds, apps/simulators, profiling, benchmarks, scans, evaluations, delegation, commits, package operations, installations, cache deletion, index refreshes or background activity. Do not access accounts/credentials, alter containers, enable sync or open/copy/migrate real databases. Leave private data, installed plugin, cloud skill sync, university RAG and training unchanged.

## XCTest patterns

Original roadmap item 019 guidance. Use for explicit XCTest instruction work, a requested test review or separately authorised test creation. Reuse the parent QA workflow and [SwiftUI specialist](../../swiftui-performance-and-concurrency/SKILL.md) for isolation, state ownership and task lifetime. Do not migrate frameworks, add a new test runner or duplicate general QA guidance.

### Establish scope and the contract

Inspect relevant requirements, existing XCTest targets, source boundaries and supplied toolchain/settings. Identify unit versus integration/UI scope, real versus substituted dependencies and the behavior being asserted. Follow actual project conventions and deployment support. A request to improve this reference does not authorise creating test files, fixtures or examples that execute.

Use current official Apple documentation before prescribing version-sensitive XCTest or concurrency APIs. Without a named project or diagnostics, save reusable guidance and leave app-specific choices unresolved. Missing access does not justify running discovery builds or invoking the test runner.

### Fixture ownership and cleanup

When test creation is separately authorised, use the smallest synthetic state that exposes the requirement. Give each test a clear owner for mutable models, clocks, service substitutes and temporary resources. Avoid production credentials, shared user defaults, live Keychain, real stores or account-backed containers. An in-memory substitute does not prove disk persistence or migration behavior.

Separate per-test setup from truly immutable shared setup. Do not rely on method order, another test's cleanup or a global singleton reset that can interfere with parallel execution. Use existing injection boundaries rather than adding protocols or changing public APIs solely for convenient mocking.

Follow Apple's [setup and teardown lifecycle](https://developer.apple.com/documentation/xctest/set-up-and-tear-down-state-in-your-tests). Register scoped cleanup when acquiring a resource so a later assertion failure does not skip intended teardown. Account for partial setup, retained observers, subscriptions and tasks; teardown is not a substitute for an operation's own cancellation contract. Do not promise cleanup after process termination or delete outside the fixture's owned scope.

Keep randomness, time and external responses controlled through existing seams when they affect the contract. Preserve informative fixture names and expected values derived from requirements, not serialized private data or a copy of the implementation's calculation. This guidance describes fixtures; it creates none.

### Asynchronous behavior

Apple's [asynchronous test guidance](https://developer.apple.com/documentation/xctest/asynchronous-tests-and-expectations) distinguishes async test methods from expectation-based callback/delegate work. Await the operation's actual completion where supported; launching a Task and returning from the test can leave assertions or failures outside the intended lifetime.

Use expectations for a concrete observable event when required by the API. Register observation before triggering the event. Choose bounded timeouts from the operation's contract/environment, not arbitrary sleeps intended to make scheduling work. Specify expected fulfillment count and ordering only when those properties are requirements. Fulfillment alone is not proof that returned data is correct.

For async contexts, use the supported asynchronous expectation-waiting API where appropriate rather than blocking the executor needed by the callback. Consult [XCTestCase](https://developer.apple.com/documentation/xctest/xctestcase) for the actual toolchain's API contract. Apply actor isolation to the relevant test operation based on the subject's requirements; do not silence compiler errors with blanket unsafe annotations or assume every test belongs on MainActor.

For cancellation and out-of-order results, use controlled completion boundaries if authorised rather than timing races. Assert the intended state after cancellation or a newer request, and finish/cancel owned work before teardown. Cover genuine failure separately from cancellation; do not turn either into apparent success. No test code or execution is implied by describing these cases.

An inverted expectation establishes non-occurrence only during its observation window. A timeout may reflect infrastructure, missing observation or product behavior; preserve the evidence and do not simply increase timeouts, retry until green or weaken assertions. Race freedom is not proved by one passing schedule.

### Meaningful assertions

Assert the observable result or state transition specified by the requirement, including relevant error semantics and preserved data. Distinguish valid empty results, failures and unknown completion using the existing app contract. Do not merely assert non-nil, no crash or that a mock was called when the requirement concerns actual contents or side effects.

For an expected error, establish that the operation failed and that the error has the required meaning; a catch that accepts any failure can hide an unrelated defect. For unexpected errors, let the test report failure rather than swallowing them with try?. Where assertions need awaited values, obtain those values through supported async APIs before applying synchronous assertion forms as required by the actual toolchain.

Avoid overspecifying internal call order, private fields or incidental formatting unless they are contractual. Use tolerances only where the domain permits approximation and explain them. A substitute can establish consumer behavior under its scripted response, not a real server, database, security boundary or UI interaction. Keep those claims separate.

### Acceptance and reporting

Illustrative acceptance examples, not executable checks:

- **Async result:** an existing test starts callback work but returns before checking it. Identify the missing lifetime/completion boundary and required result assertion without writing or running a replacement under instruction-only scope.
- **Fixture isolation:** two tests mutate the same global service. Identify the shared ownership risk and reuse existing dependency injection for a scoped alternative; do not reset live application state.
- **Error assertion:** a test passes for any thrown error although the requirement concerns access denial. Explain the missing semantic assertion without claiming the product is broken.
- **No-action case:** existing focused tests already assert the requested contract with isolated state. Do not add redundant tests, fixtures or a framework migration to satisfy a pattern label.

Report saved instruction changes separately from any later authorised test creation and execution. Not run means not run; a source review does not establish discovery, compilation, passing assertions or regression coverage. Do not create an extra test report by default.

Source basis: official Apple resources linked above, consulted 27 September 2026. Original instructions only; no test suite, fixture or executable example imported.

Preserve instruction-only restrictions: no tests/fixtures/check creation or execution, builds, apps/simulators, profiling, benchmarks, scans, evaluations, delegation, commits, installations, package operations, cache deletion, index refreshes or background activity. Do not access accounts/credentials, alter containers, enable sync or open/copy/migrate real databases. Leave private data, installed plugin, cloud skill sync, university RAG and training unchanged.
