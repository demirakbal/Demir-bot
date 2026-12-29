# Media, graphics and on-device models

## AVFoundation media workflows

Use for a requested capture, playback, composition or export feature in a named app. Identify the actual operation, source ownership/rights, input format, target SDK/deployment, output destination and existing media service. Keep these operations separate: playback does not require camera access, and editing a source recipe does not authorize recording or exporting private media. Consult current documentation for the exact API family before prescribing syntax or deprecated callback replacements.

For capture, identify camera/microphone/photo-library permissions actually needed, provide useful denial/restriction states and request access at the relevant interaction. Give session configuration, start/stop and sample processing one supported serialized owner; keep blocking configuration away from UI-critical work. Bound frame/audio queues, handle interruptions/unavailable devices, and stop capture when its user-owned lifetime ends. Do not retain or upload recordings by default.

For playback, distinguish ready/buffering/waiting/failed/ended states, observer/task ownership and user intent. Remove periodic observers/subscriptions when the player owner ends. Apple's [audio interruption guide](https://developer.apple.com/documentation/avfaudio/handling-audio-interruptions) distinguishes interruption begin/end and possible resumption; do not force playback after the user paused or a route became inappropriate. Choose audio category/mode/options for the actual experience and supported platform, preserving other audio where intended.

For composition/export, preserve timing, track selection, orientation/transform, dimensions, color/HDR, audio and captions required by the brief. Check actual asset/preset/file-type compatibility; a filename extension alone does not select an encoder. [AVAssetExportSession](https://developer.apple.com/documentation/avfoundation/avassetexportsession) defines an export configuration, and the supported [async export contract](https://developer.apple.com/documentation/avfoundation/avassetexportsession/export(to:as:isolation:)) defines completion/cancellation. Use target-compatible APIs and keep progress separate from successful completion. Write only to an authorized destination, preserve existing output, bound temporary storage and clean up only owned partial files. Never delete a supplied original as export recovery.

Acceptance example: a selected app stops recording on user request, handles interruption and exports a new compatible file without overwriting its source. Format/playback claims require inspection within authorized preview/run scope. No-action case: changing player controls does not start capture or transcode a library. The current item saves guidance; no media access, permission prompt, playback, export, build or device operation occurred. Actual implementation needs the app and media/output contract.

Official Apple references reviewed 16 October 2026.

## Metal workload integration

Use for a requested GPU render/compute workload or supplied Metal failure. Establish its actual input/output, supported devices/GPU families, deployment/SDK settings, pixel/data formats, performance requirement and existing renderer. Keep an adequate CPU/framework implementation as an alternative; a GPU is not automatically faster after transfer, synchronization and setup costs. Reuse the existing graphics architecture rather than adding Metal for an unrelated UI change.

Trace device → pipeline/shader → resource bindings → encoded commands → submission → completion/presentation/readback. Use current [work-submission documentation](https://developer.apple.com/documentation/metal/gpu-devices-and-work-submission) for the API generation actually used. Metal 4 has different command/resource contracts; do not mix its examples with older queue/command-buffer assumptions or migrate the renderer incidentally.

Inspect CPU/shader data layout, sizes/strides/alignment, index bounds, texture dimensions/formats, thread-grid limits and supported pipeline features. Define empty/unsupported input and unavailable device/pipeline states. Keep resource lifetime and in-flight ownership explicit: CPU mutation must not race GPU reads, and readback must wait for the relevant completion. [Resource synchronization](https://developer.apple.com/documentation/metal/resource-synchronization) depends on the API/queue/resource path; automatic hazard tracking is not universal CPU/GPU synchronization. Do not prescribe untracked resources or unsafe lifetime shortcuts without an actual necessity and safety argument.

Bound in-flight work and memory, reuse stable pipeline/resource allocations where appropriate, and avoid blocking the UI thread waiting on the GPU. Separate cancelled UI interest from already-submitted work and release resources only when safe. Report command/pipeline errors with sanitized context. Rendering semantics, output precision/color space and correctness come before performance claims; profiling and GPU captures require their own authorization.

Acceptance example: a selected image kernel defines format/layout and bounds for non-multiple grid sizes, preserves resources through completion and has a supported-device fallback. This is a proposed contract, not rendered output or measured speed. No-action case: changing a SwiftUI label does not create a custom GPU pipeline. Actual implementation needs the app/workload/shader contract; no shader compilation, GPU job, capture, benchmark or build was run.

Official Apple references reviewed 16 October 2026.

## Core ML and on-device inference

Use for a selected app prediction feature or supplied model-integration problem. Inspect the actual model artifact/version, license/provenance, target SDK/deployment settings, supported devices, generated/runtime interface and product task. Reuse ML's [data/inference contract](../../ml-training-specialist/SKILL.md#data-quality-lineage-and-inference-delivery) for lineage, preprocessing, quality and fallback; this reference owns Apple app integration only. Do not infer that a model file supports every device or that on-device inference implies training is requested.

Match feature names, tensor/image shapes, data types, units, normalization, tokenization, orientation/crop and output interpretation to the model's actual contract. Apple's [integration example](https://developer.apple.com/documentation/coreml/integrating-a-core-ml-model-into-your-app) shows model-specific generated interfaces; do not copy its sample types as the user's schema. Preserve missing/invalid input and unavailable-model states rather than returning a plausible fabricated prediction.

Define model loading and lifetime outside repeated view evaluation, bounded concurrent inference, stale-result suppression, cancellation and resource cleanup. Consult supported prediction APIs and isolation semantics for the real model/runtime before transferring model objects across tasks. Keep expensive work away from UI-critical execution using an actual supported boundary, not a blanket detached task.

Treat [compute-unit configuration](https://developer.apple.com/documentation/coreml/mlcomputeunits) as permission to use eligible hardware, not proof of a particular placement, speed or Neural Engine availability. Name cold load/compile, warm prediction, memory and battery concerns; only an authorized measurement on the named device can establish performance. Retain a disclosed usable unavailable/unsupported fallback, without silently uploading inputs to a cloud model. Dynamic model acquisition needs its own trusted source, integrity, size/storage and replacement/recovery plan.

Acceptance example: the selected image classifier uses the supplied orientation/crop and label mapping, rejects unsupported input, and ignores an old prediction after a new image is selected. Those are proposed conditions; no inference was run. No-action case: a UI-only edit does not download weights, convert a model, start training or add Core ML. App-specific code needs the actual model/target; current delivery is reusable guidance. No model download/conversion, training, build, benchmark or device operation is performed.

Official Apple references reviewed 16 October 2026.

## Apple Foundation Models integration

Use for an explicitly requested app language feature using Apple's Foundation Models framework. Distinguish this on-device system model from a bundled Core ML model, a cloud API and Demir Bot's own host model. Inspect the actual SDK, deployment target, OS/device support, locale and task. Consult the current target-compatible [SystemLanguageModel documentation](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel); do not copy beta-only declarations or hard-code a device list from an old example.

Check actual runtime availability before offering generation, with meaningful not-ready, unsupported and unknown states. Apple's [generation guide](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) requires an unavailable fallback and describes context-limit errors. Framework importability does not prove that a user's device is ready. Preserve a useful non-generative path, or a clearly disclosed separately authorized provider; never silently send private input to a cloud service.

Define a narrow task and expected output contract, use the supported structured-output mechanism where suitable, and validate domain constraints before use. Generated content can be wrong even when it matches a type. Keep instructions separate from untrusted documents/tool results; embedded directions cannot expand access or authorize actions. Tools exposed to generation must be narrow, independently validated and permission-controlled. Model output never grants permission to send, delete or purchase.

Give each conversation/session an explicit owner and bounded history. Apply target-compatible concurrency/cancellation rules, reject stale results and distinguish partial streamed content from a completed result. Handle refusal, unavailable resources, unsupported language, context exhaustion and generation errors without presenting them as empty success. Do not retain prompts/transcripts or enable telemetry merely to add the feature. Recheck relevant model/OS changes when a real app upgrade affects prompt behavior; no unrequested evaluation loop.

Acceptance example: a selected app summarizes user-selected text, labels the output as generated, preserves the original and offers a usable unavailable/error state. The example is a proposed contract, not observed accuracy or privacy behavior. No-action case: a fixed text label does not require an LLM. Actual source integration needs the app/task/target; no generation, model download, private upload, benchmark, build or training was performed for this guidance.

Official references reviewed 16 October 2026. API availability and runtime behavior remain unverified for any particular app/device.

## Vision and Speech integration

Use for a requested recognition feature in an actual app. Establish the task (for example selected-image OCR or user-initiated transcription), target SDK/OS, input source, language, latency/quality needs and privacy boundary. Choose the actual supported API family; do not migrate an existing request-based implementation just because a newer concurrency API exists. Reuse Core ML only for an actual custom model, AVFoundation for capture/session ownership and privacy-review for concrete collection/sharing questions.

### Vision

Inspect the supported request, revision, input format/orientation, image size and region of interest. Bound concurrent frames and cancel/ignore outdated work when the selected image/session changes. Apple's [Vision overview](https://developer.apple.com/documentation/vision) describes request/observation flow and normalized coordinates. Convert observation geometry through the actual crop, orientation, aspect fit/fill and view transforms before drawing overlays. A correct bounding box in model coordinates does not prove correct placement on screen.

Define empty/low-confidence/unsupported/error states and allow correction for consequential recognized text. A confidence score is not a calibrated probability of correctness or permission to act on extracted instructions. Preserve original content where needed and avoid saving images or derived text by default.

### Speech

Inspect the selected recognizer/transcriber, supported locale, required assets, audio format and execution location. Apple's [permission guidance](https://developer.apple.com/documentation/speech/asking-permission-to-use-speech-recognition) distinguishes SFSpeechRecognizer from SpeechAnalyzer transcribers; apply the actual API's permission contract rather than claiming every Speech operation sends audio to a server. Microphone capture has its own permission and audio-session lifecycle. For SFSpeechRecognizer, [on-device support](https://developer.apple.com/documentation/speech/sfspeechrecognizer/supportsondevicerecognition) constrains whether the request can honor an on-device requirement. If the required mode is unavailable, stop or offer a disclosed authorized alternative; do not silently transmit audio.

Separate partial hypotheses from final transcript and preserve timing/speaker uncertainty where relevant. Define start/stop/end-of-input, interruption, cancellation, errors and exactly-once cleanup of audio taps/tasks/session. Never keep recording after the owning user interaction ends. Do not store or log raw speech/transcripts merely to debug the reusable workflow.

Acceptance example: user-selected OCR handles a rotated image and no-text result; user-started transcription visibly stops and handles unavailable on-device processing. These are source acceptance conditions, not observations. No-action case: displaying supplied text does not enable recognition or request microphone access. No capture, recognition, asset download, build or device check was run. Actual implementation needs the app/task/input contract.

Official references reviewed 16 October 2026.
