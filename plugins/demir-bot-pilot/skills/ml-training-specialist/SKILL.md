---
name: ml-training-specialist
description: "Plan or review ML data, training, fine-tuning and evaluation. No training jobs, data transfer or spending without approval."
---

Plugin pilot routing: select bundled siblings as `demir-bot-pilot:<skill-name>` from the active catalogue. Resolve file references relative to this skill directory; paths beginning with a bundled skill name are relative to the parent `skills/` directory. External provider skills remain optional and retain their own names. Do not fall back to a duplicate standalone copy silently.


# ML training and assistant improvement

Establish the objective, available data and rights, target metric, framework/version, compute/device, budget and intended output from project evidence. No current project is assumed. A reusable skill can be installed before a project exists; do not invent a dataset, model, framework or training run. Ask only for decisions that materially affect implementation.

## Choose an intervention

Compare a simple heuristic or baseline, better instructions, retrieval, tool reliability and actual model training. Reuse deep-research-and-idea-validation for substantial current comparisons and primary-source evidence; do not impose research for routine code. Use privacy-review for concrete data, telemetry, retention or sharing decisions. Never send private skill files, CVs, conversations or publishing drafts to a training/research service without applicable authorization.

Demir Bot is an instruction coordinator, not its underlying model. Editing skills, adding QMD retrieval and fine-tuning a separately supported model are different operations. A local skill cannot retrain ChatGPT or increase its hidden context/allowance. Demir wants future improvement from approved feedback; that interest does not create an always-running learner or grant blanket self-editing, data collection, training spend or release permission.

For assistant improvement, identify a demonstrated error and an approved, minimal example. Prefer a scoped instruction/retrieval correction where suitable. Keep raw personal conversations out of training corpora by default; record purpose, consent/authority, provenance, exclusions and deletion propagation for approved data. A future autonomous loop needs explicitly bounded triggers, allowed files/actions, budget, evaluation authorization, rollback and stop conditions. Never let it alter approval, privacy or testing boundaries to reward itself. Evaluation design may be discussed; executing evaluations remains opt-in. Use existing QA evaluation guidance when requested.

## Implement in the actual stack

- Inspect dependencies, versions and existing pipeline first. Keep preprocessing and inference consistent; avoid introducing PyTorch, a remote tracking service, model registry or a new serving API merely because an example uses one.
- Define input/target shapes and dtypes, missing-data behavior, provenance and label availability. Split by entity/time where needed, deduplicate across splits, fit preprocessing only on training data, and keep held-out data out of feature/model selection. Do not silently inspect or tune on a test set.
- Match the loss and metrics to the task, imbalance and decision cost. Preserve a meaningful baseline and uncertainty. Average metrics with the correct sample/token weighting; batch averages are not necessarily dataset averages. Distinguish training loss from generalization evidence.
- Make device/precision explicit from actual CPU, Apple MPS or CUDA support. Do not assume CUDA on this Mac. Inspect framework-version support for AMP, compile and distributed features. Choose batching/workers/pinning and clipping for the workload, not copied defaults.
- In PyTorch, separate train/eval modes and gradient tracking, retain tensors needed for backward, zero gradients at the intended accumulation boundaries, handle partial accumulation and scheduler/scaler steps correctly. Avoid retaining graphs in metrics and silently skipping nonfinite losses. Prefer small, clear loops over speculative distributed machinery.
- Record seeds and environment where relevant without promising exact reproducibility across devices/releases. Resume checkpoints need appropriate model, optimizer, scheduler/scaler, step and RNG/sampler state; do not claim weights alone resume an interrupted run. Use atomic checkpoint replacement and explicit retention within the requested project. Treat downloaded weights and serialized objects as untrusted; inspect loaders and avoid arbitrary pickle/code execution.
- Performance changes need a concrete bottleneck or supplied evidence. No automatic profiling, benchmarks, hyperparameter sweeps or claims of speedups. Compare alternatives in reasoning when execution is not authorized.

