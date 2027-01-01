# Local agent batch planning CLI (Wang 1.1.0)

This source CLI performs bounded **planning only** for character speech jobs, using the same public `ValidateVoice` and `AdmitSpeech` contracts as wang-tts. It does not synthesize, analyze, access a model, authorize a voice, download, launch subprocesses, or write audio. No external tool or model package requirement.

Run from the trusted project/workspace root with an explicitly supplied local manifest path:

```sh
CWANG=0 wang run cli/Main.wang -- capabilities
CWANG=0 wang run cli/Main.wang -- plan cli/examples/Batch.example.json
```

The committed sample is tiny fictional metadata and synthetic dialogue, not model weights, private audio or real speaker consent. No installed executable or distribution is claimed by this source entrypoint.

## Manifest

One object with exactly `format: "WangTtsBatch1"`, `maxJobPcmBytes` integer 1..67,108,864, `maxBatchPcmBytes` integer 1..1,073,741,824, `voice`, and `jobs` (1..256). Voice fields: `id, revision, provenance, locale, timbre`. Each job has exactly `id, voiceId, voiceRevision, text, emotion, ratePermille, pitchCents, seed, sampleRate, channels, maxDurationMs`. IDs are exact case-sensitive opaque strings, never output paths. Provenance is a caller declaration, not evidence of rights; callers must independently validate rights/consent before any later generation. All text, locale, prosody, signed nonnegative seed, sample-rate/channel and per-job PCM checks are delegated to the already defined Wang TTS contracts.

The CLI reads only the one caller-supplied path through `FileSystem.read_byte_buf_limited` (max 1 MiB, no widening of the runtime filesystem capability). The underlying Wang1.1.0 checked held regular-file reader refuses symlinks, directories and over-limit input, does not promise a filesystem snapshot across concurrent writes, and may require read/traverse permissions. The CLI does not change permissions or roots. Do not use untrusted or concurrently edited manifests. The byte cap bounds accepted input, not process RSS; JSON scan and DOM decoding have additional bounded-by-input allocation.

The strict unique-key lexer checks full UTF-8 JSON framing, nesting depth <=4, <=12,000 tokens, <=16 keys per object and escaped duplicate-key aliases before DOM parsing. Every number must be a JSON integer lexeme within signed int64; floating/exponent or overflowing values refuse. Exact field count/type checks reject unknown or missing fields. No implicit coerced numbers, no ignored extensions. A late invalid job, duplicate exact ID, unsupported voice/locale/emotion, job or aggregate PCM budget refusals discard the complete plan (no partial rows). Projected max PCM bytes are geometry bounds, not memory allocations or actual duration predictions.

## Output and evidence

`capabilities` emits one compact JSON object, declaring planning available and synthesis/ASR/model execution/network false. `plan` emits one compact JSON line with `format: "WangTtsBatchPlan1"`, `ok`, fixed `code`, zero-based `jobIndex` (-1 for whole-manifest/success), `projectedPcmBytes`, and ordered `jobs`. On failure, exit 2, zero projected PCM bytes, empty jobs (and no source path/body/raw runtime error in the JSON). Usage or read refusal uses the same schema. On success exit 0. Each row contains only `jobId, conditionSha256, maxFrames, maxPcmBytes`. IDs may themselves disclose caller-provided metadata; no text or timbre is emitted.

Condition digest is lowercase SHA-256 of compact JSON array UTF-8 using the fixed `WangTtsCondition1` field order: format, voice ID, voice revision, provenance, locale, timbre, text, emotion, rate permille, pitch cents, seed, sample rate, channels, max duration ms. Job ID and budget are deliberately excluded because they are not synthesis conditions. Source JSON formatting/key ordering is irrelevant. Distinct job IDs can share a condition digest. The digest is not a secret, content confidentiality, authorization, output artifact hash, real provider identity, reproducibility of synthesis, or proof of consent. Low-entropy text may be guessed; do not publish confidential fingerprints. Future engine/model artifact identity must be independently bound when actual inference exists.

## Focused tests

`tests/BatchPlan.test.wang`: four small deterministic cases (exact canonical Unicode and >2^53 seed digest; atomic late duplicate/budget/unknown emotion; malformed/duplicate escaped-key/invalid integers/closed shape/over-limit/empty jobs; truthful capabilities). Actual official Wang 1.1.0 macOS ARM64 CWANG=0: strict test 242 functions/18 modules and CLI 342 functions/20 modules, both zero diagnostics. All four selected direct synthetic cases passed Source VM/WBC/native 4/4 each (12 executions). An additional nine genuine source CLI processes (`wang run cli/Main.wang -- ...`) passed exact single-line JSON and exit checks: capabilities and the committed manifest exit 0; malformed JSON, 1 MiB+1 input, duplicate ID, unsupported locale, late batch-budget failure, missing input and unsupported command exit 2, with empty plans. Independent Python compact Unicode digest matched both successful rows, each projecting 1,600 frames/6,400 bytes (total 12,800). All 14 selected commands had empty stderr; no unexpected files remained and owned scratch was removed. The initial R1 strict fixture-only parse failure was corrected by using raw JSON literal fragments; no test executed before correction. This is source CLI process and native module-test evidence only, not a built/installed native CLI, remote package, other-target, model/voice/device or throughput qualification. No earlier tests rerun.
