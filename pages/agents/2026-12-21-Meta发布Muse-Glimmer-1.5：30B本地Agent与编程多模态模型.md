# Meta 发布 Muse Glimmer 1.5：30B 稠密多模态模型，主打本地运行的 Agent 与编程能力

- Source: [Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models](https://research.meta.ai/blog/muse-glimmer-1-5)（Meta AI Research 博客，2026-12-18）；[Hugging Face meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)（仅核对许可证标签 apache-2.0）
- Captured: 2026-12-21 每日科研简报
- Evidence: official-blog（已读官方博客正文；未通读评测方法报告）

## 一句话

Meta 在 12-18 发布 300 亿参数的稠密多模态模型 Muse Glimmer 1.5，架构沿用 1.0，主打在 Mac 或单张消费级 GPU 的 PC 上本地运行 Agent 与编程任务。此前 12-19、12-20 科研简报未收录。

## 要点（官方自报）

- 原生多模态，接受图像与视频输入；保留 1.0 的 low 到 xhigh 可控推理强度，以及 scaffold / harness 兼容性。
- 评测表（xhigh）中，AA-Briefcase v1.1 Elo 1,547（1.0 为 480，Qwen4-35B-A3B 为 1,485）；DeepSWE v1.1 74.1（1.0 为 4.4，Qwen4-35B-A3B 为 63.0）；Terminal-Bench 4.1-AA 34.9；OSWorld v2.1 32.1。ScreenSpot Pro 原图/带 Python 为 72.6 / 83.9，略低于 Inkling 2 Mini 的 76.5 / 87.7。
- 效率：官方称推理轨迹更短、工具调用更少；Artificial Analysis Intelligence Index v5.0.2 上 xhigh 得分 34，共用 88.65M 输出 token。
- 本地部署：发布 INT4 与 NVFP4 两个量化版本和 DFlash-2 投机解码 drafter；权重加 100 万 token KV cache 约 22.1 GiB（INT4）/ 21.8 GiB（NVFP4），不含运行时缓冲；配合 4-bit KV cache 量化，32 GB 内存可放下 100 万 token 上下文。量化平均精度损失 2.0%（INT4）/ 1.3%（NVFP4）。
- 同时开源基于 PyTorch、ExecuTorch、Helion 的本地推理包 muse-inference；支持 llama.cpp、ExecuTorch，可用 vLLM、SGLang 服务，可用 TorchTitan 微调。

## 为何值得记

30B 级别本地可部署模型在 Agent 与编程基准上相对 1.0 提升很大，是「本地 Agent 模型」路线的一个参照点；数字均为发布方口径。
