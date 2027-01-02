# wang-tts

[English](README.md) | 简体中文

用于游戏角色配音的纯 Wang 可选基础库。现阶段已具备模型无关的角色音色、情绪、文本、音高、语速、版本、采样率与输出预算契约；**尚未实现神经网络文字转语音推理**。角色声明支持合成设计或已获授权的音色来源，但字段声明不等于真实授权。使用方必须独立获得权利和许可，不能把声明当作验证。语音任务的基础入口为 `ValidateVoice`、`AdmitSpeech`、`ValidatePcm`；不联网、不执行程序、不下载模型、不调用真实语音服务。输出使用可接入 WangAudio 的有界 Q31 PCM 数据格式。

语言保持纯净，TTS 与 ADK/AI 独立。当前官方 Wang 1.1.0 macOS ARM64 `CWANG=0`：严格所有权检查通过，三个小样本用例分别 VM、WBC、原生 AOT 实际通过，无不支持项。全零 PCM 仅是几何测试，不是生成语音。没有证明音质、角色音色、实际同意或跨端生产能力。

详细开发约束与后续真正的 Wang 原生推理路线见 [PLAN.md](PLAN.md)。

## SafeTensors 模型头部解析

`InspectModelHeader(prefix,logicalFileBytes,maxHeaderBytes,maxTensors)` 接受调用方提供的精确 8 字节长度及 JSON 头部、完整逻辑文件长度，返回类型化 tensor 名、dtype、shape、相对数据段起止偏移。不读模型文件、不加载任何权重、无网络。支持 F32、F16、BF16、F64、整数常用宽度和 BOOL 的布局验证，支持标量与零长度 tensor。拒绝重复解码键、错误字段、无效范围、计算溢出、空洞、重叠及超限输入；不验证权重内容、哈希、文件真实长度或音质。Wang1.1.0 macOS ARM64 CWANG=0：严格检查通过，新合成测试 VM/WBC/Native 各4/4，原语音契约 VM3/3。1 TiB 逻辑 tensor 仅验证小头部，不创建大文件。

`InspectShardWeightIndex` 增加有界 SafeTensors 分片索引结构检查：逐片验证调用方提供的头部、确保每个唯一张量与一个不透明分片标识精确对应，并核对 `total_size` 与逻辑数据区字节总数；按索引顺序返回命名范围。不涉及文件路径解析、完整文件身份、权重载荷验证、模型执行或语音生成。详见 [分片权重索引](docs/ShardWeightIndex.md)。
本地纯 Wang 推理、AI 角色音色/情绪、原创音色设计、获授权参考音频、CPU/GPU、量化和高性能 CLI 批处理的具体路线见 PLAN；当前未实现这些推理能力。

## 音频客观分析与语义模型结果描述

`WangTts.AnalyzeQ31` 对调用方已获得授权的有界 Q31 PCM 计算帧数、时长、峰值、饱和端点、头尾及最长静音、确定性 Q15 RMS 近似值，不采集音频，也不识别语音内容、情绪或身份。`NewAudioModelResultManifest` 和 `ValidateAudioModelResultManifest` 记录独立本地模型报告的语音转文字、情绪、音频事件或已授权音色风格比较；后者必须匹配调用方明确提供的比较音频摘要。仅检查元数据格式、输入标识和几何一致性，不证明真实摘要、授权、身份或推理正确性。详见 [分析契约](docs/AudioAnalysis.md)。官方 Wang 1.1.0 macOS ARM64 CWANG=0：严格检查 61 函数、3 模块、零诊断；4 个直接合成测试分别通过 VM、WBC、Native。另一个本地公共入口调用样例分别通过 VM/WBC/Native 各 1/1，包入口与样例严格检查通过。未验证远程包安装、其他平台或语义模型。

## CPU 张量基础算子

包入口提供 `GatherEmbeddings`、`Dense`、`RmsNorm`，使用行优先 binary64，严格检查逻辑元素预算、形状及计算工作量、有界有限数值和 NaN，失败不返回部分结果。纯 Wang 标量参考算子，不代表已经支持完整语音模型、GPU、量化、模型推理或语义理解。详见 [张量契约](docs/Tensor.md)。官方 Wang1.1.0 macOS ARM64 CWANG=0：直接源码严格检查通过，VM/WBC/Native 各4/4；另一个本地公共入口样例 VM/WBC/Native 各 1/1，包入口与样例严格所有权检查通过。未验证远程安装或其他平台。

