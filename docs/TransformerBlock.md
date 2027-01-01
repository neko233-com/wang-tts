# Small typed CPU transformer block reference

Optional pure Wang graph-level model math, direct module `src/TransformerBlock.wang` with package alias `WangTts.RunTransformerBlock` narrow delegate. Construct the caller-owned `TransformerBlock.BlockWeights` with the explicit public source module type import. No borrowed-list-returning factory is exposed; shape validation happens at execution. One additional local package-entry alias fixture passed Source VM/WBC/native 1/1 each; package root and entry strict ownership checks clean (zero diagnostics). This is an actual composed single-head no-bias CPU transformer block with caller-supplied synthetic weights and phase tables, not a trained speech model or complete Qwen/Index/CosyVoice architecture.

`RunBlock(input,weights,cosine,sine,rows,hidden,keyFeatures,valueFeatures,feedForward,rotaryFeatures,rotaryLayout,causal,epsilon,maxElements,maxMultiplyAdds)` consumes a row-major binary64 input [rows,hidden]. Typed `BlockWeights` has:

| Fields | Exact shape |
| --- | --- |
| InputNormScale, PostNormScale | [hidden] each |
| Query, Key | [keyFeatures,hidden] each |
| Value | [valueFeatures,hidden] |
| AttentionOutput | [hidden,valueFeatures] |
| Gate, Up | [feedForward,hidden] each |
| Down | [hidden,feedForward] |

Caller phase tables each [rows,rotaryFeatures/2], explicit pairing Interleaved/SplitHalf and caller unit-phase convention. Operator pipeline: input RMSNorm → Q/K/V Dense → rotate Q and K → single-head causal/full self-attention → output Dense and first residual → second RMSNorm → gate/up Dense → SwiGLU → down Dense and second residual. It invokes the existing tested Tensor, Activation, Attention and Rotary implementations, not mock arithmetic or externally executed code. No bias, arbitrary mask, multi-head/GQA, KV cache, tokenizer, layer stack, model-specific phase generation, actual acoustic token sampling, decoder/vocoder, output speech, GPU or quantization.

All dimensions ≤4096, keyFeatures≥2, rotaryFeatures even and within keyFeatures. Epsilon [10^-12,1]. Exact input/weight/phase shapes, aggregate logical element budget and cumulative multiply-add budget preflight before arithmetic. Let N=rows, H=hidden, D=keyFeatures, V=valueFeatures, F=feedForward and P=N*(rotaryFeatures/2). Weight count W=2H+2HD+2HV+3HF. Conservative aggregate logical scalar accounting W+7NH+4ND+2NV+3NF+N+2P (includes all inputs, weights, caller phases and every intermediate/output list, plus attention score row; no memory-lifetime reuse assumed). Logical cap 1,048,576 elements. Cumulative multiply-add term count N*(2HD+2HV+3HF)+A*(D+V), A=N² for full attention or N*(N+1)/2 for causal; cap 16,777,216. Extra scalar elementwise operations are bounded by admitted shapes but not included in multiply-add term count. No RSS/allocator or latency guarantee.

Delegate operators enforce bounded finite input/output domain and phases, with stage-prefixed errors. Residual sums use the same ±10^12 finite profile. Any rejection returns a new empty result with zero geometry, including failure deep in the graph; no partial activation is published. No caller input mutation, file/provider access, real model weight loader or arbitrary graph execution.

## Actual evidence

Official Wang1.1.0 macOS ARM64 compiler SHA-256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`, explicit CWANG=0: exact local six-module test closure includes existing publicly pinned Tensor, Activation, Attention and Rotary sources. Strict ownership passed (34 functions/6 modules); three new tiny synthetic cases Source VM/WBC/native AOT 3/3 each (zero unsupported); no prior suite repeated. Independent V8 scalar reference for a 2×2 two-token full block with identity synthetic weights and epsilon0.5 verified output [3.2477925784314774,0,0.3615170457794581,2.7684220154142665]. The causal first row is unchanged when a future token changes. Exact aggregate budget102 and multiply-add68 boundary, input/weight shape failure and late down-projection/phase/NaN failures return no partial block. This is actual reference graph execution, not real-model compatibility, quality, performance, device or other-platform acceptance.

Next: bounded immutable versioned model configuration, reusable multi-layer driver, grouped-query/multi-head and KV cache with verified positional phases, explicit tokenizer, weights mapped through authorized checked file windows, model-specific output token/acoustic decoder and independent reference-model golden results. Do not describe this scalar two-token fixture as actual generated audio.
