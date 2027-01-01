# TTS delivery plan

Goal: local Wang-native game dialogue, consistent versioned voices with emotional timbre, small-memory batching, excellent multilingual intelligibility, validated cross-platform quality. TTS, tensor/runtime and audio libraries remain optional; no compiler syntax or default runtime dependency changes.

- [x] First tiny tested foundation: explicit voice revision/provenance metadata; bounded text/emotion/seed/prosody and PCM Q31 admission/refusal. This is not inference.
- [ ] Shared checked model metadata/weight loader (e.g. Safetensors), precise type/shape/offset/size arithmetic, zero-copy or bounded window reads; no pickle executable deserialization, no automatic downloads, explicit hashes and model licenses. Use tiny independently generated synthetic tensor fixtures.
- [ ] Independent pure Wang tensor library: checked mutable buffer ownership, CPU scalar reference; exact small numerical fixtures for embedding lookup, matmul, normalization, activations, softmax, attention, convolution; SIMD and optional GPU backend based on actual supported platforms, no external compiler dependency under CWANG=0.
- [ ] Chinese/English/Japanese text normalization, phonemization or model tokenizer per selected architecture with exact references, bounded sequence lengths, punctuation and deterministic malformed-input refusal.
- [ ] Choose and document one compatible openly licensed voice-design model after technical/license review: Qwen3-TTS VoiceDesign and CosyVoice are references, not implemented or shipped models. Retain separate model/code/data licenses, do not silently reuse real-person samples or publish model weights. Review architecture/version and independent quality test license before model import.
- [ ] Model-specific inference (conditioning, acoustic token/latent generation including stable bounded KV/tensor reuse, audio decoder/vocoder) using Wang operators; implement independently or follow compatible license. Verify actual known intermediate tensors and decoded PCM on independent tiny reference data. Do not label an oscillator/silence/file-only probe as neural TTS.
- [ ] Caller-owned model admission and explicit ready/not-ready states, versioned synthetic/consented voice registration, bounded job queue, cancellation, deterministic ordered publication, exact per-job and aggregate memory budgets, no automatic remote inference or arbitrary shell/plug-in execution.
- [ ] Integration to WangAudio and BlackEngine optional asset workflow, Q31 PCM→WAV/FLAC, silence/peak clipping, duration, sample-rate conversion where necessary; model sample rate is distinct from requested output rate. Batch incremental cache identity includes source/model/voice/tokenizer revisions, seed and output options.
- [ ] Actual quality eval: independent licensed synthetic character samples, Chinese/English/Japanese intelligibility, emotion ratings, consistent voice timbre, clipping/noise, real-time factor and bounded memory. Release only clearly-scoped quality and target support; Windows x64/ARM64, Linux x64/ARM64, macOS ARM64 via small focused Kiri/host evidence, no huge checkpoint downloads in routine CI.

References for architecture/license investigation, not proof of implementation:
- https://github.com/QwenLM/Qwen3-TTS
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- https://github.com/QwenAudio/CosyVoice
- https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512

Context: ADK and wang-ai are existing separate protocol/orchestration libraries. Reuse wang-audio, not external ffmpeg or Python as the production TTS runtime.