## 本地声学特征基础

`ExtractLogMelFrame` 对已获授权、调用方明确选定的单声道 Q31 PCM 帧应用周期 Hann、radix-2 FFT，输出归一化单边频谱功率和 HTK 间隔的三角自然对数 Mel 特征。严格校验时间、形状、逻辑内存预算和空 Mel 频带；不进行模型推理、音高或情绪判断，不下载模型或真实音频。该独立约定不代表 Whisper/SenseVoice/Qwen Omni 前端兼容。详见 [声学特征契约](docs/AudioFeatures.md)。实际官方 Wang1.1.0 macOS ARM64 CWANG=0：严格检查 57 函数、3 模块、零诊断；4 个直接用例分别通过 VM/WBC/Native。另一个本地包入口样例分别通过 VM/WBC/Native 各 1/1，包入口与样例严格检查通过；未验证远程安装、吞吐量、语义质量或其他平台。

## 模型权重分块与激活函数

`PlanWeightWindow` 和 `DecodeWeightWindow` 重新校验 SafeTensors 头部和张量范围，按调用方提供的逻辑文件长度规划绝对偏移，将调用方提供的 F32/F16/BF16 小端字节转换为精确有限 binary64 数值。拒绝 NaN/Inf、范围或长度不匹配；不会自动读取文件、完整权重或网络。单次最多 1M 逻辑值、F32 4MiB，仅接受调用方提供的局部数据，文件身份、实际长度、哈希和字节来源必须独立验证。详见 [模型权重分块](docs/WeightWindow.md)。官方 Wang1.1.0 macOS ARM64 CWANG=0：直接源码严格检查通过，VM/WBC/Native 各4/4，包括真实三种 dtype 解码的小权重接入 Gather/Dense 和仅四字节的 1TiB 逻辑张量末值验证。另一个本地包入口样例 VM/WBC/Native 各1/1，包入口/样例严格所有权检查通过。

`SoftmaxRows`、`SwiGlu` 是有界 CPU 标量参考激活函数，使用稳定的最大值偏移和分符号 sigmoid、严格校验形状、逻辑元素预算和 NaN，拒绝时无部分结果。详见 [激活函数](docs/Activation.md)。直接源码严格检查通过，VM/WBC/Native 各4/4。另一个本地包入口样例 VM/WBC/Native 各1/1，包入口/样例严格所有权检查通过。尚未实现完整注意力/语音模型、GPU、量化或真实语音推理；未验证模型音质、其他平台、吞吐量或远程安装。

## CTC 贪心 token 序列解码

包入口 `GreedyCtcRow`、`CollapseCtcPath`、`DecodeCtcGreedy` 接受调用方提供的数值 logits 或有界 token 路径，确定性最低 ID 并列选择、先合并相邻重复再去 blank，并记录明确的帧网格起止时间。非法形状、token 预算、NaN/无穷值或越界数值拒绝，不返回部分结果。不代表已实现 ASR、tokenizer、真正语音时间对齐、置信度、身份或语义理解。详见 [CTC 契约](docs/CtcDecode.md)。实际官方 Wang1.1.0 macOS ARM64 CWANG=0：严格检查 14 函数、2 模块、零诊断；4 个直接合成用例分别通过 VM/WBC/Native。另一个本地公共入口样例分别通过 VM/WBC/Native 各 1/1，包入口与样例严格所有权检查通过；未验证远程安装、真实模型或其他平台。

## 因果注意力和旋转位置编码

`SelfAttention` 是有界单头方阵 Q/K/V 缩放点积参考算子，支持因果键范围和稳定逐行 Softmax，复用单行 score 缓冲；严格限制逻辑元素预算、乘加工作量、形状及有界有限数值，拒绝无部分输出。不代表完整多头/GQA、KV 缓存、任意掩码、交叉注意力、GPU 或模型兼容。详见 [注意力契约](docs/Attention.md)。`ApplyRotary` 使用调用方给定的近单位余弦/正弦相位，支持 Interleaved 和 SplitHalf 配对及偶数前缀旋转，保留尾部；不自动创建模型相关位置索引、频率或长上下文缩放策略。详见 [RoPE 契约](docs/Rotary.md)。

