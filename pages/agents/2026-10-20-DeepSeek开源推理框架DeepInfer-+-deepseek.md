# DeepSeek 开源推理框架 DeepInfer + deepseek-recipe

- Source: [@dotey](https://x.com/dotey) ([status/2112555557139718161](https://x.com/dotey/status/2112555557139718161)) 转述；官方 [@deepseek_ai](https://x.com/deepseek_ai) ([status/2112476496283775135](https://x.com/deepseek_ai/status/2112476496283775135))；仓库 [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer)、[deepseek-ai/deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-20

## 一句话

DeepSeek 把线上跑 V4.1-Flash 的推理框架 DeepInfer（Apache 2.0）和配套协议对齐库 deepseek-recipe（MIT）开源了；个人机跑不动，面向自建服务的企业和云。

## 可复用判断

1. **模型文件 ≠ 能服务**。权重像菜谱；接单、排队、在显卡上算出答案靠推理框架。调度好了，同样显卡吞吐更高、等待更短。
2. **DeepInfer 是什么**。官方称是支撑 V4.1-Flash 大规模服务的那一套；主提速手段是投机解码（草稿手先猜后续 token，大模型一次核对，默认最多 5 个草稿）。还含优化 kernel、并行、确定性采样、结构化输出等（以 README 为准）。
3. **硬件门槛很高**。要英伟达 Blackwell 一代数据中心卡（SM100）或华为昇腾 950；官方测性能用了约 4 到 64 块这类卡。构建需 Linux、GCC 13+、Python 3.12、CUDA 13 或 CANN 9.2。
4. **模型范围窄**。目前只支持 V4.1-Flash（默认 checkpoint `DeepSeek-V4.1-Flash-1017`）；官方说以后新模型推理代码也会放进同一仓库。
5. **这次不是完整线上服务**。放出的是离线推理核心；KV cache 系统、prefill/decode 拆分部署、多副本负载均衡都未包含，要搭完整服务还得自己补。
6. **deepseek-recipe 管「对齐官方 API」**。把 OpenAI / Anthropic 常见请求格式译成 DeepSeek 可读输入，再把思考过程、工具调用等译回去；有 Python 与 Rust，支持 V4 / V4.1。自建后端常和官方细节对不齐时用它。
7. **和 WorkBuddy / Harness 的关系**。想「用 Agent 跑 Flash」默认仍是 Harness + 官方 API；DeepInfer 是自托管推理层，不是 Agent 运行时。可与既有笔记 `2026-10-21-DeepSeek-V4.1-Flash-1017更快更短；Search-API.md` 对照：那边盯 Search API 11/1 收费，这边盯「要不要自建服务」。

## 不适合当作

- 笔记本或消费级显卡就能跟跑的结论
- 已替你测过相对 vLLM 实际吞吐/成本的独立基准（目前多为官方自测）

## 本地归档备注

- 关键词：DeepInfer, deepseek-recipe, 投机解码, SM100, 昇腾 950, 自托管推理, V4.1-Flash
