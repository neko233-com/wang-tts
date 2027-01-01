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