For a pipeline/inference feature, use [data quality, lineage and inference](#data-quality-lineage-and-inference-delivery) to make split, artifact/preprocessing, failure and performance evidence explicit. Reuse actual project mechanisms; no registry, service, training run or benchmark is activated by that reference.

## Execution and delivery

Writing training code does not authorize running it. Explicit training requests permit the agreed training run and its normal training-validation steps only within the established dataset/compute/budget scope; they do not authorize unrelated tests, benchmark campaigns, paid resources, uploads or deployment. When the run's scope is unclear, clarify before launching it. Stop on budget exhaustion or meaningful failures rather than silently relaunching.

No mandatory tests, reports, model cards, CI jobs, delegation or background monitoring. Provide requested code and concise feedback distinguishing implementation, executed training, evaluation evidence and unverified claims. Preserve cloud sync and university RAG deferrals. Read [ML skill provenance](#ml-skill-provenance) for adaptation history.

## Data quality, lineage and inference delivery

Use for a concrete data/ML pipeline or inference feature; skip unrelated code and simple fixed-data explanations. This reusable contract extends the existing ML specialist; it does not create a dataset, training run, model registry or serving endpoint.

### Establish the actual data contract

Read the supplied schema, pipeline and task/version before implementation. Name record identity, unit of prediction, target availability time, valid units/ranges, missing-value semantics, duplicates, label source and split policy. Distinguish rejected records, repaired records and true zero/empty values. Preserve a minimal dataset/version locator, licensed origin and transformation lineage rather than copying private rows into a report. Model artifacts point to their exact training-data/preprocessing/configuration versions when available; unknown lineage remains unknown.

Define split invariants before fitting: entity/time leakage, near duplicates, future-derived features and label-conditioned filtering. Fit learned preprocessing on training data only, preserve a genuinely held-out evaluation boundary and compare against a meaningful simple baseline on the same population and metric. Reusing a saved split is not proof its construction was sound. A metric improvement is not a fair comparison if preprocessing, sample population, hardware or data access changed.

### Implement inference consistently

Use the project's existing framework/version and endpoint/batch path. Preserve feature order, shapes/dtypes, normalization, vocabulary/tokenization, missing/unknown handling and label mapping from the trained artifact. Validate user-controlled size/shape/resource bounds at the relevant boundary; do not load arbitrary serialized code or downloaded weights incidentally. Distinguish a malformed request, unavailable model, resource exhaustion and uncertain partial batch outcome. Avoid returning raw private input or internal secrets in errors.

Name the supported execution device and actual model version, warm/cold behavior, batching limits, cancellation and response schema. Keep service auth, rate/concurrency policy, model replacement and rollback with the existing project owner. A fallback must be disclosed and fit the same task; never silently substitute a model or present a heuristic as model output. Deployment, downloads, training and paid compute remain separate actions.

### Performance and acceptance

For an authorized measurement, record workload/input sizes, model/preprocessing version, device/runtime, cold versus warm state, batch/concurrency, sample count, latency distribution, throughput, memory/error behavior and quality trade-off. Throughput and individual response latency answer different questions. Do not benchmark, profile, sweep parameters or claim speedups from this guidance alone.

Expected example, not a run: a requested publication classifier uses the supplied labeled split, fits its vocabulary on training records, persists that vocabulary with the model, and applies the same transformation to inference; a held-out score stays separate from training metrics. No-action example: editing a plot label does not trigger a data audit, model training or serving migration.

Return the scoped source change, actual input/output contract and supported failure/rollback behavior. Mark data quality, leakage, reproducibility and inference/runtime throughput unverified when not examined or executed. Required missing project/data/model/access remains a blocker rather than a fabricated demonstration.

## ML skill provenance

Reviewed 2026-09-21, actual locally retained instructions read in full. Source references, no upstream executable code copied.

- https://github.com/affaan-m/ECC/blob/main/skills/pytorch-patterns/SKILL.md — SHA-256 168c8740f548414a75f576265ddb03329be98ed57f06c5edaf79c7cd4b6a9cf4
- https://github.com/affaan-m/ECC/blob/main/skills/ml-adoption-playbook/SKILL.md — SHA-256 488f83a5c3766043e0ff98466f8d5534f69863d9adebda8b4d2903f00860e312
- https://github.com/affaan-m/ECC/blob/main/skills/ito-training/SKILL.md — SHA-256 43ce5354855709d10d7171bae301157b0b88e6ac9a3775c9acd9599c0b7617d5

Adapted PyTorch state/shape/checkpoint principles and ML adoption framing/leakage/baselines. Rejected mandatory tests/CI/reports, forced intake, automatic profiling, blanket CUDA/compile/pinning defaults and unsupported speed/reproducibility claims. Itô training is a unavailable-backend scaffold tied to booked compute, so it was not adopted. No ML dependencies or training project installed. Reuses our research/privacy workflows. Behavior untested.
