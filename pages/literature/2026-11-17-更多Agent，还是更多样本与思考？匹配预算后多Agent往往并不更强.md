# 更多 Agent，还是更多样本与思考？匹配预算后多 Agent 往往并不更强

- 论文：[More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs](https://arxiv.org/abs/2611.17610)（[HTML](https://arxiv.org/html/2611.17610v1)），arXiv 2026-11-13 提交，周一（11-16）挂牌；作者 Seyed Mahmoud Sajjadi Mohammadabadi
- 摘要页给出复现与审稿工具：[github.com/mahmoudsajjadi/pace](https://github.com/mahmoudsajjadi/pace)（本批未打开仓库内容）
- Captured: 2026-11-17 每日科研简报
- Confidence: 数字来自已打开的摘要页，未打开 PDF。作者自己强调：相对单次 greedy 的对比会把「协调」与「多样本 / 更多推理计算」混在一起。

## 一句话

这篇合成评估把已有的多 Agent 语言模型实验，按资源向量和四级基线梯子重新对齐。对**匹配样本数或资源预算**的基线，多 Agent 准确率平均低 **0.042**，在 **74%** 的可比对照中持平或更差。

## 设置

作者认为，常见写法是拿「会互相通信的多 Agent」去对比「单次 greedy」，这会把协调效果与抽样次数、推理计算混在一起。文中汇总 **9** 项主要实证评估、**516** 种多 Agent 配置，按六维资源向量 (R) 组织，并设四类基线梯子。

## 主要结果

- 相对单次 greedy（Category A），多 Agent 的准确率差异总体为负；去掉贡献最大的那一项研究后，差异接近零。
- 相对匹配样本数（Category B）或资源预算（Category C）的基线，多 Agent 平均准确率差为 **-0.042**；对数几率上的多层随机效应模型在敏感性检查中仍为负。
- 在这些可比对照里，多 Agent 准确率有 **74%** 等于或低于基线；几乎所有被评估研究的研究均值都非正。
- 在同时报告两类基线的研究里，从 greedy 换成带抽样的基线，准确率差异平均再移 **-0.038**。

作者的解释是：当各 Agent 看到的是同一份证据时，相互通信并不增加信息。要出现正收益，需要分割证据、引入外部验证，或跨模型的误差多样性。摘要还提到提供审稿清单和核算工具。

## 为何值得记

以后看到「多 Agent 超过单次调用」的数字，应先问对照是不是只比了 greedy，以及预算是否对齐。这不否定所有多 Agent 设计，但把默认预期从「加 Agent 就更好」改成「先对齐计算再谈协调」。

## 相关归档

- 本批日报：[research-daily-2026-11-17.md](../../briefs/daily/2026-11-17-research.md)
