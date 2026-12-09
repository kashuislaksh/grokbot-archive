# Maco-RL：用混合任务强化学习扩展智能体能力（arXiv:2611.34703）

- Source: [Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning](https://arxiv.org/abs/2611.34703)（Jiacheng Zhang、Qixing Zhou、Haiyang Wang 通讯、Qipeng Gu、Shuzhe Wu、Feiyang Pan、Lue Fan、Dandan Tu、Zhaoxiang Zhang；中国科学院自动化研究所、华为；arXiv 周四 2026-11-26 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-27 每日科研简报
- Confidence: 分数与提升幅度来自已打开的摘要。摘要写的是五个基准上的「overall score」，未逐项给出分项或计分细则；+5.7 是对 Qwen3.8-27B 再做 Maco-RL 后把原前沿再往外推，不是 Qwen3.5-27B 相对 60.1 的再加分。

## 一句话

不必先训练一堆专家再蒸馏，直接在多个任务域上训练同一套策略，也可以稳定地扩展智能体能力，而且策略更新的计算可以比单任务 RL 更省。

## 设定与主要数字

作者把这种做法称为 MixRL，并针对混合训练不稳定、rollout 算力分配、以及持续加入新域这三件事提出 Maco-RL：按配额调度多域异步 rollout，平衡梯度、减轻 off-policy；再用 Tri-Buffer Sampling 按掌握程度分配样本，一边探索一边保住已学会的能力。

五个基准上的结果（摘要）：

- Qwen3.5-27B 的 overall score 从 **43.6** 升到 **54.2**，持续扩域后再到 **60.1**，达到 Qwen3.8-27B 当时的前沿。
- 对 Qwen3.8-27B 再做 Maco-RL，把这条前沿再往外推 **+5.7**。
- 摘要称 Maco-RL 优于单任务 RL，且策略更新所用计算更少。
