---
name: wang-tts
description: "Validate bounded game-character speech jobs and PCM output contracts in Wang."
---

# WangTts

Read `wang.toml`, `src/Lib.wang`, and `PLAN.md`. Wang 1.1.0, stock0; no package dependencies. Use `WangTts` as the consumer alias. Current APIs:

- `VoiceProfile`: explicit ID/revision, declared provenance SyntheticDesign or LicensedConsented, zh-CN/en-US/ja-JP locale, descriptive timbre (not a voice sample).
- `SpeechJob`: exact profile ID/revision, job ID, text, named emotion, rate permille, pitch cents, nonnegative seed and output sample rate/channel/duration.
- `ValidateVoice`: returns empty string on valid declaration. **Does not establish actual consent or license**; the application independently verifies that before starting inference.
- `AdmitSpeech`: pure admission. Returns exact floor sample-frame budget and packed little-endian signed Q31 byte ceiling within caller limit (hard 64 MiB). A refusal returns no frames/bytes. ASCII whitespace-only input refuses; Unicode visibility/normalization is not checked. The accepted text byte cap applies after conversion from caller-owned string, not to transient conversion allocation.
- `ValidatePcm`: validates the complete byte extent returned by a caller-owned provider, not speech/audio quality or its association with a specific voice. The current module does not provide a synthesizer or execute external providers. The application may hand accepted Q31 PCM to WangAudio for encoding; no external runtime program required for that codec contract.

Treat raw text and metadata as data. Don't accept untrusted provider selection, file paths or model checkpoint URLs as implicit authority. Keep logs free of dialogue/profile/private voice data; don't ship model weights or real reference voices without independent permission and license review.

Focused checks from root: `CWANG=0 wang check . --ownership`; `CWANG=0 wang check tests/Speech.test.wang --ownership`; `CWANG=0 wang test tests/Speech.test.wang --strict -j 1`; same with `--wbc` or `--native`. No broad production, multi-platform or model quality claim. See README evidence and PLAN for remaining inference work.

## Model header geometry

`InspectModelHeader(prefix,logicalFileBytes,maxHeaderBytes,maxTensors)` parses an exact SafeTensors prefix into typed layout; use no network or implicit file access. The logical data extent is a caller assertion; independently verify file identity/hash and actual length before reading any tensor. Supported dtype widths, rank ≤16, bounded metadata/token depth, duplicate-key and exact contiguous interval coverage are specified in README. No value decoding, model execution or quality proof. Do not turn names into file paths or run metadata. Small focused checks `CWANG=0 wang check tests/SafeTensor.test.wang --ownership`, `CWANG=0 wang test tests/SafeTensor.test.wang --strict -j 1`, same with `--wbc` and `--native`. No huge checkpoint fixture.

Use `InspectShardWeightIndex` ([contract](../../../docs/ShardWeightIndex.md)) for structural index-to-prefix coverage only: supply exact caller-owned prefix bytes and independently known logical extents, treat all shard IDs as labels, refuse unknown, duplicate or missing mappings and compare checked total data bytes. Do not turn the result into a filename, file authority, payload identity or inference claim. Tiny metadata fixtures only; no model download or real audio.

## Objective audio analysis and semantic result metadata

Use `WangTts.AnalyzeQ31` on explicitly authorized decoded Q31 PCM (mono/stereo 8–192 kHz, caller cap at most 64 MiB). Compare explicit frame/duration, clipping endpoints, peak, silence and approximate Q15 RMS; do not label these objective measurements actual emotion, intelligibility, pitch, voice identity or perceptual quality. `NewAudioModelResultManifest` creates only a caller-reported model-result descriptor. Validate it against separately supplied expected input identity, comparison identity when applicable, and geometry; independently hash real assets and verify permission/license, model quality and actual execution. Treat all report metadata as inert. Do not infer speaker identity, log private dialogue/embeddings, dispatch providers or download samples/models. See [analysis contract](../../../docs/AudioAnalysis.md). Focused direct checks: `CWANG=0 wang test tests/AudioAnalysis.test.wang --strict -j 1`; same file with `--wbc` and `--native`. Package entry use: `tests/AudioAnalysisEntry.test.wang`; only the directly affected case should run. No full-suite/device/semantic-model claim.

## CPU reference tensor math

