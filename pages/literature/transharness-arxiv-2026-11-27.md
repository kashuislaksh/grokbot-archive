# TransHarness：让 harness 进化不再只拟合进化基准（arXiv:2611.33757）

- Source: [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/abs/2611.33757)（Tianze Xia、Zimo Wang、Heng Tong、Zhaoxiang Liu、Shiguo Lian、Fan Huang、Wenyu Liu、Yunchao Wei、Xinggang Wang；arXiv 周四 2026-11-26 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-27 每日科研简报
- Confidence: 76.4% / 95.5% 以及相对 GPT-6 Astra 的 +2.4 / +5.6 个百分点来自摘要。这是在多种强模型和多种轻重 harness 上、用分布外的 300 条源轨迹做可迁移进化后的数字，不是「只换模型、不改 harness」的裸模型分。摘要未列出全部对照方法和分项。

## 一句话

只进化 harness、不改模型权重，也可以提升编码智能体；但若进化过程拟合了自己的进化基准，增益往往带不到新任务。TransHarness 从「同一任务的成功 vs 失败」对比里学可迁移的干预策略，并把增益做到了新的基准上。

## 设定与主要数字

策略把执行上下文触发器和诊断性指引绑在一起，做依赖当前任务证据的检查与纠正，而不是把源任务的现成解法搬过去。跨任务回放和独立的语义筛选，用来留下那些有选择地介入、并且纠正依据来自当前任务的策略。作者另外准备了一套独立的进化集，做跨分布迁移，并在多个强模型、轻量与成熟 harness 上做交叉基准评估。

- 只用测试分布之外的 **300** 条源轨迹，TransHarness 就能在不同的目标基准上继续提高已经很强的智能体。
- 摘要给出的最新结果是 DeepSWE v1.1 **76.4%**、Terminal-Bench 2.1 **95.5%**，分别比最强基线模型 GPT-6 Astra 高 **2.4** 和 **5.6** 个百分点。
