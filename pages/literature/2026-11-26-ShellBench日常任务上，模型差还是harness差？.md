# ShellBench：日常任务上，模型差还是 harness 差？（arXiv:2611.32946）

- Source: [ShellBench: What Matters More for AI Agents, Models, or Harness for Everyday Tasks](https://arxiv.org/abs/2611.32946)（Vincent Koc 等。周三 2026-11-25 新稿，17 pages。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-26 每日科研简报
- Confidence: 模型与 harness 的百分数来自已打开的摘要。任务来自「超过 1000 万用户请求」的抽样与改写，公开比例为 20%；其余细节与安全指标的完整定义在 PDF 里，本批未打开。

## 一句话

面向普通人的日常智能体，用户很难判断该换模型还是换 harness。ShellBench 用带凌乱文件和干扰数据源的真实工作区，同时打正确率和安全性，比较 12 个模型与 5 套 harness。

## 设定与主要数字

基准含 **100** 个日常任务，来自超过 **1000 万** 条用户请求；每个任务放在有凌乱文件和竞争性数据源的工作区里。评估覆盖 12 个模型、5 套智能体 harness、3 个推理档，共 **53,100** 次 rollout，其中 **20%** 的任务计划公开。

摘要中的主要结果：

- 模型选择的影响大于 harness 选择，但领先的三个模型只差 **1.1** 个百分点：GPT-6 Astra 为 **62.5%**，GPT-6.1 Sol 为 **61.4%**，且 Sol 每次尝试的估计 token 成本约为 Astra 的六分之一。
- harness 对正确率和安全性影响都不大：五个 harness 的 pass@1 介于 Claude Code 的 **42.9** 与 OpenClaw 的 **45.2** 之间。

这是在该基准、该组模型和 harness 上的比较，不能直接外推到专业编程或长程科研任务。
