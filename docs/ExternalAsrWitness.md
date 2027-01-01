# Optional external ASR developer reference

This is a developer-only independent speech-recognition witness, **not** a Wang-native model backend, application dependency, or speech-synthesis feature. The public `wang-tts` `evaluate` command still measures objective caller audio and binds caller-reported evidence; its semantic result remains `Unknown` and `independentModelExecuted: false`. The independent model execution below happened only in a separate optional desktop-hosted reference workflow.

## Reproduce the isolated witness

The reviewed manual-only [GitHub Actions workflow](https://github.com/neko233-com/wang-tts/blob/75ca576af334ebddacd88642f723b9318fb809f8/.github/workflows/optional-whisper-asr-macos-witness.yml) targets the standard hosted `macos-15` ARM64 runner; dispatch only from the trusted public main branch with its exact reviewed commit entered as `expected_head`. No repository checkout of untrusted code, user microphone, user voice, playback, arbitrary sample, model cache, runtime install, or hidden application dependency is involved.

The workflow requires an already installed stock Samantha voice, creates one original synthetic phrase in an owned local WAV file, and checks 16 kHz mono signed 16-bit PCM. It then fetches a pinned official whisper.cpp source commit, verifies the entire checked-out raw source manifest, builds only the CPU `whisper-cli` target with one worker, and acquires the fixed official tiny multilingual model only after the actual native ARM64 binary is checked. The model download is pinned to its exact original URL, one verified official HTTPS CDN redirect, length, SHA-256 and SHA-1. The output is one bounded local inference and a compact JSON measurement receipt; no raw speech, model weights, native binary or other artifacts are uploaded. Owned scratch is cleaned, with a monitored logical scratch bound rather than a kernel disk quota. If stock speech, source, build, model or inference fails, stop instead of relaxing the admission checks.

## Measured result

[Run 53128255448](https://github.com/neko233-com/wang-tts/actions/runs/53128255448), attempt 1, job 164518685341, completed successfully on 2027-01-01. The phrase was authored for this witness; it is not user or actor audio.

| Field | Actual |
| --- | --- |
| Original spoken phrase | The blue lantern glows beside the river. |
| External Whisper transcript | the blue lantern glows beside the river. |
| Normalized word edit distance | 0 of 7 words |
| WER for this one fixture | 0% |
| Actual input | 31,587 frames, mono PCM16LE, 16,000 Hz (1.9741875 seconds) |
| Actual external CPU inference | 1.706 seconds wall-clock for the single CLI process, exit zero, empty stderr |
| CPU build | 56.505 seconds, one worker, native ARM64 Mach-O |
| Observed maximum logical scratch | 126,271,089 bytes; owned scratch cleanup confirmed |

Word comparison uses ASCII lowercase alphanumeric tokens with punctuation omitted. The transcript was not given to the model as a prompt. This is one synthetic English fixture, not a corpus benchmark, performance guarantee, emotion/speaker-identity assessment, pronunciation or acting-quality rating, multilingual quality measurement, general WER, real-world voice result, or demonstration of Wang-native inference.

## Exact provenance

- Workflow commit: `75ca576af334ebddacd88642f723b9318fb809f8`; workflow raw Git blob `e1fd2a1ea83ca65f7ae55593eff65ccd838065d7`.
- [Whisper.cpp v1.8.3 official source](https://github.com/ggml-org/whisper.cpp/commit/2eeeba56e9edd762b4b38467bab96c2517163158): GitHub verified signed commit `2eeeba56e9edd762b4b38467bab96c2517163158`, tree `bf7b7a4e4069deee36b64787b76dc21750f3c898`, full manifest SHA-256 `073629276788101c7022fada06f5280462742bf3def0fdca323b621cb30ae94d`, 1,423 raw files / 30,079,227 bytes. The actual native Mach-O CLI was 2,187,032 bytes, SHA-256 `7e707a311cda758f892c9aa610be243b6ad6ac43dcf9b90c3dc8e45de4a95619`; this built binary was removed, not distributed.
- [Official converted multilingual tiny weights](https://huggingface.co/ggerganov/whisper.cpp/blob/fb5ed9369c26eaf08392504d8446da431e0fffb9/ggml-tiny.bin): 77,691,713 bytes, SHA-256 `be07e048e1e599ad46341c8d2a135645097a538221678b7acdd1b1919c6e1b21`, SHA-1 `bd577a113a864445d4c299885e0cb97d4ba92b5f`. [OpenAI Whisper](https://github.com/openai/whisper) releases code and weights under MIT. The model was removed after the isolated witness, not included in WangTts.
- WAV: 67,270 bytes, SHA-256 `5fde22dce78a39686bb2ec989d77ca08a852c5b4160e3be1fa15a4651910b5f5`; original PCM and model input PCM exactly identical, 63,174 bytes, SHA-256 `7bd6576a979dd41aed8494184bd6be05b8cc372792b8fa9f49b83be72b9379bf`. No resampling; model frame n equals original frame n.
- Actual stdout: 42 bytes, SHA-256 `928c7ba3e47fd3c163d37514f03088aa7abe7d6379d9cd8322d0a2e98749be21`.
- Compact run artifact ID 18396817676: ZIP 2,042 bytes, SHA-256 `9a657c2368a71f02b5e1fe472def2acd3ee7b0d02b2a2871e116ca58631c3067`; raw JSON 6,006 bytes, SHA-256 `655475285d7e5867b614b8c1a0c9eb11904e7c9289cefaf3cf6c1a33fadfb543`. Its original retention is seven days; the measured identities above remain documented even after the artifact expires.

Earlier optional Windows stock SAPI attempts refused or timed out before any model acquisition. The earlier Mac run proved valid synthetic PCM and native CPU compilation but rejected the then-unrecognized model CDN redirect before acquisition; the successful run narrowly pinned the observed official CDN host/path and linked metadata without weakening weight hashes. These are separate developer experiments, not user machine or product runtime limitations.

## Integration boundary

This external reference can guide a future optional caller-owned executable adapter, but it is **not** an implemented WangTts backend. Current Wang 1.1.0 `OperatingSystem.exec` has no deadline and is not a bounded process supervisor. Do not substitute it, an external shell, or an unbounded child process for a verified local backend. A future additive bounded process API must provide true host-owned deadline, independent stdout/stderr limits, explicit argument/cwd/environment handling and genuine cleanup outcomes on each supported platform. Until such a supported adapter exists, `evaluate` preserves its original independent-model-negative semantic contract. No automatic download, fallback inference, or new application permission is enabled.
