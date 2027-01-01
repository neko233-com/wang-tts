# Local batch resume and exact artifact reuse checks

Two read-only agent CLI commands extend the existing strict batch planning and PCM inspection path:

```sh
CWANG=0 wang run cli/Main.wang -- resume cli/examples/Batch.example.json cli/examples/Resume.example.json aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
CWANG=0 wang run cli/Main.wang -- verify-reuse cli/examples/Batch.example.json cli/examples/Resume.example.json aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa one path/to/owned.q31
```

The native local CLI (see [Batch CLI](BatchCli.md)) uses the same arguments directly without `wang run`. The sample is synthetic receipt metadata from previously tested four numerical PCM samples, not real audio; the repeated `a` producer digest is a fictional namespace solely for the example. Do not use it for a real model. The physical PCM file is not bundled. Both commands require explicit caller-approved paths in the trusted workspace root. No automatic path lookup from a job ID/checkpoint, filesystem writes, scheduling synthesis, downloading or model execution.

## Checkpoint metadata

The caller creates/owns the local checkpoint from their previously inspected/authorized artifacts. The read-only `record-artifact` command can produce an explicit next-checkpoint candidate after separate CAS and actual PCM checks (see [record artifact](CheckpointRecord.md)); the caller still owns persistence. No CLI command persists or edits the checkpoint. The record-artifact actual lifecycle witness also verified the new caller-created scratch candidate with existing native `verify-reuse`; the original checkpoint remained exact. See [actual record receipt](CheckpointRecord.md#focused-tests). Exact object fields:
- `format: "WangTtsResume1"`
- `producerSha256`: exact lowercase SHA256 of a caller-chosen, independently verified producer/model/config/contract namespace (the CLI cannot establish producer identity, license, artifact correctness or actual provenance). Pass the expected digest independently on the command line.
- `records`: 0..256 array, each object exactly `jobId`, `conditionSha256`, `pcmSha256`, `pcmBytes`. Extract these four fields from the existing inspected artifact receipt. Digests must be lowercase hexadecimal SHA256, job IDs are case-sensitive ASCII opaque values (not paths); no duplicate exact job ID. PCM byte count 4..1,048,576, multiple of four. No embedded audio/path/credentials or arbitrary extra fields. Keep inputs stable while reading.

Manifest and checkpoint are each held regular-file reads capped at 1 MiB under existing sandbox permissions; strict duplicate-key JSON, bounded depth/tokens/key count, exact signed decimal int64 check and closed object shapes. A malformed or duplicate late record atomically refuses the complete resume plan. Limits bound logical bytes, not RSS. A producer digest mismatch refuses the entire checkpoint; never guess equivalence between producer namespaces or treat the hash as authentication/authorization.

## Resume plan

Output is one structured JSON line: `WangTtsResumePlan1`, `ok,code,producerSha256,plannedCount,pendingCount,staleCount,artifactCheckRequiredCount,orphanedCount,jobs`. Successful status rows remain in current admitted manifest order:
- `Pending`: no prior exact job ID record.
- `StaleCondition`: old condition differs from the current exact fingerprint.
- `StaleExtent`: same condition, but prior declared PCM extent exceeds current projected max or has wrong channel alignment.
- `ArtifactCheckRequired`: matching metadata only, **not verified**. Row includes expected raw PCM SHA and byte count for explicit inspection; the other states carry no prior artifact identity.

Old checkpoint-only IDs count as orphaned records and never enter the current plan. Do not silently reuse stale/pending/orphan metadata. A valid metadata plan exits 0 independent of candidate count, failure exits 2 with empty jobs/zero counts/empty producer identity. Result rows include current exact condition and max PCM bytes, not dialogue, timbre, raw input or file paths. IDs/hashes may still disclose metadata; do not expose confidential values.

## Verify reuse of one explicit artifact

Only a current `ArtifactCheckRequired` row may proceed to read a PCM path supplied independently on the command line. The checked regular-file read cap is *exactly* the expected bytes (at most 1 MiB); too large or unreadable refuses, short bytes or digest mismatch refuses. Valid bytes are then rechecked against the current admitted geometry and actually SHA256 hashed via existing pure `InspectPcm` (threshold 0), not merely compared as text metadata. Success `WangTtsArtifactReuse1` carries only exact job ID, producer namespace, condition digest, observed matching PCM hash/byte count, and `ok=true/code=""`. Failure exits 2 with fixed code, all identities empty and zero bytes. No partial receipt.

This result establishes byte identity and geometry against the caller's checkpoint at inspection time. It is not synthesis, speech accuracy, voice identity, model/provider authentication, consent, authorization to reuse, durable cache write, immutable filesystem snapshot or proof of cache hits across independent engines. The caller independently establishes producer and rights, owns persistence/rescheduling, and should revalidate stable owned files as needed. No hidden writes or implicit path traversal.

## Focused tests

Three tiny synthetic direct cases: exact ordered current/pending/stale/check-required/orphan states and counts; actual 16 raw Q31 bytes matching declaration and mismatching content/length/current condition; malformed/duplicate escaped-key/producer mismatch/integer/late record atomic negative. Actual official Wang 1.1.0 macOS ARM64 CWANG=0, exact base c8fc9002f8b4bba0b10ceb105bec368501d15072 plus inspected source. Strict test 385 functions/24 modules and CLI 389/25, zero diagnostics. Three new direct synthetic cases each passed Source VM/WBC/native 3/3 (nine executions). Nine genuine source CLI processes passed: ordered metadata resume (one candidate needing actual checks, one pending); verified 16-byte synthetic PCM SHA256 5cb7baa923255955557c7cac84344f69c551c8aa6102560dac677736f9713e7b; duplicate checkpoint, producer mismatch, changed same-length content, 17-byte artifact over an exact 16-byte cap, stale/pending with absent PCM path refusal before artifact read, and additive capabilities. One native build (plugins off) emitted Mach-O ARM64 MH_EXECUTE `build-native/wang-tts`, 398,960 bytes, SHA256 2adef344f97583c4fb34d07ee43d7e75528587cc80d92e3ecfcc58458675b21c, 25 modules. Seven direct native processes passed: resume, verify-reuse, changed content, over expected size, stale-before-read and capabilities each matched earlier source JSON bytes and exit exactly; one necessary prior inspect-pcm command matched its archived output/exit. All 22 selected commands had empty stderr, no unexpected files, owned scratch/binary removed. No prior module/CLI suite repeats, published or installed binary, other-platform, persistent cache, genuine speech/voice/model or semantic assessment claim. No real voice or model data.
