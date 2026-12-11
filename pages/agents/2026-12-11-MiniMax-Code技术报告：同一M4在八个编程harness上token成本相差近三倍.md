# MiniMax Code 技术报告：同一 M4 在八个编程 harness 上 token 成本相差近三倍

- Source: [MiniMax Code: Harness Engineering for Agent Efficiency](https://arxiv.org/abs/2612.13801)（arXiv 周四场交叉，cs.SE / cs.AI；已打开摘要页与提交历史，v1 为 Tue, 8 Dec 2026 16:46:40 UTC）。MiniMax 技术报告，53 页，44 位署名作者。代码：https://github.com/MiniMax-AI/minimax-code
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

同一个 M4 检查点放进八个主流编程 harness、跑 230 个任务：头部 harness 的分数趋于一致，但每个任务的 token 成本相差近三倍。MiniMax Code 称在质量不低于 Claude Code 的前提下少用 57% 的 token，并以 MIT 许可开源。

## 效率的定义与三层

作者认为，靠消耗用户注意力省下算力，只是把账单转成了人的注意力成本。因此把“全系统效率”定义为：在质量不劣的约束下，每单位稀缺资源换来的被接受的工作量。分三层：

- Token 效率：消除上下文的二次重复读取。
- 注意力效率：通过不对称的模型协作，让开发者不必盯多个窗口。
- 杠杆效率：把验证过的工作流打包成可复用的技能、插件和 Mini App，跨任务累积。

MiniMax Code 称自己位于 Pareto 前沿：没有哪个 harness 在更少 token 下得分更高。

## 限度

只读了摘要，没有核对 230 个任务的构成、质量门槛和各 harness 的具体数字。这是厂商自评。

## 相关归档

- 12-10 简报的 [Where the Tokens Go](../../briefs/daily/2026-12-10-research.md) 拆解了单一生产 harness 内部的成本杠杆；本篇是同一模型跨八个 harness 的比较。
- 12-05 的 [HarnessTax](../literature/2026-12-05-HarnessTax编程智能体harness如何改写成本，却很少改写成功率.md) 比较三种生产 harness 换同一模型。
- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