官方 Wang1.1.0 macOS ARM64 CWANG=0 两个直接模块严格检查通过，各有4个合成用例分别通过 VM/WBC/Native；另有两个本地公共入口样例分别 VM/WBC/Native 各1/1，包入口和样例严格所有权检查通过。未重复直接测试，未下载模型权重，未验证真实语音推理、远程安装或其他平台。

## 显式 CTC token 表文本渲染

包入口 `DecodeCtcText` 校验 CTC 结果的结构，使用调用方明确提供的词表及角色表，保留字面 UTF-8 或选择显式 U+2581 metaspace，严格限制选中词片及输出字节预算，记录精确文本字节范围和帧网格时间。语言、情绪、音频事件和控制标签仅保留为调用方报告的独立元数据，不插入文本；保留原始 CRLF/LF，不代表实际 ASR、tokenizer、SentencePiece 兼容、置信度或语义识别。详见 [CTC 文本契约](docs/CtcText.md)。

实际官方 Wang 1.1.0 macOS ARM64 CWANG=0：严格所有权检查 58 函数、4 模块、零诊断；4 个新增直接合成用例分别通过 Source VM/WBC/Native 各 4/4。另一个本地公共入口样例分别通过 Source VM/WBC/Native 各 1/1；包入口严格检查 214 函数、14 模块和样例 215 函数、15 模块，零诊断。未重复直接测试，未验证远程安装、真实模型或其他平台。

## 完整单层参考图与缓存分组注意力

通过显式公开模块类型导入构造调用方持有的 `TransformerBlock.BlockWeights`，公共入口 `RunTransformerBlock` 执行真实的有界单头无 bias 参考层：前后 RMSNorm、Q/K/V 投影、明确相位 RoPE、因果/全量注意力、输出投影及残差、gate/up、SwiGLU、down 和第二残差。预先校验各权重/输入/相位形状、保守逻辑中间张量总量和累计乘加预算，任何阶段失败不返回部分结果。详见 [Transformer 参考层](docs/TransformerBlock.md)。官方 Wang1.1.0 macOS ARM64 CWANG=0，真实跑通独立数值 oracle 的两 token 微型合成完整图，严格检查及 VM/WBC/Native 各3/3；另一个本地公共入口样例分别通过 Source VM/WBC/Native 各 1/1；包入口与样例严格所有权检查零诊断。尚不代表真实训练模型、完整多层图或实际语音推理。

`AttendCachedGrouped` 对调用方提供的 token-major 缓存 K/V 运行分组查询注意力，明确 past/current 对齐、因果键范围、分组映射、稳定 softmax 和单行复用；不会修改缓存或自动管理设备、位置、缓存生命周期。详见 [GQA 契约](docs/GroupedAttention.md)。直接源码严格检查及 VM/WBC/Native 各4/4，包括增量末 token 与全量因果末 token 数值一致；另一个本地公共入口样例分别通过 Source VM/WBC/Native 各 1/1；包入口与样例严格所有权检查零诊断。未下载真实模型权重或语音数据，未验证其他平台、安装、音质或吞吐量。

`RunDecoderStack` 真正组合纯 Wang CPU 有界 decoder：token Gather、最多 128 个有序调用方持有的单头无 bias 参考层、最终 RMSNorm 及独立词表 Dense logits。通过显式公开模块类型构造 `DecoderStack.DecoderGeometry`、`TransformerBlock.BlockWeights`。全图形状、逻辑元素、累计乘加预算预检，晚期拒绝无部分 logits。实际官方 Wang1.1.0 macOS ARM64 CWANG=0 严格所有权 41 函数/7 模块/零诊断，合成用例分别 VM/WBC/Native 各 3/3。另一个不同的两层单 token 本地公共入口样例分别通过 Source VM/WBC/Native 各 1/1，包入口 228 函数/17 模块和样例 233/18，严格所有权零诊断；验证独立数值及 157 元素/68 乘加项预算和少一元素拒绝。详见 [decoder stack](docs/DecoderStack.md)。尚未实现实际训练模型、tokenizer/权重映射、增量 GQA/KV 生命周期、生成语音或其他平台验收。