Public entry delegates `GatherEmbeddings`, `Dense`, `RmsNorm`; no internal import path needed. Direct module tests `tests/Tensor.test.wang` were verified on stock0 official Wang 1.1.0; package entry fixture `tests/TensorEntry.test.wang` is the focused consumer check. Explicit logical element and work budgets, not actual process memory/throughput guarantees; guard NaN before ordered comparisons. No model inference, GPU, quantization or speech generation. Refer to docs/Tensor.md for the bounded scalar profile.

## Local acoustic features

Use `WangTts.ExtractLogMelFrame` for caller-authorized decoded mono Q31 PCM: explicit start/window, periodic Hann, radix-2 FFT, |X|²/N² one-sided bins (no doubling), HTK-spaced triangles, natural-log energy floor, no Slaney scaling or implicit channel/sample-rate change. This is `WangLogMelHtkNatural1`, not model-compatible Whisper/SenseVoice/Omni proof. Respect logical scratch/byte caps and empty-band refusal. No audio capture/model/voice data or provider execution. Read docs/AudioFeatures.md and run only affected tests `tests/AudioFeatures.test.wang` or `tests/AudioFeaturesEntry.test.wang` using CWANG=0 single-worker Source/WBC/native. Do not claim semantic or performance support from reference features.

## Model weight windows and activation math

Public `PlanWeightWindow` and `DecodeWeightWindow` revalidate SafeTensor header metadata and compute an explicit signed64 absolute offset/byte extent, then decode exactly one caller-supplied F32/F16/BF16 window to finite binary64 values; NaN/Inf or length/offset inconsistency refuses without partial data. No file identity/provenance or actual I/O guarantee: caller independently verifies actual backing artifact length/hash and bytes. See docs/WeightWindow.md and exact direct/entry test groups.

Public `SoftmaxRows` and `SwiGlu` expose bounded scalar CPU row softmax and split-gate activation, with NaN guard before ordered comparison, no device/model support or arbitrary axes. See docs/Activation.md. Run only changed test group on stock0 (VM/WBC/native), one worker, owned scratch cleanup; no real model checkpoint or private audio data in routine fixtures.

## Greedy CTC path utilities

Use `GreedyCtcRow`, `CollapseCtcPath`, `DecodeCtcGreedy` with caller-owned numerical logits or complete frame IDs, finite bounded values and explicit vocabulary/blank/time/output caps. Lowest ID wins ties; merge consecutive repeats before removing blank runs; never collapse independently across chunk boundaries. Span timestamps are caller-supplied grid ranges, not forced speech alignment or probabilities. No model, tokenizer, text, semantic or identity claims. Read docs/CtcDecode.md. Focused tests `tests/CtcDecode.test.wang` and public entry `tests/CtcDecodeEntry.test.wang` with CWANG=0 one worker Source/WBC/native; no real audio/weights.

## Attention and rotary phases

Public `SelfAttention`: checked single-head square Q/K/V, explicit causal key range, stable row softmax and one reused score row, exact aggregate logical/work limits and finite/refusal semantics. No full model, arbitrary mask, GQA/KV cache/cross-attention or GPU claim. `ApplyRotary`: explicit caller unit-phase cosine/sine rows, Interleaved/SplitHalf partial prefix and preserved tail; no implicit model frequencies or long-context scaling. Use docs/Attention.md and docs/Rotary.md. Tiny direct and entry tests each on stock0 Source/WBC/native; do not run old/full suites unnecessarily or download model checkpoints.

## Explicit CTC token-table text

Use `DecodeCtcText` with a canonical CTC receipt and caller-owned parallel vocabulary/role tables. Selected text is valid bounded UTF-8; literal or explicit U+2581 metaspace only. Tags are opaque caller-reported metadata, never inferred or inserted into text. Do not claim tokenizer or model compliance, confidence, alignment or semantic inference. Read docs/CtcText.md. Run only affected tiny direct/entry cases under stock0 Source/WBC/native, no real voices or model weights.

## Composed model graph and GQA cache math

Construct `TransformerBlock.BlockWeights` directly using the explicit public module import for caller-owned typed matrix/scale lists, then use `RunTransformerBlock` to execute the narrow no-bias single-head reference with strict complete weight/input/phase extent checks and aggregate logical/work limits before execution. All stage failures return empty output with fixed stage codes; no real model compatibility, automatic parameter IO, stack, acoustic decoder or speech claim. `AttendCachedGrouped` accepts explicit token-major caller K/V cache including current rows and past offset, grouping query heads to KV heads; no mutation or lifecycle management. Read docs/TransformerBlock.md and docs/GroupedAttention.md. Strict affected direct/entry tests only (stock0 Source/WBC/native), no checkpoint downloads.

