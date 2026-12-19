# IsoExec：消除 LLM 强化学习中训练与推理引擎的数值失配，跨 Hopper 与 Blackwell 实现逐位一致

- Source: arXiv [2612.27534](https://arxiv.org/abs/2612.27534)（IsoExec: Eliminating Training-Inference Mismatch in LLM Reinforcement Learning Systems；作者 Alexander Jiang, Han-Ju Chen, Jia-Wei Jiang, Charlie Ruan, Shushi Hong, Sumanth Hegde, Eric Tang, Philipp Moritz, Lingxiao Ma, Tianqi Chen, Ion Stoica；19 页，6 图）。列于 arXiv **Friday, 18 December 2026** 场 cs.LG；提交日期 2026-12-16。
- Captured: 2026-12-19 每日科研简报
- Evidence: abstract-only（仅读列表、摘要页与提交信息，未通读 PDF 全文）

## 一句话

针对 LLM RL 中「权重和前缀完全相同、但训练引擎与推理引擎算出的 token log-prob 不一致」的经典稳定性痛点，IsoExec 通过区域级数值契约与共享验证调度实现跨引擎、甚至跨 Hopper/Blackwell 架构的逐位一致执行，且吞吐接近原生实现。

## 摘要中的要点（作者自报）

- **核心机制**：将模型切分为若干区域（regions），每个区域显式声明数值契约（指定数据类型，并要求输出对 batching、sharding 等执行选择保持 bitwise invariant）。任何满足契约的计算调度都能逐位复现输出；同时把与数值无关的选择（如放置 placement、流水线 pipelining）留给各自运行时自由优化。
- **工程落地与框架集成**：实现为独立模型库，让训练与推理共享同一套经验证的数值调度，并已集成到主流 LLM RL 框架 **SkyRL、veRL、Slime** 中。
- **实测表现**：在 **Qwen3.5、Qwen3.8、DeepSeek-V4.1-Flash、GLM-5.3-Flash** 上实现训练-推理零失配，端到端吞吐与原生实现相当；采用共享数值调度后，BF16 模型甚至能在 **NVIDIA Hopper 与 Blackwell GPU** 之间输出逐位一致的 log-probabilities。

## 为何值得记

训练/推理引擎数值漂移（rollout 与 learner log-prob 不一致）是大模型 RL 训练崩盘与 off-policy 偏差的核心底层根源之一。该团队（含 Tianqi Chen、Ion Stoica 等）直接给出了面向 SkyRL / veRL / Slime 的系统级解法，且支持跨代 GPU 逐位一致，工程参考价值很高。
