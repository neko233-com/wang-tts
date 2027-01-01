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