`RunReferenceCheckpoint` 从调用方提供的有界完整 SafeTensors（≤256 KiB、1..8 层）、封闭 `DecoderReference1` 配置及独立可信的 SHA256(原始字节的小写十六进制 ASCII) 身份开始，严格名称/秩/形状、有界 F32/F16/BF16 数值解码与全图预算，实际输出有序 decoder logits。官方 Wang1.1.0 macOS ARM64 CWANG=0 直接严格145/12/0、4 个合成用例分别 Source VM/WBC/Native 各4/4（1,803 字节两层混合数据类型权重及拒绝控制）。另一个 1,008 字节 F16 单层双 token 本地公共入口样例分别通过 Source VM/WBC/Native 各1/1，包入口238函数/18模块、样例242/19，严格所有权零诊断；独立 logits 及135元素/76乘加项预算和75项拒绝。详见 [参考权重契约](docs/DecoderReference.md)。这是独立参考格式，不代表兼容实际模型、大文件范围读取、tokenizer 或语音推理，也未验收吞吐与其他平台。

`RunGroupedTransformerBlock` 真正组合有界多头 GQA 模型数值层：每头 Q/K RMSNorm、共享显式 RoPE 相位、因果注意力、SwiGLU 残差，以及每次新分配的完整旋转 K/未旋转 V，实现调用方持有的增量缓存数值一致；不修改先前缓存，失败无部分结果。官方 Wang1.1.0 macOS ARM64 CWANG=0 直接严格38/5/0，3 个全量、增量及拒绝合成用例分别 VM/WBC/Native 各3/3。另一个单 token、4 查询头/2 KV 头本地公共入口样例分别通过 Source VM/WBC/Native 各1/1，包入口247函数/19模块、样例256/20，严格所有权零诊断；独立缓存及输出数值、135 元素/76 乘加预算及134元素拒绝。详见 [GQA 参考层](docs/GroupedTransformerBlock.md)。仅参考 Qwen 数值结构，不代表真实模型权重、完整维度、MRoPE 生成、缓存分页/会话身份、语音或性能验收。

`BuildDefaultMultimodalPhases` 根据显式三轴位置与 theta，真实生成默认未缩放的有界旋转 cos/sin；Qwen 风格的相位通道交错不同于向量相邻对旋转，返回现有 Rotary/GQA 使用的 `SplitHalf` 布局。官方 Wang1.1.0 macOS ARM64 CWANG=0 直接严格19/4/0，3 个合成用例分别 VM/WBC/Native 各3/3（包括公开 talker 元数据形状与合成位置的独立数值）。另一个双 token 本地公共入口样例分别通过 Source VM/WBC/Native 各1/1，包入口250函数/20模块、样例252/21，严格所有权零诊断；后来新增独立 Qwen 权重规划委托未改变该入口，未重复测试。详见 [MRoPE 参考](docs/MultimodalRotaryPhase.md)。binary64 数值参考，未声称上游 float32 位级、实际序列/模型/语音或吞吐验收。

`PlanQwen3TtsWeights` 从固定的官方源码形状参考（1.7B Base）映射调用方 SafeTensors 头和逻辑大小，精确校验名称、秩、形状、dtype、层/全局/预测器分组角色，计算有符号64位绝对偏移与≤4MiB、≤1M元素的确定性行窗口；speaker/tokenizer 分离并明确拒绝。官方源码及配置是形状依据，测试只有极小合成头与>2GiB逻辑偏移，无实际模型载荷、真实模型头或本地文件哈希验证。实际 stock0 Mac 严格105/5/0，直接 VM/WBC/Native 各3/3；另一个公共入口合成头逻辑>4GiB、三模式各1/1，组合包入口258函数/21模块、样例260/22所有权零诊断。详见 [Qwen 权重规划](docs/QwenTtsWeightPlan.md)。未声称完整上游模型、真实权重、分块数值执行、真实语音或性能验收。

