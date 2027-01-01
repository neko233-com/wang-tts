# External Mandarin fictional-character reuse witness

This is a deliberately bounded developer-only reference on an isolated public free Linux x64 runner using official pinned Qwen3-TTS external Python/CPU inference. It is evidence of an **original adult fictional prompt-defined Mandarin voice and two subsequent intelligible cloned lines using one reusable conditioning**, not Wang-native production inference, real-time speech, human identity verification, validated acting/emotion or broad quality.

Run [53140748332](https://github.com/neko233-com/wang-tts/actions/runs/53140748332), exact workflow main `f806fcc68df9170411b8201e25e307d1a0b9cbd4`, completed successfully. Artifact 18402241436 compact ZIP 9,247 bytes SHA-256 `63f3a5a5223bfa61fd2d744546ea3bd80658777d4aa591dc9a7a67c6b407cb7e`; raw receipt 30,291 bytes SHA-256 `f46321389036deb0c4c7ecef434de10f08301bc44205f81bb5381f32cec711b1`. The receipt has no raw voice recordings, embeddings, checkpoint weights, decoded transcript or tokens; generated voice and model files were removed with owned scratch. No real person reference or actor imitation was used.

## Model pipeline

- Official Qwen3-TTS source commit `022e286b98fbec7e1e916cb940cdf532cd9f488e`, VoiceDesign 1.7B revision `5ecdb67327fd37bb2e042aab12ff7391903235d3`, then Base 0.6B revision `5d83992436eae1d760afd27aff78a71d676296fc`. Each model listed exact raw hashes in the receipt. External code/model licenses must remain independently tracked.
- VoiceDesign authors one original adult fictional Mandarin character, with a separate intentionally distinct original adult fictional foil speaking the same reference words. Model process terminated; Design root removed before Base acquisition, four exact raw codec files (682,295,738 bytes) reused.
- Independent multilingual Whisper tiny revision `169d4a4341b33bc18d8881c4b69c2e104e1cc0af` recognizes the reference before Base weights are acquired. Gate: 3–10 seconds, RMS at least 0.005, zero clipping, final EOS, and no more than 3 character edits out of 23.
- Base prepares one reusable reference conditioning in 473 ms and generates two different short lines. No per-line speaking-style instruction is supported by this Base path. Reference and output PCM inputs were independently resampled to 16 kHz for ASR; Unicode NFC then punctuation category P and whitespace removal only, no silent simplified/traditional conversion.
- Sampled official defaults with seed 233 per line, CPU float32, two compute threads; 24 kHz output PCM. This is not bitwise reproducibility or native Hi-Res certification.

## Actual selected evidence

| Output | Waveform duration | Independent CER | RMS / peak | Codec groups × 16 | CPU generation |
|---|---:|---:|---:|---:|---:|
| Original reference | 6.880 s | 0/23 | 0.089008 / 0.505888 | 86 | 42.822 s |
| Distinct foil | 8.000 s | 0/23 | 0.052982 / 0.409783 | 100 | 50.341 s |
| Reused-conditioning line 1 | 2.800 s | 0/9 | 0.070380 / 0.441315 | 35 | 17.102 s |
| Reused-conditioning line 2 | 2.560 s | 0/7 | 0.077532 / 0.414275 | 32 | 17.161 s |

All four report one terminal EOS and zero clipped frames/consecutive identical codec groups. Both later lines met their individual signal, CER (maximum one edit) and terminal EOS checks, and `both_lines_accepted` is true. These are four specifically measured utterances, not an aggregate accuracy distribution.

An independent CAM++ synthetic-voice cosine proxy (pinned converted model SHA-256 `e6af4d4c444f3dab01d991bb9b7d5af98eb979e329f6c8880a19d5553561ed25`, CPU, 192-dimensional output) measured reference/clone1 0.929752, reference/clone2 0.893933, clone1/clone2 0.859822, reference/foil 0.377369, clone1/foil 0.346950, clone2/foil 0.354548. The selected relative contrast proxy passed; this is not a calibrated universal threshold, human identity proof, biometric use or prompt-adherence score. No embeddings are published.

VoiceDesign load 2.316 s and peak process RSS 11,712,316 KiB; Base load 1.521 s and peak process RSS 5,825,300 KiB; sampled cap 12,582,912 KiB (not kernel-enforced isolation). Owned logical high-water 6,239,204,368 bytes, cleanup true. Base line generation took 6.11× and 6.70× waveform duration on this CPU configuration, excluding load and conditioning. Fresh memory/disk admission and exact per-file digests preceded model use; the selected Python socket audit is not an OS egress sandbox.

The scope remains original fictional Mandarin character creation, one prepared conditioning reused for two intelligible short lines, and a measured relative synthetic-voice proxy. VoiceDesign prompt adherence and emotion are not measured. Real controlled acting remains a separate test with a model that explicitly supports instructions; Japanese, long-dialogue identity consistency, multilingual quality distributions, GPU latency and pure Wang execution remain open.

## Separate requested-expression contrast

See [external Mandarin fictional expression contrast](ExternalMandarinExpressionWitness.md): same original profile and spoken text, relief/anger instructions produced distinct waveforms; selected relief CER 0/11, anger CER 3/11 exceeds one-edit gate. Execution succeeded, the two-line quality gate failed, and optional emotion inference was not executed. This does not change the successful voice-conditioning evidence above or establish human acting quality.
