# External Qwen base-model execution witness (quality not accepted)

This is an optional **developer reference**, not a Wang-native model provider, deployed synthesis feature, quality certification, acting control, VoiceDesign support, or performance promise. The workflow uses a disposable standard public Ubuntu 24.04 x64 CPU runner, not the user's computer. It retains a compact JSON receipt only; no model weights, synthetic reference waveform or generated waveform are published.

## Actual run

- Workflow: [optional-qwen-reference-local-actual.yml](../.github/workflows/optional-qwen-reference-local-actual.yml)
- [Run 53134063620](https://github.com/neko233-com/wang-tts/actions/runs/53134063620), exact workflow commit `8e88a5e565c386e268759877eebb9b6679f152ca`. All steps passed. Receipt status `GeneratedAndMeasured` records execution, **not acceptable speech**.
- Official Qwen3-TTS source commit `022e286b98fbec7e1e916cb940cdf532cd9f488e`, 37 tracked files (8,554,657 bytes), exact tree `33e4644dc5a698874fa035630d1878aa453b564c`.
- Official Qwen3-TTS-12Hz-0.6B-Base revision `5d83992436eae1d760afd27aff78a71d676296fc`; 11 exact model files, 2,516,100,892 bytes. Independent OpenAI Whisper tiny.en revision `87c7102498dcde7456f24cfd30239ca606ed9063`; 11 exact files, 154,998,742 bytes. Both used locally in separate CPU processes with exact pinned source/weights.
- The 54 exact dependency wheels (367,405,798 bytes) were installed only into the owned temporary environment after verification. All 89 acquisition rows (54 wheels, 22 model files, 13 Ubuntu packages) match frozen size and digest constraints, 3,044,944,128 bytes total. Ubuntu package links used fixed signed metadata records; no system install.
- Artifact ZIP 10,125 bytes, SHA-256 `60cb66c6fb9842fd922d9bf3f6fc7e857d863570623654aea5a493365f68dd7c`. Single raw JSON 39,266 bytes, SHA-256 `9808f0dd8a84fe4524a4f8f6e2dd87798072d0fc498bce946b11e33697239866`. Artifact retention is seven days; the public source does not contain the models or waveforms.

## Measured scope

An original authored English sentence was synthesized with stock eSpeak-NG using an owned extracted dependency closure. Reference PCM was mono, 22,050 Hz, 97,069 frames (4.402 seconds), raw float RMS 0.0927008339, peak 0.699005127, zero clipped frames. The author-supplied transcript was used for conditioning; no independent recognition measurement of the reference was performed in this run.

A single Qwen conditioning prompt was prepared in 10.429 seconds and reused for both distinct short utterances. Qwen model load was 1.418 seconds; the Python Qwen inference process reported peak RSS 6,021,764 KiB (approximately 5.74 GiB). Two CPU threads were used; the hosted runner had four logical CPUs. The separate independent ASR process reported peak RSS 771,304 KiB and model load 0.191 seconds. Observed temporary logical-file high-water was 4,253,347,613 bytes; the owned scratch was cleaned.

| Output | PCM frames / rate | Duration | Generation elapsed | Raw float RMS / peak | Independent word edits |
| --- | --- | --- | --- | --- | --- |
| 1 | 243,840 / 24 kHz | 10.160 s | 73.995 s | 0.000214430 / 0.000579917 | 2/2 (WER 100%) |
| 2 | 243,840 / 24 kHz | 10.160 s | 69.574 s | 0.0000326194 / 0.000186518 | 4/4 (WER 100%) |

Both output waveforms were finite, nonzero and had zero clipped frames. These are **near-silent** raw float waveforms (approximately -73.37 and -89.73 dBFS RMS); input conversion to PCM16 cannot account for the already-low float amplitude. Independent Whisper used deterministic 24→16 kHz rational resampling, 162,560 frames per output, and reported one recognized word for each target. The total edit count was six over six expected words; this run fails intelligibility acceptance. Generation elapsed was about 7.28 and 6.85 times waveform duration on this specific CPU deployment, not a real-time benchmark.

## Interpretation and next acceptance

The actual model's [frozen generation defaults](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base/blob/5d83992436eae1d760afd27aff78a71d676296fc/generation_config.json) use sampling for both talker and subtalker (temperature 0.9, top-k 50, top-p 1, repetition penalty 1.05). This witness explicitly disabled both sampling switches and bounded max new tokens to 128. The [frozen speech tokenizer configuration](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base/blob/5d83992436eae1d760afd27aff78a71d676296fc/speech_tokenizer/config.json) maps a codec step to 1,920 output samples. Both output lengths equal 127 × 1,920. That is consistent with a length-limit/termination issue, but token sequences and EOS status were not directly recorded. The actual cause is unresolved; neither eSpeak voice quality nor greedy decoding has been established as causal.

The next separately reviewed execution should use the frozen official sampling defaults with a fixed seed, one bounded short target, an independent reference intelligibility check before Qwen weight acquisition, and bounded codec count/repetition/EOS evidence without changing model computation. It must measure raw float amplitude and independent target WER. No production or expressive voice claim until a genuine successful acceptance; this plan is not an executed test.

The official external reference does not qualify Wang's native model implementation, prompt-defined voice creation, speaker identity consistency, emotional acting, or multilingual speech. Those remain separate work.

## Follow-up: one sampled line accepted

The proposed separately reviewed diagnostic above was executed as [run 53135472955](https://github.com/neko233-com/wang-tts/actions/runs/53135472955), workflow commit `3f420963753fe8713f79f0a6573350e1e7ea2dfb`, [distinct quality witness](../.github/workflows/optional-qwen-reference-quality-witness.yml). All execution steps passed and the receipt explicitly reports `one_line_accepted: true`. This is a **single short English line on the external official reference**, not a native Wang inference provider, broad voice-quality certification, speaker identity/expressiveness evaluation or deployment benchmark.

All 89 acquired objects match the same frozen 54-wheel, 22-model-file and 13-package digests and lengths (3,044,944,128 bytes). No waveform or codec sequence is published. The compact JSON artifact ZIP is 10,711 bytes, SHA-256 `adb83b97f3066bcb203eb615977055934e80413a00b9607bcfd6a9516640fdd3`; raw JSON 40,832 bytes, SHA-256 `1a40a355672ed90224eb9bb4dce49613620a978eae1a8a2e44710ea3725f8b24`. Owned scratch cleanup succeeded; observed logical-file high-water 4,252,440,930 bytes.

- **Reference prequalification:** the same 22,050 Hz original stock synthetic waveform, 97,069 frames / 4.402 seconds, exact WAV SHA-256 `7d572fbabb7ad33e3e94528c2c4c07f1452c924050aa162d682ad816646e0868`. Independent Whisper resampled 320/441 to 16 kHz / 70,436 frames, recognized nine of nine expected words with zero edits (WER 0%). This gate passed before Qwen model acquisition, and the reference raw float SHA-256 matched Qwen's actual input.
- **Reference codec diagnostic:** 56 effective reference codec groups reconstructed 107,520 frames at 24 kHz / 4.480 seconds. Raw float RMS 0.0774888, peak 0.685942, zero clipped frames; this reference roundtrip was not independently transcribed.
- **One sampled target:** the same first short target as the earlier run, official talker/subtalker sampling defaults enabled, fixed seed 233, CPU float32, two Torch threads, one interop thread, same maximum 128 new tokens. Qwen load 1.275 s, single condition preparation 9.255 s, target generation 9.312 s. Peak Qwen process RSS 5,841,512 KiB (about 5.57 GiB). This specific generation remained about 7.28 times waveform duration; no real-time performance claim.
- **Target output:** mono 24 kHz, 30,720 frames / 1.280 seconds, raw float RMS 0.0673058, peak 0.586408, zero clipped frames. Independent Whisper resampled the exact PCM16 output to 16 kHz / 20,480 frames, recognized both expected words with zero edits (WER 0%). Separate target ASR load 0.167 s and recognition 0.438 s.
- **Termination and codec summary:** the original talker returned 17 reported sequence IDs, one EOS and last ID equal to EOS 2150. The original model returned 16 effective codec groups × 16 codebooks, observed ID range 2–2040, each codebook 15 or 16 distinct IDs, zero consecutive identical groups, no EOS retained in the effective first codebook. The exact 16 × 1,920 sample extent agrees with the output waveform. No complete token sequence is retained.

This one line meets the explicitly narrow rule: accepted reference, raw RMS at least 0.005, zero clipping, zero word edits over two target words, last reported talker ID equal to EOS, and fewer than 127 effective groups. The prior run's near-silent 127-group-equivalent output and WER failure remain recorded above. The follow-up demonstrates that meaningful output and termination are achievable on the frozen official external model with this sampled setup and verified reference. It does not isolate sampling as the sole causal difference (the seed placement and diagnostic sequence also changed), prove repeatability across seeds, establish voice identity/acting quality, or qualify other languages, long text, real-time execution or Wang-native inference.

## Distinct prompt-defined VoiceDesign model

The separately pinned official Qwen 1.7B VoiceDesign witness also passed an independently recognized single short English line from an original fictional adult character prompt, without a reference voice. See [ExternalVoiceDesignWitness.md](ExternalVoiceDesignWitness.md) for the first generation/terminal-monitor refusal and corrected actual WER 0/2, EOS, resource and signal receipts. This distinct model result does not establish prompt adherence, expressive acting, speaker identity, or Wang-native inference.
