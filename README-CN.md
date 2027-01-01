# wang-tts

[English](README.md) | 简体中文

用于游戏角色配音的纯 Wang 可选基础库。现阶段已具备模型无关的角色音色、情绪、文本、音高、语速、版本、采样率与输出预算契约；**尚未实现神经网络文字转语音推理**。角色声明支持合成设计或已获授权的音色来源，但字段声明不等于真实授权。使用方必须独立获得权利和许可，不能把声明当作验证。仅提供 `ValidateVoice`、`AdmitSpeech`、`ValidatePcm`；不联网、不执行程序、不下载模型、不调用真实语音服务。输出使用可接入 WangAudio 的有界 Q31 PCM 数据格式。

语言保持纯净，TTS 与 ADK/AI 独立。当前官方 Wang 1.1.0 macOS ARM64 `CWANG=0`：严格所有权检查通过，三个小样本用例分别 VM、WBC、原生 AOT 实际通过，无不支持项。全零 PCM 仅是几何测试，不是生成语音。没有证明音质、角色音色、实际同意或跨端生产能力。

详细开发约束与后续真正的 Wang 原生推理路线见 [PLAN.md](PLAN.md)。

## SafeTensors 模型头部解析

`InspectModelHeader(prefix,logicalFileBytes,maxHeaderBytes,maxTensors)` 接受调用方提供的精确 8 字节长度及 JSON 头部、完整逻辑文件长度，返回类型化 tensor 名、dtype、shape、相对数据段起止偏移。不读模型文件、不加载任何权重、无网络。支持 F32、F16、BF16、F64、整数常用宽度和 BOOL 的布局验证，支持标量与零长度 tensor。拒绝重复解码键、错误字段、无效范围、计算溢出、空洞、重叠及超限输入；不验证权重内容、哈希、文件真实长度或音质。Wang1.1.0 macOS ARM64 CWANG=0：严格检查通过，新合成测试 VM/WBC/Native 各4/4，原语音契约 VM3/3。1 TiB 逻辑 tensor 仅验证小头部，不创建大文件。
本地纯 Wang 推理、AI 角色音色/情绪、原创音色设计、获授权参考音频、CPU/GPU、量化和高性能 CLI 批处理的具体路线见 PLAN；当前未实现这些推理能力。
