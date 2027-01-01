# Pedagogical RL：用特权信息主动采样「可自教」轨迹

- Source: arXiv [2612.47284](https://arxiv.org/abs/2612.47284)（cs.LG / cs.AI / cs.CL，2026-12-29 提交，2026-12-31 挂牌）
- Captured: 2027-01-01 08:40（北京时间）
- Evidence: abstract-only
- Authors: Souradip Chakraborty, Noah Ziems, Furong Huang, Meng Jiang, Amrit Singh Bedi, Omar Khattab

## 一句话结论

常规 on-policy RL 只用特权信息（标准答案、执行反馈等）去**打分**，导致模型在超纲难题上采样效率极低；**Pedagogical RL** 训练模型把特权信息转化为「每一步在无特权信息时也可达」的**可自教轨迹（self-teachable rollouts）**，在 3B–14B 模型的编程/竞赛数学上提升 **10%–40%**，在 Agentic Search 与分子生成上提升 **170%–200%**。

## 核心思路与结果（据摘要）

1. **核心问题**：On-policy RL 在超出模型当前能力的任务上必须靠暴力算力碰运气才能采到正确轨迹；而直接把特权信息塞给模型生成的解，又往往包含无特权时无法复现的「偷看答案式」跳跃。
2. **方法**：Pedagogical RL 训练模型利用特权信息主动采样既正确、且每一步在剥离特权信息后仍处于模型自身可达分布内的轨迹，替代纯靠算力撞大运的 on-policy 探索。
3. **主要结果**：在 3B–14B 模型的高难度推理与智能体任务上全面优于 on-policy RL 与 on-policy 自蒸馏——回归、编程与竞赛数学大多提升 **10%–40%**，分子生成与 Agentic Search 提升 **170%–200%**。

## 局限与后续验证点

- 当前为 `abstract-only` 初筛，需读正文确认「每步可达性」的数学定义、训练损失形式以及是否依赖多阶段课程调度。
