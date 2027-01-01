# wang-tts

English | [简体中文](README-CN.md)

Pure Wang, optional foundation for game-character text-to-speech. This stage is a transport- and inference-independent voice/speech job contract, **not yet a neural TTS implementation**.

A game can validate the character's versioned voice definition and dialogue before an independently authorized provider performs inference. Output is bounded owned Q31 PCM bytes, ready for a separately integrated WangAudio codec. No external model call, network, subprocess, model weights or audio sample is shipped or invoked.

## API

- `VoiceProfile` declares ID/revision, locale (`zh-CN`, `en-US`, `ja-JP`), timbre description and provenance (`SyntheticDesign` or `LicensedConsented`). Only metadata is validated; provenance is **not proof of actual consent or a license**.
- `SpeechJob` links the exact voice revision to text and an emotion (Neutral, Happy, Sad, Angry, Fearful, Surprised, Calm); 500–2000 rate permille, ±1200 pitch cents, nonnegative seed, 8–192 kHz, mono/stereo, 1–120,000 ms. These are caller requests, not guaranteed inference capability or reproducibility.
- `ValidateVoice(profile)` returns a fixed code or empty string.
- `AdmitSpeech(profile,job,maxPcmBytes)` checks the text (1–16,384 UTF-8 bytes; no forbidden ASCII control characters; strings containing only ASCII whitespace are rejected; no Unicode visibility or normalization checks), identity, emotion, prosody, output geometry and budget. Accepted UTF-8 input length is checked after conversion from caller-owned text; no transient conversion-allocation bound is asserted. 64 MiB hard ceiling, exact floor frame bound, signed little-endian packed Q31. Refusal gives zero frames and bytes.
- `ValidatePcm(profile,job,pcm,maxPcmBytes)` checks nonempty complete PCM frames and same geometry budget; it doesn't certify speech identity, timing, intonation, intelligibility, provenance or output quality.

The application independently authenticates the user, verifies rights/consent, chooses a trusted local model and manages batch scheduling. Identifier strings are metadata, never paths or executable instructions. No actual inference provider is implemented here yet. No automatic system activity or dispatch.

## Tests

