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

## Independent SenseVoiceSmall INT8 reference (2027-01-01)

A second, optional developer experiment used an external native ARM64 CPU runtime to observe language, transcript, speech-event and emotion-token output. The experiment does not qualify a WangTts or Wang backend, and neither it nor the Whisper reference changes the `evaluate` contract.

- [Successful manual run 53130869991](https://github.com/neko233-com/wang-tts/actions/runs/53130869991), attempt 1, job 164526864654; [exact workflow source](https://github.com/neko233-com/wang-tts/blob/fc9e74609ef7ae5077584b623ff00b328e87b080/.github/workflows/optional-sensevoice-macos-reference.yml), Git blob `2f46409a61496f90d106bc9484580fa8fbe21aa0`. One standard hosted macOS ARM64 runner, 7,516,192,768 bytes reported RAM; one CPU-only inference batch, one requested runtime thread. Native external CLI help succeeded before model acquisition.
- The two input files contain the same original sentence: **I found the little blue lantern.** Stock Samantha was already installed on the disposable runner; file-only synthesis used requested rates 150 and 200, not a microphone or audio device. These are two delivery variants, not labelled emotions or actor performances.
- Both inputs were independently validated as mono 16,000 Hz PCM16LE WAV. Original PCM and model input PCM were byte-identical for each variant; no resampling, model input frame n equals original frame n. The external runtime uses its own model feature frontend; generic WangTts Hann/HTK features are not claimed to reproduce that frontend.

| Variant | Frames / duration | Raw language | Raw emotion | Raw event | Transcript |
|---|---:|---|---|---|---|
| Rate 150 | 28,707 / 1.7941875 s | `<\|en\|>` | `<\|EMO_UNKNOWN\|>` | `<\|Speech\|>` | i found the little blue lantern |
| Rate 200 | 19,325 / 1.2078125 s | `<\|en\|>` | `<\|EMO_UNKNOWN\|>` | `<\|Speech\|>` | i found a little blue lantern |

The two-row batch exited 0 in 1.899 seconds (wall time including startup; not a throughput benchmark). The exact pinned SenseVoice converter exposes language, emotion and event tokens; it does not expose emotion confidence. Both results therefore retain **emotion confidence: null** and the raw unknown label. The second transcript substitutes one word; the experiment shows real external speech recognition and a speech-event label, not verified emotion recognition, speaker identity, acting quality, or an independent quality score. No four-class accuracy, probability distribution, or real-world WER claim follows from these two synthetic files. For any future emotion evaluation, use original synthetic expressive material or explicitly licensed acted samples with known consent, and independently assess results; never infer true emotion from speech rate alone or clone an actor without permission.

### Exact measurement custody and license

- [Official sherpa-onnx v2.0.4 external runtime](https://github.com/k2-fsa/sherpa-onnx/releases/tag/v2.0.4), signed source commit `4d40f91e0ddedf4bc7937aee5a2ca5862785a745`; release asset 855153528, `sherpa-onnx-v2.0.4-osx-arm64-shared-no-tts.tar.bz2`, 30,081,908 bytes, SHA-256 `3cc8adbcccd438e6246c830ad27dff1bae7606fe83353a0af513b4c920dda824`. Bounded extraction: 41 members, 109,402,837 regular bytes, zero symlinks. Executed native Mach-O ARM64 CLI: 4,630,736 bytes, SHA-256 `2a7b3d23f79fb27260150afdaac03b8ed0675c3e49943fdcc9ab9e82efc2dc2e`. Runtime source Apache-2.0; bundled third-party terms separate.
- [Pinned maintainer-converted SenseVoiceSmall INT8 ONNX weights](https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/blob/6a65851692da9706cbddfac66ea9b96ebb1dee21/model.int8.onnx): 239,233,841 bytes, SHA-256 `c71f0ce00bec95b07744e116345e33d8cbbe08cef896382cf907bf4b51a2cd51`. Tokens from the same revision: 315,894 bytes, SHA-256 `f449eb28dc567533d7fa59be34e2abca8784f771850c78a47fb731a31429a1dc`, Git blob `2cfc92fc2ff26aaa690b7c01fd96b41109413881`. The conversion is not the original floating-point checkpoint.
- SenseVoiceSmall by FunAudioLLM / FunASR, Alibaba Group ([original model](https://huggingface.co/FunAudioLLM/SenseVoiceSmall), [separate FunASR model license v1.1 and upstream clarification](https://github.com/QwenAudio/SenseVoice/blob/main/MODEL_LICENSE.md), reviewed license Git `d04eff8b8e47ce45412c72a6f8a1e34dd5be780d`). Model use is subject to the separate model agreement and attribution/model-name requirements, not the code's MIT license. No weight, vocabulary, runtime or audio redistribution.
- Variant 150 WAV 61,510 bytes, SHA-256 `7d54ec8a35d1a4a09d7cc21e234786cac66b283537407b3c7591df75a2f49608`; identical original/model PCM 57,414 bytes, SHA-256 `73afb960fc601709afcf30dbec69ad12e858625a36395d7cd6affda5b1d8a299`.
- Variant 200 WAV 42,746 bytes, SHA-256 `b8f27a722b9d8df8eece5fcf8fa87ced3186ffc3e3f78cc73ed7f6223524af6f`; identical original/model PCM 38,650 bytes, SHA-256 `7f8e36f17650569ccecac1ff2f929f782484952a5b8069d4275623240239814e`.
- Actual batch stdout 638 bytes, SHA-256 `86dc15cedc05214778009227cbfc45939fb8f51cc87b4a7dc5155acd64844042`; stderr 3,698 bytes, diagnostic-only SHA-256 `df9076959965711b79efcc07c14088287b55c1ad9f8b60c9d7524a2ece666c86`. Exact result order follows the pinned upstream CLI positional WAV order.
- Compact run artifact ID 18398710752: ZIP 2,494 bytes, SHA-256 `7e8b0d9f9a0bf372be9827f258cced69339733a4dbb716e7ee27365b4b761f33`; raw JSON 5,537 bytes, SHA-256 `7236914e01088b4155d5919042d378b8ec6f448b0b4463501666740da6adf4f7`. Seven-day original artifact retention; measured identities retained here. Peak observed logical scratch 379,138,736 bytes, cap 805,306,368 bytes; exact scratch cleanup true. Trusted direct command and pipe closure observed; disposable hosted runner teardown remains the outer boundary, not a general descendant-supervision guarantee.

The independent external model was executed only on the hosted runner. No user audio, model files, synthetic WAV or native binary was uploaded or installed, no persistent dependency was introduced, and no automatic model download or product fallback was enabled. The existing `evaluate` output still correctly reports `semanticVerdict: Unknown` and `independentModelExecuted: false` for caller-reported evidence.
