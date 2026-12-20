# REINFORCE-K：保留不裁剪的重要性采样，用前向 KL 惩罚稳定异步 RL

- Source: arXiv [2612.27713](https://arxiv.org/abs/2612.27713)（REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling；作者 Jian Hu, Yifan Zhang, Binfeng Xu, Hao Zhang, Linglin Jing, Shaokun Zhang 等，含 Jan Kautz、Yi Dong）。列于 arXiv **Friday, 18 December 2026** 场 cs.LG；提交时间 2026-12-17 01:09 UTC。
- Captured: 2026-12-20 每日科研简报
- Evidence: abstract-only（仅读摘要页与提交信息，未通读 PDF 全文）

## 一句话

针对异步 RL 中 rollout 引擎与训练器概率不一致的问题，REINFORCE-K 保留不裁剪的重要性采样，只增加一项前向 KL 惩罚，让训练器贴近引擎记录的概率，无论失配来自权重滞后还是 kernel 差异。

## 摘要中的要点（作者自报）

- 问题：异步 RL 允许模型在 rollout 生成期间继续学习，但引擎权重更旧（权重滞后）且数值 kernel 不同（kernel 失配），导致同一 token 概率不同。
- 现有做法：mask 和裁剪以牺牲精确性换稳定；训练-推理不变性（TII）通过工程手段消除 kernel 失配来保持重要性采样精确，但难以做到，且处理不了权重滞后。
- 理论：在重要性比率有界时，该惩罚限制重要性权重的方差，同时每个 token 的奖励更新保持无偏。
- 实验：在真实软件环境的长程工具调用 Agent 上，35B MoE 取得最佳留出集结果；让样本 mask 会崩溃的较弱稠密 9B 模型继续训练。推理任务的受控对比中，不做 kernel 工程时，其稳定性与准确性与带 TII 的重要性采样相当，而 token 上限和 mask 会崩溃、样本 mask 会退化；在更大策略滞后下仍稳定。

## 与 IsoExec 的关系

[IsoExec](2026-12-19-IsoExec消除LLM强化学习训练与推理引擎数值失配.md)（12-19 简报）通过数值契约让训练与推理逐位一致；REINFORCE-K 不消除差异，而是在损失中加入正则来容忍差异。两者针对同一类训推失配，路线互补。

## 为何值得记

异步 RL 的稳定性直接影响大模型 RL 后训练的吞吐，这篇给出一个实现简单、同时覆盖权重滞后与 kernel 失配的方案。
