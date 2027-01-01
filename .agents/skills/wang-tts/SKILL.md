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