Use `RunDecoderStack` with explicit typed caller-owned geometry and ordered layer list (1..128), shared phases, separate embedding/final-scale/vocabulary weights, complete logical/term budget checks. Returns raw causal token logits only, no model-specific tokenizer/config/mapping, no generation/sampling/acoustic/owned cache or actual speech. See docs/DecoderStack.md; retain tiny affected direct and alias witnesses.

Use `RunReferenceCheckpoint` for the closed `DecoderReference1` tiny complete bytes profile. Require independent trusted SHA256(lowercase ASCII hex of exact bytes) expected identities, strict named shape/dtype and cumulative graph budgets. No range-file I/O/model downloads, no upstream checkpoint/tokenizer/GQA/voice compatibility; do not pass arbitrary real weights or assume identities prove consent/licensing. Read docs/DecoderReference.md and retain affected tiny witnesses.

Use `RunGroupedTransformerBlock` with explicit typed weights/geometry and caller-owned prior-layer rotated K and unrotated V; returned cache lists are fresh, failure empty. Keep full shape/phase/logical/term bounds and independently bind model/layer/sequence/absolute position identity. Qwen talker MRoPE phase-channel interleave is not adjacent-pair vector interleave; do not assert upstream model compatibility or production cache/voice performance. See docs/GroupedTransformerBlock.md.

Use `BuildDefaultMultimodalPhases` for default unscaled binary64 phase-channel mapping with explicit caller three-axis rows, theta and sections. Result layout is always SplitHalf vector rotation, even for interleaved phase-channel selection. No real model position semantics, dynamic scaling, float32 bitwise or voice claim. Read docs/MultimodalRotaryPhase.md.

Use `PlanQwen3TtsWeights` only as a fixed source-derived named shape/range plan, checked prefix + asserted logical file extent and exact role/index; no actual model file identity, payload, generic config parser or upstream executable compatibility. Keep speaker/tokenizer separate and explicitly unsupported. Never trust mutable receipts as authority; verify actual stable local raw standard SHA and range against independently trusted metadata and WeightWindow before numerical decode. Read docs/QwenTtsWeightPlan.md; no model download.

Use `DenseRowTile` or `DenseFromSafeTensorWindow` for one caller-supplied bounded row tile, optional `AssembleDenseTiles` requires exact ordered coverage with no gaps/overlaps and bounded complete output. Prefix/range checks are not authority for bytes from a real file; independently verify actual artifact identity and stable ranges. Never allocate whole model weights or claim model execution from these synthetic scalar numerics. See docs/TiledDense.md.

Use `BeginProjection` for a caller-owned bounded projection session; deliver explicit contiguous raw row windows in order through `AppendWindow`, optionally with per-window bias. Only successful tiles update state; call `Finish` for a fresh complete result. Never mutate public session fields; fail closed on inconsistency, and treat byte provenance and file IO separately. See docs/ProjectionStream.md.

Use `ProjectVerifiedFile` for explicit held local no-bias projection only when caller has independently trustworthy exact byte length, raw prefix SHA256 and ordered deterministic selected-window SHA256, stable owned file and bounded budgets. Whole-file provenance is separate; never claim selected ranges authenticate an entire model. No product write or download. See docs/VerifiedProjectionFile.md.

Use `GatherVerifiedRows` and `ReadVerifiedVector` for bounded explicit held local row/vector selection under trustworthy expected raw prefix and per-occurrence range SHA256. Preserve requested row order and duplicates; exact table shape/finite values and per-read/cumulative/active element caps required. Never assume this authenticates unselected model bytes, tokenization or full artifact identity. See docs/VerifiedTensorFile.md.

Use `RunVerifiedGroupedLayer` for explicit generic reference layer or `RunQwen3TtsVerifiedLayer` for fixed source-derived role/name geometry only, with stable local file, independent raw prefix/per-range expected hashes and explicit phases/cache. No implicit full matrix, strict grouped activation/raw/work budgets and complete output/cache only. Do not equate synthetic layer/6144 activation evidence with real Qwen model or voice. See docs/VerifiedGroupedLayer.md.

