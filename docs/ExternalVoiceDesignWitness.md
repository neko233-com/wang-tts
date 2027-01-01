# External original VoiceDesign witness (one accepted line)

This optional developer reference exercises the official Qwen3-TTS **VoiceDesign** model, distinct from the Base reference-conditioning/clone witness in [ExternalTtsWitness.md](ExternalTtsWitness.md). It does not establish a Wang-native model provider, voice identity, prompt adherence, acting quality, multilingual performance or deployment readiness. The standard public Ubuntu 24.04 x64 runner is disposable; no model, generated audio, token sequence or user data is published. Only bounded JSON measurements are retained.

## Frozen model and original prompt

- Official Qwen3-TTS source commit `022e286b98fbec7e1e916cb940cdf532cd9f488e`, 37 exact files.
- [Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3), revision `5ecdb67327fd37bb2e042aab12ff7391903235d3`, Apache-2.0 model card. 11 exact required files, 4,520,159,099 bytes. Official safetensors metadata lists 1,916,676,352 BF16 main parameters. The separate English Whisper tiny.en model uses revision `87c7102498dcde7456f24cfd30239ca606ed9063`.
- Each actual run verified the same 76 acquisitions (54 locked wheels, 11 VoiceDesign files, 11 independent Whisper files; 5,042,563,639 bytes in total). Local CPU float32 loading, two model threads, one interop thread, fixed seed 233 and official sampled defaults (both talker and subtalker sampling on, temperature 0.9, top-k 50, top-p 1, repetition penalty 1.05), maximum 128 new codec tokens.
- The original authored target is **Stay close.** The instruction describes an original fictional adult fantasy game guide, warm mid-range voice, gentle reassuring confidence, clear natural conversational English and measured pace. Prompt SHA-256 `146e6f6e7d5373876088d2783c7894b0087a75a3c6ac2e6fd66ee55098f5092d`. No reference audio, clone conditioning, or person imitation. “Reassuring” is a requested style label, not a measured emotion.

The workflow is [optional-qwen-voice-design-witness.yml](../.github/workflows/optional-qwen-voice-design-witness.yml). A fresh host must have at least 14 GiB MemAvailable before model acquisition and at least 13 GiB before loading, with an 8 GiB owned scratch cap and a sampled child high-water RSS guard of 12 GiB. This watchdog is not a hard kernel memory limit; child-reported peak RSS is checked separately.

## First run: generated signal, no independent recognition

[Run 53137013005](https://github.com/neko233-com/wang-tts/actions/runs/53137013005), workflow commit `43b135c28463e6d12c8067c420f87f942a9b313a`. The official VoiceDesign subprocess completed one actual 24 kHz mono output, 19,200 frames / 0.800 seconds, raw float RMS 0.083724268, peak 0.572470605, zero clipped frames. Model load 3.681 seconds, generation 10.040 seconds. Talker reported 11 sequence IDs, one EOS last, and 10 effective groups × 16 codebooks. Child and sampled peak RSS both 11,711,908 KiB, under the configured limit.

Parent supervision failed at a terminal-process observation race: Linux had removed the `VmHWM` field after generation, before the exact child was observed waitable. Independent ASR was not reached. This run is not an intelligibility pass. The owned scratch was cleaned. Compact ZIP 7,428 bytes SHA-256 `07e3a891d04e8e6d539b65cd76748ec81725ddd4065154cf9075afa9e0866621`; raw JSON 20,326 bytes SHA-256 `99401c4fa5fa1c2e9b1bdb96a6fe92dab6f43a193baab26b4a869555519afc23`.

## Corrected supervision: narrow one-line acceptance

[Run 53137971295](https://github.com/neko233-com/wang-tts/actions/runs/53137971295), workflow commit `b1a2c78bedb2cf4fa932b7a882b4ad088172904c`. Only the terminal observation handling changed: a missing RSS field is allowed only after observing the same unreaped child terminal state, with a bounded wait; a live missing field remains a refusal. The sampled limit and child peak limit were retained. Actual receipt recorded terminal field absence, confirmed child exit zero and independent ASR exit zero.

| Measurement | Actual |
| --- | --- |
| VoiceDesign output | 24,000 Hz mono, 19,200 frames, 0.800 s |
| Raw float signal | RMS 0.083724277 (about -21.54 dBFS), peak 0.572470725, zero clipped frames |
| Independent ASR | exact PCM16 hash bound; 16 kHz / 12,800 frames, 0 edits over 2 expected English words (WER 0%) |
| Termination | 11 reported talker IDs, one EOS and last is EOS 2150; 10 effective groups × 16 codebooks, IDs 6–2039, 10 distinct per codebook, zero consecutive identical groups |
| Signal proxy | 64/78 complete 25 ms energy windows active at RMS 0.005; heuristic periodicity 12 candidates, median 160 Hz |
| CPU timings | model load 2.981 s, generation 10.180 s, independent ASR load 0.226 s / recognition 0.687 s |
| Memory / scratch | child and sampled peak 11,712,124 KiB (about 11.17 GiB), ASR 687,404 KiB, owned high-water 6,236,687,667 bytes; cleanup succeeded |

The quality receipt explicitly reports `one_line_accepted: true`: RMS floor passed, no clipping, exact two-word recognition, last reported EOS and fewer than 127 effective groups. The measured waveform duration agrees with 10 × 1,920 samples. The heuristic periodicity and energy envelope are signal-level observations only, not validated pitch, speaking style, speaker identity, or emotion measurements.

Compact ZIP 7,736 bytes SHA-256 `4cf8b290b43ea01fc948c72af4c0d0e4f87ab2b19790a3cf6ce4879112645c07`; raw JSON 21,350 bytes SHA-256 `93c0055c1a4087c5c45548876d6a922929319d6fe44776a949ea2f81770a5283`. The actual output raw f32 and PCM16 hashes differ slightly from the initial run; the reported signal and codec counts are very close, but this is not bitwise reproducibility or a broad repeatability claim.

This confirms a genuine short, intelligible prompt-defined line from the frozen official external VoiceDesign setup on this CPU runner. It does not show that the requested reassuring style is perceptually achieved, nor qualify long dialogue, repeatable character identity, acting, Mandarin/Japanese, or real-time operation. Generation alone took about 12.73 times waveform duration on this CPU configuration. Wang-native model execution and independent perceptual acceptance remain separate work.

## Subsequent Mandarin character reuse witness

The separate [Mandarin fictional-character reuse witness](ExternalMandarinCharacterWitness.md) generated one original fictional Mandarin reference and two subsequent short Base lines with one prepared conditioning; the prior English-only result above remains unchanged. Its independent selected CER and synthetic speaker-contrast evidence are not general emotion, identity or prompt-adherence claims.
