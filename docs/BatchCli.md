# Local agent batch planning, PCM inspection and resume CLI (Wang 1.1.0)

The `plan` command performs bounded planning for character speech jobs using the same public `ValidateVoice` and `AdmitSpeech` contracts as wang-tts. Optional `inspect-pcm` performs objective measurement and byte hashing of explicitly supplied raw PCM; it is not speech generation or semantic analysis. These commands and the read-only resume/reuse checks below do not access a model, authorize a voice, download, launch subprocesses, or write audio. No external tool or model package requirement.

Run from the trusted project/workspace root with an explicitly supplied local manifest path:

```sh
CWANG=0 wang run cli/Main.wang -- capabilities
CWANG=0 wang run cli/Main.wang -- plan cli/examples/Batch.example.json
```

The committed sample is tiny fictional metadata and synthetic dialogue, not model weights, private audio or real speaker consent. No installed executable or binary distribution is included. A standalone native macOS ARM64 build was separately qualified below.

## Manifest

One object with exactly `format: "WangTtsBatch1"`, `maxJobPcmBytes` integer 1..67,108,864, `maxBatchPcmBytes` integer 1..1,073,741,824, `voice`, and `jobs` (1..256). Voice fields: `id, revision, provenance, locale, timbre`. Each job has exactly `id, voiceId, voiceRevision, text, emotion, ratePermille, pitchCents, seed, sampleRate, channels, maxDurationMs`. IDs are exact case-sensitive opaque strings, never output paths. Provenance is a caller declaration, not evidence of rights; callers must independently validate rights/consent before any later generation. All text, locale, prosody, signed nonnegative seed, sample-rate/channel and per-job PCM checks are delegated to the already defined Wang TTS contracts.

The `plan` command reads only the one caller-supplied manifest path through `FileSystem.read_byte_buf_limited` (max 1 MiB, no widening of the runtime filesystem capability). The underlying Wang1.1.0 checked held regular-file reader refuses symlinks, directories and over-limit input, does not promise a filesystem snapshot across concurrent writes, and may require read/traverse permissions. The CLI does not change permissions or roots. Do not use untrusted or concurrently edited manifests. The byte cap bounds accepted input, not process RSS; JSON scan and DOM decoding have additional bounded-by-input allocation.

The strict unique-key lexer checks full UTF-8 JSON framing, nesting depth <=4, <=12,000 tokens, <=16 keys per object and escaped duplicate-key aliases before DOM parsing. Every number must be a JSON integer lexeme within signed int64; floating/exponent or overflowing values refuse. Exact field count/type checks reject unknown or missing fields. No implicit coerced numbers, no ignored extensions. A late invalid job, duplicate exact ID, unsupported voice/locale/emotion, job or aggregate PCM budget refusals discard the complete plan (no partial rows). Projected max PCM bytes are geometry bounds, not memory allocations or actual duration predictions.

## Output and evidence

`capabilities` emits one compact JSON object, declaring planning available and synthesis/ASR/model execution/network false. `plan` emits one compact JSON line with `format: "WangTtsBatchPlan1"`, `ok`, fixed `code`, zero-based `jobIndex` (-1 for whole-manifest/success), `projectedPcmBytes`, and ordered `jobs`. On failure, exit 2, zero projected PCM bytes, empty jobs (and no source path/body/raw runtime error in the JSON). Usage or read refusal uses the same schema. On success exit 0. Each row contains only `jobId, conditionSha256, maxFrames, maxPcmBytes`. IDs may themselves disclose caller-provided metadata; no text or timbre is emitted.

Condition digest is lowercase SHA-256 of compact JSON array UTF-8 using the fixed `WangTtsCondition1` field order: format, voice ID, voice revision, provenance, locale, timbre, text, emotion, rate permille, pitch cents, seed, sample rate, channels, max duration ms. Job ID and budget are deliberately excluded because they are not synthesis conditions. Source JSON formatting/key ordering is irrelevant. Distinct job IDs can share a condition digest. The digest is not a secret, content confidentiality, authorization, output artifact hash, real provider identity, reproducibility of synthesis, or proof of consent. Low-entropy text may be guessed; do not publish confidential fingerprints. Future engine/model artifact identity must be independently bound when actual inference exists.

## Focused tests

`tests/BatchPlan.test.wang`: four small deterministic cases (exact canonical Unicode and >2^53 seed digest; atomic late duplicate/budget/unknown emotion; malformed/duplicate escaped-key/invalid integers/closed shape/over-limit/empty jobs; truthful capabilities). Actual official Wang 1.1.0 macOS ARM64 CWANG=0: strict test 242 functions/18 modules and CLI 342 functions/20 modules, both zero diagnostics. All four selected direct synthetic cases passed Source VM/WBC/native 4/4 each (12 executions). An additional nine genuine source CLI processes (`wang run cli/Main.wang -- ...`) passed exact single-line JSON and exit checks: capabilities and the committed manifest exit 0; malformed JSON, 1 MiB+1 input, duplicate ID, unsupported locale, late batch-budget failure, missing input and unsupported command exit 2, with empty plans. Independent Python compact Unicode digest matched both successful rows, each projecting 1,600 frames/6,400 bytes (total 12,800). All 14 selected commands had empty stderr; no unexpected files remained and owned scratch was removed. The initial R1 strict fixture-only parse failure was corrected by using raw JSON literal fragments; no test executed before correction. This paragraph records source CLI process and native module-test evidence; the separately qualified local native executable is recorded below. No installed/remote package, other-target, model/voice/device or throughput qualification. No earlier tests rerun.

## Build and run a standalone local native CLI

From the trusted project root, select a fresh caller-owned output directory:

```sh
CWANG=0 wang build-bin cli/Main.wang --backend native --no-plugins -o build-native
./build-native/wang-tts capabilities
./build-native/wang-tts plan cli/examples/Batch.example.json
```

The second form runs the actual emitted executable directly, without the Wang interpreter or a shell inside the application; keep the trusted project/workspace root as the current directory so its explicit manifest path resolves within that root. The demonstrated filename is the package name on macOS ARM64, not an assumed other-platform path. Remove only your own disposable output directory after use. No installation, PATH modification or published binary asset is required or implied.

Actual scoped native receipt at source `d55d0f591eb491676ccf4a4f69c67381c928a2b8`, official Wang 1.1.0 macOS ARM64 compiler SHA256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`, CWANG=0, plugins off, one build exit 0. Output was `build-native/wang-tts`, Mach-O 64-bit ARM64 executable (CPU 0x0100000c, file type MH_EXECUTE), 365,936 bytes, SHA256 `4e4033fe292d19f465cf0fe820d775947999bc1b863e6cdbaff49fb8f279af4b`, 21 modules. This is one measured output hash, not a reproducible-build guarantee.

Six direct native process checks passed: capabilities and the committed synthetic manifest exit 0; duplicate ID, 1 MiB+1 file, late batch cap and an unsupported synthesis command exit 2. Each emitted JSON stdout was byte-for-byte identical to its earlier source CLI receipt; all seven commands (build + six processes) had empty stderr. Only owned scratch inputs/outputs were used; no unexpected files or retained binary. The earlier 12 module tests and nine source CLI processes were not repeated. No installed or distributed executable, other-platform build, real speech synthesis, model inference, provider, device or performance claim.

## Objective PCM artifact inspection

The optional `inspect-pcm <batch-manifest> <job-id> <q31-pcm-file> <silence-abs-q31>` command binds a caller-supplied explicit local raw PCM artifact to the admitted plan row, verifies its byte geometry/limits and hashes exact bytes, then emits objective Q31 measurements. It does not prove that the artifact was generated by the requested voice or text, nor semantic correctness. See [PCM inspection contract](PcmInspection.md). The CLI capability object adds `inspectPcm` and `maxPcmInspectionBytes`; previously documented planning and unavailable model capabilities are unchanged. Actual new scope: three direct cases each passed Source VM/WBC/native 3/3, eight actual source CLI processes, one native build and six direct native processes (five exact source parity including capabilities and one prior plan compatibility). Original prior receipts above remain historical; no prior module/source CLI suite repeated. See [PCM inspection actual receipt](PcmInspection.md#focused-tests). No distribution/install/real speech claim.

## Batch lifecycle checkpoint and exact artifact reuse

Use `resume <manifest> <checkpoint> <expected-producer-sha256>` to classify explicit bounded checkpoint rows; matching metadata only returns `ArtifactCheckRequired`, never verified. `verify-reuse <manifest> <checkpoint> <expected-producer-sha256> <job-id> <explicit-q31-file>` admits the current exact job and producer namespace, then verifies actual raw bytes, SHA256 and PCM geometry against the checkpoint. Read-only, no automatic checkpoint writes, generation or model/provider proof. See [resume/reuse contract and synthetic checkpoint](ResumeCli.md). Capability object adds `resume`, `verifyReuse`, `maxCheckpointBytes`. Existing plan/inspect commands unchanged. Actual new scope: three direct cases each Source VM/WBC/native 3/3, nine real source CLI processes, one native build and seven direct native processes (six exact source parity including capabilities plus one prior inspect compatibility). No previous suite repeats; no persistent cache publication or model/speech/installed binary claim. See [actual resume receipt](ResumeCli.md#focused-tests).

## Record an explicit artifact into a checkpoint candidate

Use `record-artifact <manifest> <checkpoint> <expected-producer-sha256> <expected-checkpoint-sha256> <job-id> <expected-prior-record-sha256-or-none> <explicit-q31-file>` to produce a canonical next-checkpoint text and prior/new raw hashes for caller-managed CAS. Validates exact prior raw checkpoint and record identity/current batch before explicit held PCM inspection. No hidden writes, no provider/voice authorization or model inference. See [record-artifact contract and example](CheckpointRecord.md). Capabilities add `recordArtifact`; prior commands unchanged. Actual new scope: four direct cases each Source VM/WBC/native 4/4 (12), seven real source CLI processes, one native build and seven native processes (six exact source parity plus existing verify-reuse on a new caller-owned scratch candidate). Original checkpoint unchanged; no hidden writes, prior suite repeats, distributed/installed binary or model claim. See [actual record receipt](CheckpointRecord.md#focused-tests).

## Objective and caller-reported evaluation evidence

Use `evaluate <manifest> <job-id> <pcm-file> <silence-threshold> <descriptor-file> <expected-task> <expected-model-sha256> <output-artifact-file> [comparison-pcm-file]` for actual objective PCM metrics and exact bounded caller-reported artifact binding (comparison path only for VoiceStyleSimilarity). Semantic verdict always Unknown and independentModelExecuted false: no model inference, trust in reported labels/confidence, content parsing or model authentication. See [evaluation evidence contract and synthetic descriptor](EvaluateCli.md). Capabilities add evaluateEvidence and descriptor/artifact caps; prior commands unchanged. Actual new scope: four direct cases each Source VM/WBC/native 4/4 (12), nine real source CLI processes, one native build and six direct native exact source JSON/exit parity checks. All semantic results remain Unknown, no model execution or trusted label/confidence. See [actual evaluation receipt](EvaluateCli.md#focused-tests). No prior suite repeat or published/installed binary claim.
