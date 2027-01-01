# External Mandarin fictional expression contrast

A narrowly scoped, developer-only experiment measured two prompt-conditioned Mandarin recordings generated from the same original adult fictional character description and identical spoken text. This is an external Qwen3-TTS VoiceDesign CPU reference, not Wang-native speech inference, same-speaker identity proof, real-time or perceived acting validation. No real person's voice, actor reference, raw audio, model weights, embeddings, transcript or generated codec tokens are redistributed.

Run [53144582403](https://github.com/neko233-com/wang-tts/actions/runs/53144582403), exact workflow main `5e5a4c0b1ec43b7aaf3c6b533fd8f8f7b0c4ffdf`, completed execution successfully; **the selected two-line intelligibility gate failed**. Artifact 18403792520 ZIP 8,473 bytes SHA-256 `2b50a6d338a3b6ec5c60743adcfb3e79fe7589cde54e2cbf945b623377e09a0e`; raw receipt 23,527 bytes SHA-256 `f95db959e40cabb6223c39ffa04711aa2ddba5b3d283b806a4a9b49287bedbef`. Prior run 53143570010 refused during module metadata admission because optional constants were declared after their guard; no assets/inference reached. The retry changes declaration ordering only.

## Controlled conditions
- One original adult fictional anime-style Mandarin guide profile, the same sentence “你终于来了，我等你很久了。” (11 characters after specified normalization), prompts differ only in requested relief vs controlled anger acting intent. Both use fixed seed 233, official sampled defaults, same Qwen3-TTS VoiceDesign 1.7B revision `5ecdb67327fd37bb2e042aab12ff7391903235d3` and pinned source `022e286b98fbec7e1e916cb940cdf532cd9f488e`. One model load, CPU float32 two threads. No Base-chaining or per-line clone instruction claim.
- Independent multilingual Whisper tiny revision `169d4a4341b33bc18d8881c4b69c2e104e1cc0af` accepts at most one character edit per output, NFC then punctuation category P and whitespace removal, no silent simplified/traditional conversion. Original model output 24 kHz and independent ASR input 16 kHz raw digests recorded.
- Both outputs must pass signal floor, 1–10 s waveform, zero clipped frames, terminal EOS, fewer than 127 codec groups and the individual CER gate before optional SenseVoice raw labels. The gate is not weakened to manufacture a quality pass.

## Actual output

| Requested intent | 24 kHz frames / duration | Independent CER | RMS / peak | Codec groups × 16 | CPU generation |
|---|---:|---:|---:|---:|---:|
| Relief | 57,600 / 2.400 s | 0/11 = 0% | 0.124098 / 0.641194 | 30 | 19.218 s |
| Controlled anger | 67,200 / 2.800 s | 3/11 = 27.27% | 0.100262 / 0.520041 | 35 | 20.961 s |

Both generated different raw waveforms, one final EOS each, zero clipping and no consecutive identical codec groups. Relief passes selected individual conditions; anger fails selected independent content recognition. The receipt correctly records `both_lines_accepted: false`. Actual 25 ms active RMS windows are 67/96 vs 81/112, median active-window RMS 0.141087 vs 0.117418, and zero crossings per second 2,822.5 vs 3,058.57. These are waveform-level proxies only; they do not establish emotional expression, F0, style or prompt adherence.

Optional SenseVoiceSmall INT8 evaluation was **not acquired or executed** because speech admission failed. Its outcome is `Unknown`, reason speech admission not met, not an emotion label or classifier quality result. The frozen optional model has separate FunASR terms as described in [External ASR witness](ExternalAsrWitness.md); no automatic product dependency.

CPU model load 2.065 s, generation alone approximately 8.01× and 7.49× real waveform durations respectively; Whisper load 0.148 s, recognition 0.603 / 0.537 s. Peak sampled/child process RSS 11,712,036 KiB (sampled cap 12,582,912 KiB, not kernel isolation); owned logical scratch peak 6,237,329,378 bytes and cleanup true. Design root was retired before independent ASR. Model files and waveforms were discarded. No user-device model execution, paid compute or voice publication.

Do not read the successful workflow exit as acceptance of acting or speech quality. This demonstrates that distinct textual delivery prompts can produce different waveforms on this setup, with one selected delivery passing the independent content gate and the other failing. A separately reviewed controlled improvement and independent quality re-test would be needed; no causal explanation or actual human emotion judgement follows from the measurements. The earlier [Mandarin voice reuse witness](ExternalMandarinCharacterWitness.md) remains a separate successful selected conditioning and speech-quality test, without per-line acting support.

## Controlled clarification: selected gate passed

A distinct follow-up [run 53145988385](https://github.com/neko233-com/wang-tts/actions/runs/53145988385), exact workflow main `0710d789e49eb8a174ce8b74f823b5adedb17f94`, preserves the previous failed result above. The sole model-input change is the concise controlled-anger wording “克制的愤怒，语气坚定，普通话吐字清楚，语速自然。”; profile, identical spoken sentence, relief instruction, pinned models/source, sampling/seed and all acceptance thresholds are unchanged. This is a controlled comparison, not proof of a general causal relationship or bitwise stability.

Artifact 18403829726 ZIP 8,989 bytes SHA-256 `7ed53084dfce6615af5eef35a0b871ee96ac848a6ddaa8384d2383ddfbd4ba75`; raw receipt 26,137 bytes SHA-256 `42d98ade00fa1f443fc1c7b9511866719aa53288f874a99e768169f487d47995`.

| Requested intent | 24 kHz frames / duration | Independent CER | RMS / peak | Codec groups × 16 | CPU generation |
|---|---:|---:|---:|---:|---:|
| Relief unchanged control | 57,600 / 2.400 s | 0/11 = 0% | 0.124098 / 0.641194 | 30 | 18.620 s |
| Clarified controlled anger | 59,520 / 2.480 s | 0/11 = 0% | 0.114326 / 0.554121 | 31 | 18.711 s |

Both had one final EOS, zero clipped frames, no consecutive equal codec groups, and met the unchanged per-line speech admission. Receipt `both_lines_accepted:true`; waveform hashes differ. Control metrics and codec counts were nearly unchanged from the prior relief output, but raw waveform/PCM hashes differ (not bitwise repeatability). Active 25 ms windows 67/96 and 77/99, median active-window RMS 0.141087 / 0.126139, zero crossings/s 2,822.5 / 2,883.06 are only waveform summaries.

Because both speech gates passed, the separate pinned SenseVoiceSmall INT8 recognizer actually ran on the same exact 16 kHz resampled input hashes as Whisper, using official sherpa-onnx 2.0.4 Linux CPU runtime, one requested inference thread. Raw results:

| Input | Language | Raw emotion token | Event | Emotion confidence |
|---|---|---|---|---|
| Relief | `<\|zh\|>` | `<\|HAPPY\|>` | `<\|Speech\|>` | null |
| Clarified controlled anger | `<\|zh\|>` | `<\|ANGRY\|>` | `<\|Speech\|>` | null |

This is a measured distinction of raw model outputs, with no known ground truth or confidence and not proof of actual human emotion, perceived acting, voice identity or prompt adherence. `HAPPY` is the model's raw category, not an exact semantic label for relief. It must not be read as a validated emotion classifier or product capability; no raw audio, model, transcript or classifier embeddings are published.

VoiceDesign load 2.934 s, generation 7.76× / 7.54× waveform duration; peak sampled and child RSS 11,713,864 KiB. Whisper load 0.230 s and recognition 0.587 / 0.575 s. Optional SenseVoice load 0.933 s, two-row decode 0.379 s, peak process RSS 440,520 KiB under its 2 GiB sampled cap. Owned scratch peak 6,237,314,009 bytes, cleanup true; all model processes and files operated only on the free hosted runner. Neither this result nor the prior voice reuse test establishes Wang-native inference or repeated high-quality production animation/dialogue performance. The selected original samples passed independent speech admission and produced distinct raw classifier labels; human listening and wider controls remain open.
