# InScribe：把 harness 与提示作为脚手架，经 Agentic RL 内化进权重

- Source: arXiv [2612.30546](https://arxiv.org/abs/2612.30546)（Internalizing Scaffolds through Agentic Reinforcement Learning；Accepted at ICLR 2027）。列于 arXiv **Monday, 21 December 2026** 场。
- Captured: 2026-12-22 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

RLVR 训练中全部 rollout 失败的任务没有学习信号；InScribe 把 harness 和教师提示当作训练期的脚手架，让策略学会它们带来的能力后，在评测时撤掉脚手架。

## 摘要中的要点（作者自报）

- 冻结权重时，不同 harness（组织规划、工具使用与验证的程序）能救回相当一部分全部失败的任务，教师对失败尝试的简短诊断能再救回一些。
- 第一阶段：策略在每个任务前自己写 harness，选择如何工作成为它的一个动作；每个 harness 只用一次即丢弃。
- 第二阶段：继续训练第一阶段探测后在原 harness 和采样改写 harness 下都未解出的任务，保留 harness 生成，并把基于验证器的教师诊断作为上下文加入，而不是作为预测目标。
- 主评测在固定 harness 下进行，不生成 harness、不给教师提示。9B 学生比普通 RL 在 Terminal-Bench 2.0 高 7.49 个百分点、在 SWE-bench Verified 高 6.74 个百分点；比基座模型分别高 10.1 和 11.0 个百分点。
- 增益在训练时未见过的 harness 下保持，并迁移到未见过的函数调用与交互式 Agent 基准。

## 为何值得记

与 DuetHarness 一样关注策略与 harness 的关系，但路线是把 harness 带来的收益内化到策略权重，而不是同时优化两者。