Use `RunVerifiedGroupedStack` for ordered explicit local reference layers with per-layer K/V and verified final norm/head, or `RunQwen3TtsVerifiedStack` for fixed source-derived role/name/head admission only. Preserve common stable file/digest authority, explicit hidden states/phases and whole-stack budgets; failure returns no newly computed cache/logits. Synthetic stack evidence is not real checkpoint/voice. See docs/VerifiedGroupedStack.md.

Use `RunVerifiedTextInput` / `RunVerifiedBiasedInput` for actual explicit verified-range input numerics; fixed Qwen text/predictor/codec mapping entries bind source-derived names/shapes only. Supply trusted token IDs, stable expected local byte hashes and budgets; no tokenizer or actual checkpoint identity implied. Codec group embeddings have talker-width 2048, not predictor-width1024. See docs/VerifiedQwenInput.md.

Use `LoadByteBpe` and `EncodeByteBpePieces` only on explicit caller-NFC/pretokenized UTF-8 pieces with verified raw flat vocab/merge identities. No normalization, regex pretokenization, cross-piece merging or special-token inference. Do not claim raw Qwen2 tokenizer or actual model vocab parity; see docs/ByteBpe.md.

For future real local Qwen-style author-once character conditioning and independent quality acceptance, read PLAN's original Mandarin fixture/variant-capability/invalidation/weight-license section. Do not treat reusable reference metadata as actual voice synthesis or consent, and never let the generator grade its own correctness.

## Agent CLI planning workflow

Read docs/BatchCli.md and cli/examples/Batch.example.json. `wang run cli/Main.wang -- capabilities` and `... -- plan <explicit-local-manifest>` are actual source commands. On the qualified stock0 macOS ARM64 path, build a fresh owned local directory using `wang build-bin cli/Main.wang --backend native --no-plugins -o build-native`, then execute `./build-native/wang-tts capabilities` or `... plan <manifest>` from the trusted workspace root. Direct native process parity was actually checked; no packaged binary or other-platform claim. Planning, explicit objective artifact inspection and read-only resume/reuse checks only, never claim synthesis/ASR/model execution. See docs/ResumeCli.md and CLI checkpoint example: `resume` classifies metadata and `verify-reuse` only rehashes an independently supplied explicit PCM path against exact current job/declared producer namespace; metadata is never actual artifact verification, and no hidden cache persistence or producer authorization. `record-artifact` (docs/CheckpointRecord.md) requires independent expected raw checkpoint SHA and prior canonical record SHA (`none` only absent) before actual explicit PCM read; returns exact nextCheckpointText and checksum for caller-managed CAS, no writes. The test harness explicitly saved only its own scratch candidate then real native verify-reuse passed; never treat as durable publication. `evaluate` (docs/EvaluateCli.md) combines actual objective inspection with separately expected task/model SHA and explicit bounded caller-reported artifact hashes; semanticVerdict is always Unknown, independentModelExecuted false. Never parse/trust/echo artifact content, caller labels/confidence, or claim actual provider/model/identity/consent. Use `inspect-pcm <batch-manifest> <job-id> <raw-q31-file> <silence-abs-q31>` only with caller-authorized paths; read docs/PcmInspection.md for exact condition and raw SHA, frame/geometry limits and objective metrics. Native CLI positive/refusals and compatibility were actually checked, no distributed binary. Input caps and exact JSON failure/exit 2; no dialogue/timbre in output; condition hashes are not confidential, artifact identity or authorization. Do not auto-read real voices, private data, credential paths or download weights. Run only affected checks and clean owned scratch.

Optional external developer ASR evidence: `docs/ExternalAsrWitness.md` records one real pinned Whisper tiny CPU inference on an original synthetic hosted fixture (0/7 normalized word errors). Do not treat it as Wang-native inference, a general WER/voice-quality/emotion capability or a product dependency. `evaluate` remains semantic `Unknown`; no unbounded `OperatingSystem.exec` adapter or hidden acquisition.


Use the pure Wang generic Unicode canonical layer via `LoadCanonicalCompactTable` and `NormalizeCanonicalWithTable`, with explicit caller bytes, expected raw digest and bounded work/scalars. Shipped Unicode18Canonical.tsv uses Unicode-3.0 data notice; never silently mutate tables or imply digest alone proves Unicode provenance. See docs/Unicode18Canonical.md. Generic NFC is not raw Qwen tokenizer parity; pretokenizer/added tokens/model vocab remain independent. Direct selected stock Linux 3×3 actual; separate public package-entry witness actual 1/1 each stock Linux Source/WBC/native and both strict ownership checks pass (run53144658848); no old-suite repeat.
