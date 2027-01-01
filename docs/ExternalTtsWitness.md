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
