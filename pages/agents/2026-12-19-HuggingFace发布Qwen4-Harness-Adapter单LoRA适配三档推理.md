# Hugging Face 发布 Qwen4 Harness Adapter：单个 LoRA 适配三档推理强度，高档思考花低档 token

- Source: [The finest Qwen4 harness adapters: a single LoRA adapter for efficient agentic coding at every reasoning level](https://huggingface.co/blog/qwen4-harness-adapters)（Hugging Face / Younes Belkada 等，2026-12-18）
- Captured: 2026-12-19 每日科研简报
- Evidence: official-blog（已读官方博客正文与相关工作对比表）

## 一句话

Hugging Face 开源 `Qwen4-35B-A3B-pi-adapted` 及其训练配方：冻结基座、仅在 Pi 编码 Agent harness 内用异步 GRPO 训练一个 LoRA，即可同时覆盖 `low` / `high` / `xhigh` 三档推理预算，在 SWE-bench Pro Hard 上实现「`high` 档解决率、`low` 档以下的 token 消耗」。

## 核心要点

- **核心指标（作者自报）**：在 **SWE-bench Pro Hard** 上，`Qwen4-35B-A3B-pi-adapted` 在 `high` 推理强度下与基座模型达到相同解决率 **69.3%（avg@3）**，但每条已解任务的输出 token 数比**基座模型 `low` 档**还少 **21%**。官方同步提供了 LoRA 权重及可直接用 `llama.cpp` 本地运行的合并 GGUF。
- **训练配方**：使用 TRL 的 `AsyncGRPOTrainer`，在 `UltraTerminal` 软件工程与终端任务数据集上、围绕 Pi coding agent 的真实提示词与工具链做在环 RL，只更新 LoRA 权重、基座保持冻结。相比早期仅针对单一推理档位（如关闭思考或仅 `xhigh`）训练的适配器，新版一次适配全部三档。
- **预算感知 RL 横向梳理**：博文汇总了近期多家实验室控制思考预算的主流训练配方，具有很好的索引价值——包括 MiniMax-M4（联合 CISPO + MOPD + 指数衰减长度/轮次惩罚）、DeepSeek-V4.1-Flash（连续标量预算 $b\in[1,100]$ + 联合 RL 后 OPD）、Baidu ERNIE（联合 GSPO + 密集 KL）、NVIDIA Nemotron 3（effort tag + SFT 截断 3–12% 硬预算）、ThinkDial（分模式 SFT + DAPO）与 Nibbling（领域 GRPO + MOPD）。

## 为何值得记

「不重训基座、只针对特定 Agent Harness 训小 LoRA 降本提速」正成为开源编码 Agent 的实用范式；同时这篇博文对 2026 年底主流推理预算 RL 方法的对照表非常清晰。
