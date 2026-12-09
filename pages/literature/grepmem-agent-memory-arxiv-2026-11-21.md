# GrepMem：用纯文本日志和正则搜索做长程 Agent 记忆（arXiv:2611.25123）

- 论文：[Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123)（Ziyan Yang、Taiwei Shi、Jieyu Zhao，南加州大学；11-20 挂牌）
- 本批打开了列表摘要和[摘要页](https://arxiv.org/abs/2611.25123)，未打开 PDF。摘要页提到 Code 与 Interactive Demo，本批未解析到可点击的仓库地址。
- Captured: 2026-11-21 每日科研简报
- Confidence: 准确率和百分点均来自摘要，未独立核对实验或代码。

## 一句话

不预先决定该记住什么、也不做有损压缩：把 Agent 的完整历史追加写成纯文本日志，需要时用正则搜索召回。在作者的 RL 对照里，这种做法远高于摘要或遮罩基线，并处在准确率–费用的前沿。

## 方法

长程 Agent 常会超出上下文窗口。现有做法依赖摘要、遮罩或结构化记忆，必须在尚不知道未来需求时就决定保留什么、如何检索，因而可能丢掉后来用得上的细节。GrepMem 只有两部分：一份只追加、不改写的完整历史纯文本日志，以及一个按需召回的正则搜索工具。它不需要嵌入、检索索引、记忆抽取或额外模型。

作者用强化学习训练 Qwen3.5-9B，并在五种上下文管理策略下对照，评测包括多问题研究会话、长流召回，以及针对 Agent 轨迹的问答。

## 摘要中的结果

- ContextBench 准确率 **95–97%**，有损基线最多 **21%**。
- 在 BCP-Multi 上比 SUPO 的摘要方法高 **8.8** 个百分点。
- 作者称，当输入流变长时仍然有效，并在全部五项评测上处于准确率–token 成本的 Pareto 前沿。
- 摘要页开头的图注还提到与 SUPO（摘要压缩）和 Masking（丢掉较旧的工具输出）以及 MemGPT 的对照，细节在 PDF 里，本批未打开。

## 相关归档

- 本批日报：[research-daily-2026-11-21.md](../../briefs/daily/2026-11-21-research.md)