`DenseRowTile`、`DenseFromSafeTensorWindow`、`AssembleDenseTiles` 真正执行有界纯 Wang CPU 行分块数值投影及可选完整输出组装。调用方提供经独立验证的 F32/F16/BF16 字节窗口，对头、秩、形状、偏移、字节范围重新校验，严格有限数值与逻辑/乘加预算，无完整权重矩阵分配。实际官方 stock0 Mac 严格118/7/0，直接 VM/WBC/Native 各3/3，包含合成 Qwen 逻辑权重规划 gate最后3行/down最后1行（两块仅12KiB BF16，2048/6144特征）以及输出组装与拒绝。另一个本地公共入口合成样例在三个委托上执行 BF16 2行窗口、数值最后一行和完整有序输出 [2,3,5]，差一预算拒绝，Source VM/WBC/Native 各1/1；包入口268函数/22模块、样例271/23，严格所有权零诊断。详见 [分块 Dense](docs/TiledDense.md)。未声称真实模型头/权重/文件身份、文件范围读取、语音生成或性能与其他平台验收。

`BeginProjection` 管理受限的自有输入/头部和完整输出，`AppendWindow` 按顺序接收调用方提供的每个行窗口，只有完整成功的分片才提交，`Finish` 仅在覆盖全部列后返回独立输出。官方 stock0 Mac 直接 VM/WBC/Native 各3/3，包含两个合成字节块（8192+8196字节）的4097列、错误偏移/非有限数值重试且游标/先前输出不变、预算拒绝。独立本地包入口 BF16 两块带偏置输出[1,4.5,-1.5]，VM/WBC/Native 各1/1；严格所有权包入口276函数/23模块、样例280/24，零诊断。[投影流](docs/ProjectionStream.md)。调用方字节身份、真实文件读取、模型/语音、性能及其他平台未验证。

`ProjectVerifiedFile` 对调用方明确指定的单个本地持有文件进行真实无偏置选区投影。检查实际文件长度、原始前缀 SHA256、SafeTensors 形状、确定性 ≤1MiB 窗口及各自独立预期原始 SHA256；长度/读取/哈希/关闭或数值失败均不返回部分结果。78字节自有合成数值样例真实读取，Source VM/WBC/Native 各3/3，含末窗口错误哈希及后续成功；独立公共入口三个4字节窗口，输入[-2,3]输出[4,-4,3]，差一预算拒绝，三模式各1/1。官方 stock0 Mac 所有权严格检查根283函数/24模块、样例284/25，零诊断。[持有文件投影](docs/VerifiedProjectionFile.md)。调用方提供稳定有权文件和可信预期，不验证完整文件/模型身份、快照、真实语音、性能或其他平台，无产品写入/下载。

`GatherVerifiedRows` 和 `ReadVerifiedVector` 从单个持有的本地稳定文件按调用方顺序（含重复）读取显式嵌入表行，或精确一维向量。要求独立预期原始前缀及每个选区 SHA256、确切形状、每次 ≤1MiB、累计原始数据 ≤4MiB、完整输出及活动行预算；不隐式读取整个表/模型，失败不返回部分数据。原创78/133字节合成文件直接 stock0 Mac VM/WBC/Native 各3/3，含 [2,0,2] 行顺序、末段哈希及预算拒绝、有限/非有限向量；独立公共入口 [2,0] 与 [1.5,-2] 点积3、低一字节预算拒绝，三模式各1/1，严格根293函数/25模块、样例294/26，零所有权诊断。[选区向量加载](docs/VerifiedTensorFile.md)。不声称完整文件身份、真实模型/语音、性能及其他平台。

`RunVerifiedGroupedLayer` 用 11 项明确验证的本地权重范围执行完整有界因果 GQA 参考层：4个范数向量、7个流式矩阵投影、逐头归一化与调用方相位、新自有 K/V、注意力/残差/SwiGLU。无隐式全矩阵、逻辑激活/KV预算、独立预期原始 SHA256，失败不返回部分结果。`RunQwen3TtsVerifiedLayer` 增加官方源导出的 Talker/CodePredictor 固定名称/形状准入，不声称真实模型兼容。原创768字节合成数据直接 stock0 Mac 三模式各3/3，完整层数值、末段哈希拒绝、实际6144列激活；独立本地包入口无前缓存、输入[2,1]输出[4.5127031761492695,1.8936737772085126]、精确缓存、差一工作预算及错误模型名称拒绝，VM/WBC/Native 各1/1，根312函数/26模块、样例320/27 所有权零诊断。早期 WBC 复杂准入检查限制通过按原顺序分组源码解决，不声称修复整个编译器。[验证文件分层](docs/VerifiedGroupedLayer.md)。无真实Qwen模型/语音、完整文件身份、性能或其他平台的声称。

