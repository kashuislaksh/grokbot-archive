# RHE：用行为准则解耦自进化 Agent Harness 的目标与实现

- Source: arXiv [2612.33053](https://arxiv.org/abs/2612.33053)（From Failures to Evolution: Behavioral Rubrics for Self-Evolving Agent Harnesses；Ruishan Fang, Xin Ye, Huaisheng Zhu, Bowen Ding, Jingang Wang, Zhengyu Chen, Tao Lin；Submitted 2026-12-20，列于 arXiv **Tuesday, 22 December 2026** 场；HF Daily Papers 7 upvotes）
- Captured: 2026-12-23 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

RHE 在执行失败证据与具体 Harness 代码修改之间引入与实现无关的“行为准则（behavioral rubrics）”作为中间接口，让自进化 Agent Harness 学到的改进能跨提示词、记忆、工具与跨环境迁移。

## 摘要中的要点（作者自报）

- **痛点**：不改模型权重、通过自动演化外部 Agent Harness（上下文、工具与执行策略）实现递归自改进是实用路线，但现有方法直接把执行轨迹反馈映射成具体代码/提示改动，缺少“Agent 应当做到什么”与“Harness 具体怎么实现”之间的中间规范。
- **方法（Rubric-Guided Harness Evolution, RHE）**：引入行为准则作为中间层，刻画期望行为、适用上下文与边界约束，并将其与具体实现（prompts、memory、tools、middleware）解耦；配合分层经验记忆保存“执行证据 → 行为准则 → 历史实现”的溯源，支持多轮演化复用。
- **结果与迁移**：在 SWE-bench Verified 与 AppWorld 三个基座模型上持续优于既有 harness 进化与经验自改进方法；跨环境迁移实验显示，在 SWE-bench Verified 上发现的行为准则可直接有效迁移至 AppWorld。

## 为何值得记

与 12-22 收录的 [InScribe](2026-12-22-InScribe把harness与提示作为脚手架经Agentic-RL内化.md) 和 [DuetHarness](2026-12-22-DuetHarness策略与harness交替协同优化.md) 形成对照：冻结权重做 Harness 进化时，把经验沉淀为实现无关的 rubric 是避免过拟合单条轨迹的关键抽象。