Wang 1.1.0 official macOS ARM64 compiler SHA-256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`, explicit `CWANG=0`: root and test ownership checks passed; three focused synthetic tests each Source VM, WBC, native AOT passed (no unsupported). Includes exact 48/192 kHz sample geometry, oversize and partial frame refusal, invalid provenance, mismatched revisions, invalid emotions, ASCII whitespace-only text, and large logical duration refusal without large allocation. The test's all-zero PCM is a geometry fixture, not generated speech. No model, speech playback, private voice sample, real consent proof or external provider/other-target test.

See [PLAN.md](PLAN.md) for the separate native inference and evaluation roadmap. Use `wang-toolchain.toml` and exact source pins; no model weights in Git.

## SafeTensors header inspection

`InspectModelHeader(prefix,logicalFileBytes,maxHeaderBytes,maxTensors)` is a non-executing header-only first stage of local model loading. The caller supplies the exact first eight bytes (little-endian header length) plus that many header bytes, and the separately known complete logical file extent. No tensor payload, path, filesystem, model or provider access occurs. The parser returns `Layout { Ok, Code, DataStart, DataBytes, Tensors }` with decoded literal tensor names (dots are not path syntax), dtype, shape and data-section-relative begin/end offsets. Failure returns no partial descriptors. Supported dtype widths: F64/F32/F16/BF16, signed and unsigned 8/16/32/64-bit integer, BOOL. These are layout declarations, not decoded values. Rank 0–16 including scalars and zero-size tensors, per-dimension ≤2^48−1, header ≤1 MiB and 4096 tensor descriptors (caller may reduce), depth 8 / scan tokens 100,000, encoded key/string tokens ≤4096 bytes, ≤256 metadata string pairs. Only trailing ASCII spaces; declared metadata is string-to-string. Unknown descriptor fields/types, duplicate decoded keys, non-integer/negative offsets or dimensions, arithmetic overflow, overlap, uncovered intervals, zero-width intervals away from boundaries, malformed or over-budget headers refuse. Positive intervals may arrive in any key order; returned descriptor order follows header traversal. File extent is supplied metadata, not proof of actual file contents, identity, cryptographic integrity or safe-to-load model. No dtype sample interpretation or numerical model operator. Format reference: [SafeTensors specification](https://github.com/safetensors/safetensors#format).

Actual official macOS ARM64 Wang1.1.0 CWANG=0 (compiler SHA above) root and focused test strict ownership clean; four synthetic header cases passed Source VM/WBC/native each 4/4 (zero unsupported), directly affected prior speech test VM3/3. Tiny header-only fixture describes a 1 TiB logical F32 tensor without reading or allocating any weights. No model files/downloads, speech inference, other-platform, GPU, runtime tokenizer, throughput or semantic understanding qualification. See PLAN for local model, voice/emotion, CLI batch and evaluation roadmap.

## Objective audio analysis and caller-reported semantic evidence

`WangTts.AnalyzeQ31` measures a caller-provided, bounded interleaved Q31 PCM buffer: exact frames/sample count, floor duration, peak, saturation endpoints, leading/trailing/longest silence and deterministic Q15 RMS approximation. It does not capture sound or infer speech content, emotion or identity. Use `NewAudioModelResultManifest` then `ValidateAudioModelResultManifest` to record a separately executed local model's reported SpeechToText, Emotion, AudioEvent or authorized VoiceStyleSimilarity result; the last requires explicit matching expected comparison digest. These checks verify only metadata syntax and caller-supplied input/geometry equality, not hashes of real artifacts, consent, identity or inference quality. [Detailed contract and evidence](docs/AudioAnalysis.md). Official Wang 1.1.0 macOS ARM64 CWANG=0: strict ownership 61 functions / 3 modules / zero diagnostics; 4 direct synthetic tests passed each Source VM, WBC and native AOT. One new local package-entry alias consumer also passed Source VM/WBC/native 1/1 each, with package root and entry strict checks clean. No installed-package or other-target proof.

## CPU tensor reference kernels

The package entry exposes `GatherEmbeddings`, `Dense` and `RmsNorm` for small synthetic local inference math. They produce fresh row-major binary64 values with exact extent, explicit logical element budget, Dense work cap, guarded NaN and bounded finite numerical domain, and empty output on refusal. These are scalar reference operations without model loading/execution, GPU acceleration, quantization, semantic understanding or speech synthesis. See [tensor contract](docs/Tensor.md). Actual direct-source Wang1.1.0 macOS ARM64 CWANG=0 ownership check and VM/WBC/native 4/4 each; one separate local package-entry alias fixture also passed VM/WBC/native 1/1 each, package root and entry strict checks clean. No installed remote package or other-platform claim.

## Local acoustic feature reference

`ExtractLogMelFrame` accepts an explicitly bounded window of mono Q31 PCM, applies periodic Hann and radix-2 FFT, then returns normalized one-sided bin power and triangular HTK-spaced natural-log Mel features. Exact time/shape and scratch budgets; explicit geometry and empty-band refusals; no inference, pitch/emotion, real audio or model downloads. This convention is not Whisper/SenseVoice/Qwen Omni frontend compatibility. See [acoustic features](docs/AudioFeatures.md). Actual direct Wang1.1.0 macOS ARM64 CWANG=0 ownership 57/3/0 and four selected cases each Source VM/WBC/native passed. One additional local package-entry alias test also passed VM/WBC/native 1/1 each; root and entry ownership checks clean. No remote install, throughput, semantic quality or other-target claim.

## Model weight windows and activation reference

`PlanWeightWindow` and `DecodeWeightWindow` revalidate SafeTensors prefix/geometry, plan an explicit absolute range under the caller's asserted signed64 file extent and convert caller-owned F32/F16/BF16 little-endian range bytes to exact finite binary64 numeric values; nonfinite encodings and incorrect asserted offsets/extent refuse with no partial output. Maximum selected 1M logical elements / 4MiB F32 raw window, no file/provider access or whole-model allocation. A caller must independently verify actual file identity/size/hash and that bytes came from the requested range. See [model weight window](docs/WeightWindow.md). Direct source Wang1.1.0 macOS ARM64 CWANG=0 ownership clean; 4 synthetic cases each VM/WBC/native passed, including decoded mixed-dtype weights→Gather/Dense and a four-byte final scalar in a logical 1TiB tensor. One additional local package-entry alias fixture passed VM/WBC/native 1/1 each and package root/entry ownership checks clean.

`SoftmaxRows` and `SwiGlu` supply scalar binary64 reference activations (stable max-shift and sign-dependent sigmoid), exact extent/logical budget and NaN/refusal contracts; no attention mask, arbitrary ONNX support, device kernel, quantization or model execution. See [activation contract](docs/Activation.md). Direct source ownership clean; 4 synthetic cases each VM/WBC/native passed. One additional local package-entry alias fixture passed VM/WBC/native 1/1 each and package root/entry ownership checks clean. No installed-package, actual model/audio quality, throughput or other-target qualification.

## Greedy CTC token path decoding

Public entry `GreedyCtcRow`, `CollapseCtcPath`, `DecodeCtcGreedy` handles caller-provided numeric logits or bounded token path IDs, deterministic lowest-ID ties, consecutive-repeat collapse before blank removal, and explicit frame-grid start/end timestamps. Reject invalid shapes, token budgets, NaN/infinities or oversized logits with no partial output. Not actual ASR, tokenizer, text alignment, confidence, identity or semantic inference. See [CTC contract](docs/CtcDecode.md). Actual official Wang 1.1.0 macOS ARM64 CWANG=0: strict14/2/0, four direct synthetic cases each Source VM/WBC/native passed. One additional local package-entry alias consumer also passed VM/WBC/native 1/1 each; package root and entry strict ownership clean. No remote installation or other-platform proof.

## Causal attention and rotary phases

`SelfAttention` computes bounded single-head square Q/K/V scaled dot product, optional causal key admission and stable row softmax with one reused score row. Explicit logical element and work cap, finite shape/score/output domain and no partial result; no quadratic allocated score matrix, arbitrary mask, multi-head/GQA, KV cache, cross-attention, GPU or model compatibility. See [attention contract](docs/Attention.md). `ApplyRotary` applies caller-provided near-unit cosine/sine phases to interleaved or split-half pairs in an even prefix, preserving the remaining tail. It does not generate model-specific phase frequencies, positions or scaled/long-context policies. See [rotary contract](docs/Rotary.md).

Actual official Wang1.1.0 macOS ARM64 CWANG=0: both direct modules strict ownership clean; each four synthetic cases passed VM/WBC/native 4/4. Two additional local public-entry fixtures each passed VM/WBC/native 1/1, package root and fixtures strict ownership clean, no prior direct repeats. No model weights, real speech inference, installed remote package or other-platform qualification.

## Explicit CTC token-table rendering

Public `DecodeCtcText` maps a structurally checked CTC receipt through a caller-provided vocabulary and explicit role table. Literal UTF-8 or opt-in U+2581 metaspace, strict selected byte/output budgets, exact text-byte and frame-grid spans, and distinct caller-reported language/emotion/event/control tags. Nontext tags are not inserted into text; no inferred semantic label, confidence, actual ASR, tokenizer or SentencePiece parity. Raw CRLF/LF preserved. See [CTC text contract](docs/CtcText.md).

Actual official Wang 1.1.0 macOS ARM64 CWANG=0, strict ownership 58 functions/4 modules/0 diagnostics; all four selected direct synthetic cases passed Source VM/WBC/native 4/4 each. One additional local public-entry alias witness passed Source VM/WBC/native 1/1 each; root strict 214 functions/14 modules and entry 215 functions/15 modules, zero diagnostics. No prior direct repeats, remote installation, model or other-target qualification.

## Typed transformer block and cached grouped attention

Construct `TransformerBlock.BlockWeights` using the explicit public module type import; package alias `RunTransformerBlock` executes an actual bounded no-bias single-head pre/post RMSNorm block: Q/K/V Dense, caller RoPE, causal/full attention, attention projection/residual, gate/up Dense, SwiGLU and down projection/residual. Whole-block weight/input/phase shape, aggregate logical intermediates and cumulative term budget are preflighted, any stage refusal returns no partial result. See [Transformer block reference](docs/TransformerBlock.md). The direct official Wang1.1.0 Mac ARM64 CWANG=0 fixture runs a complete tiny two-token block against independent numeric outputs; strict ownership clean, VM/WBC/native each3/3. One additional local package-entry alias fixture passed Source VM/WBC/native 1/1 each; package root and entry strict ownership checks clean (zero diagnostics). This is not a trained model, complete layer stack, actual TTS inference or full Qwen/Index compatibility.

`AttendCachedGrouped` executes bounded CPU grouped-query attention over caller-provided token-major cached K/V rows with explicit past/current causal alignment, grouped-head mapping, stable softmax and one reused scratch row; no cache mutation, lifecycle manager, positional inference, GPU or model execution. See [grouped attention contract](docs/GroupedAttention.md). Direct CWANG=0 Mac ownership clean and four synthetic cases each VM/WBC/native passed (including incremental final-token equality to full causal). One additional local package-entry alias fixture passed Source VM/WBC/native 1/1 each; package root and entry strict ownership checks clean (zero diagnostics). No remote installation, model weights, voice quality, throughput or other-platform proof.

`RunDecoderStack` orchestrates a real bounded pure Wang CPU decoder reference: token Gather, up to 128 ordered caller-owned no-bias single-head layers, final RMSNorm and separate vocabulary Dense logits. Construct `DecoderStack.DecoderGeometry` and `TransformerBlock.BlockWeights` via their explicit public module type imports. Whole-stack shape, logical element and cumulative multiply-add budgets are preflighted; late refusal returns no partial logits. Direct official Wang1.1.0 macOS ARM64 CWANG=0 strict ownership 41/7/0 and three independent synthetic cases VM/WBC/native 3/3 each. One new local package-entry alias fixture passed Source VM/WBC/native 1/1 each; strict package root 228 functions/17 modules and entry 233/18, zero diagnostics. The distinct two-layer one-token fixture checks the independent output and 157-element/68-term budget with budget-minus-one refusal. See [decoder stack](docs/DecoderStack.md). No actual model/tokenizer, weight mapping, generated speech, incremental GQA/KV lifecycle, throughput or other-platform qualification.

## Local agent CLI (planning only)

See [batch CLI contract, examples and native build](docs/BatchCli.md). From the trusted workspace root:

```sh
CWANG=0 wang run cli/Main.wang -- capabilities
CWANG=0 wang run cli/Main.wang -- plan cli/examples/Batch.example.json
CWANG=0 wang build-bin cli/Main.wang --backend native --no-plugins -o build-native
./build-native/wang-tts plan cli/examples/Batch.example.json
```

Use a fresh owned output directory. The CLI performs bounded explicit local manifest planning, rejects unsupported commands/duplicate IDs/bad shapes/budgets atomically, and reports deterministic non-secret condition digests without emitting dialogue or timbre. It has no synthesis/ASR/model execution/network. Actual stock0 Wang 1.1.0 macOS ARM64: 12 focused module executions, nine real source CLI processes, then one local native Mach-O executable build and six direct native processes (success/refusals) with exact source JSON/exit parity. The scratch binary was cleaned; no published executable, installation, other-platform or real speech claim.