`RunVerifiedGroupedStack` 按顺序执行验证文件的 GQA 层、各层新自有 KV、最终验证向量归一化与流式无偏置词表头。统一显式文件预期、整栈逻辑缓存/乘加/字节/哈希预算，失败无部分输出。`RunQwen3TtsVerifiedStack` 增加官方源导出的 Talker28层 codec 头、CodePredictor5层选定 group 头的固定名称、几何及数量，非真实模型兼容声明。复用原创768字节直接 stock0 Mac VM/WBC/Native 各3/3，真实合成两层至 logits[0.4880538368494766,1.3273294178514403]、末段错误哈希不输出/缓存、差一预算以及固定名称准入。独立本地公共入口 [2,1] 镜像结果/各层KV、原始字节差一预算及模型层数错误拒绝，各三模式1/1，严格根329函数/27模块、样例340/28，零所有权诊断。[验证分层堆栈](docs/VerifiedGroupedStack.md)。不声称实际Qwen权重、分词、采样、语音、性能、其他平台或完整模型身份。

`RunVerifiedTextInput` 真实执行显式 token ID 嵌入→验证带偏置第一投影与稳定 binary64 SiLU→验证带偏置第二投影；`RunVerifiedBiasedInput` 支持已备隐藏行的带偏置投影。固定官方源导出 `RunQwen3TtsVerifiedTextInput`、`RunQwen3TtsVerifiedPredictorInput`、`GatherQwen3TtsVerifiedCodecRows` 绑定文本 resize、small-to-MTP、Talker/Predictor codec group 名称及形状。显式稳定本地选区、独立预期哈希、有界预算、失败无部分结果。复用原创768字节直接 stock0 Mac 三模式各3/3，ID[1,0]合成双投影/末偏置哈希拒绝；独立包入口五个委托，ID[0,1]输出镜像[2.7615941559557644,1.7310585786300048；反序]、偏置[0,1]→[1,2]、预算/名称/形状/group拒绝，VM/WBC/Native 各1/1；严格根353函数/28模块、样例361/29，零所有权诊断。[验证 Qwen 输入](docs/VerifiedQwenInput.md)。无真实Qwen模型/分词/codec音频/语音、完整文件身份、性能或其他平台声称。

`ByteSymbol`、`LoadByteBpe`、`EncodeByteBpePieces` 实现 GPT2 字节字母表、严格有界平面词表 JSON/CRLF-LF 合并表、独立原始哈希，以及显式调用方已做 NFC/预分片 UTF-8 的有序 rank BPE。自有键/ID 重复检测，无通用4096键限制；完整字母表、合并引用、工作预算、禁止跨分片。原创内存2200B/80B 合成词表直接 stock0 Mac 三模式各3/3，中文/ASCII 等精确 ID 与39步预算，边界/格式拒绝。独立包入口 [abab,中,space+a]→[262,257,263] 15步及差一预算拒绝，各模式1/1；严格根373函数/29模块、样例379/30，零所有权诊断。[字节 BPE](docs/ByteBpe.md)。尚无原始Qwen2全文NFC/Unicode预分词/新增特殊token、真实模型词表/完整分词或语音、性能及其他平台声称。

## Agent 本地批量规划、客观 PCM 检查和断点续跑 CLI

详见 [批量规划契约、样例和原生构建](docs/BatchCli.md)。从可信项目根目录执行：

```sh
CWANG=0 wang run cli/Main.wang -- capabilities
CWANG=0 wang run cli/Main.wang -- plan cli/examples/Batch.example.json
CWANG=0 wang build-bin cli/Main.wang --backend native --no-plugins -o build-native
./build-native/wang-tts plan cli/examples/Batch.example.json
```

请使用自己专用的新输出目录。`plan` 只读取明确提供的有界本地清单，重复 ID、非法格式、预算超限和不支持的命令原子拒绝；输出结构化任务计划及确定性的非保密条件指纹，不输出台词或音色描述。不执行语音合成、ASR、模型推理或联网。`inspect-pcm <batch-manifest> <job-id> <raw-q31-file> <silence-abs-q31>` 对明确提供的有界原始 PCM 文件计算字节 SHA256 和客观 Q31 指标，绑定已校验的任务条件，不代表音色、台词、提供方或语义正确性。详见 [PCM 检查契约](docs/PcmInspection.md)。新增只读 `resume` / `verify-reuse` 使用调用方明确持有的有界 checkpoint、独立预期 producer 命名空间、任务条件及实际重新计算的 PCM 字节 SHA；元数据相符仅列为待检查，不代表已验证，不自动写入缓存、执行合成或验证提供方。详见 [断点续跑契约和样例](docs/ResumeCli.md)。`record-artifact` 校验明确的原 checkpoint 与旧记录 SHA，真实检查当前 PCM，输出规范化下一份 checkpoint 文本及 SHA，交由调用方进行 CAS 保存；CLI 不自动写入或覆盖。详见 [记录任务产物契约](docs/CheckpointRecord.md)。`evaluate` 绑定实际客观 PCM 指标、独立预期任务/模型 SHA、调用方明确提供的有界输出/比较文件的真实字节身份；不执行模型、不信任标签/置信度、不解读输出内容，语义结论始终 Unknown。详见 [评估证据契约及虚构样例](docs/EvaluateCli.md)。本轮实际新增 12 项模块执行、9 项真实源码 CLI 进程、一次原生构建及 6 项原生源码一致性进程；未重复旧套件或执行真实模型。实际新增 12 项模块执行、7 项源码 CLI 进程、一次本地原生构建和 7 项直接原生进程，包括对测试调用方自己保存的新临时 checkpoint 再执行 verify-reuse，原 checkpoint 未变。未声称持久化写入、实际模型或提供方。实际新增 9 项模块执行、9 项源码 CLI 进程、一次原生构建和 7 项独立原生进程（6 项源码输出一致，1 项原有检查兼容性验证），未重复旧套件。本轮新增 9 项模块测试、8 项真实源码 CLI 进程、一次本地原生构建、6 项独立原生进程验收（5 项源码输出一致及 1 项原有 plan 兼容性校验）；未重复旧套件或发布二进制。此前实际 Wang 1.1.0 macOS ARM64 CWANG=0：12 项模块增量测试、9 项真实源码 CLI 进程通过，另一次原生 Mach-O 可执行文件构建及 6 项独立原生进程验收通过，输出 JSON 与源码逐字节一致，退出码也一致。临时二进制已清理，未发布可执行程序、安装或验证其他平台及真实语音。

### 可选独立 ASR 开发者参考

隔离的免费托管环境中，Whisper tiny CPU 对一条原创合成语句真实转录，归一化 7 个词零错误，CLI 推理实测 1.706 秒。见[独立 ASR 实测](docs/ExternalAsrWitness.md)。不代表 Wang 原生推理、通用准确率、音质/情感评估或生产运行时依赖；产品 `evaluate` 的语义结论仍为 `Unknown`。

### 通用 Unicode 规范化

公开入口提供 `LoadCanonicalCompactTable(data, expectedRawSha256, maxBytes)` 与 `NormalizeCanonicalWithTable(table, input, maxInputBytes, maxScalars, maxWork)`，由调用方明确提供数据、原始字节 SHA 与预算。附带 Unicode 18.0.0 规范化数据 65,090 字节（1,002 个组合类、2,081 个分解、961 个可组合映射），保留独立 Unicode-3.0 许可。见 [原生 NFC 数据与实测](docs/Unicode18Canonical.md)。这是通用 NFC，不代表特定模型原始分词器兼容；预分词、附加 token 与真实词表仍待验证。Linux x64 stock CWANG=0 公开入口实际 Source、WBC、Native 各 1/1，入口与根模块的 ownership 检查通过（运行 53144658848）；保留此前直接 9/9，不重复旧测试。
