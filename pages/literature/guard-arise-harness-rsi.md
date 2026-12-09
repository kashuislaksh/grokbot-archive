# 不改权重的 harness 自我改进：GUARD 与 ARISE（arXiv 周四场）

- 论文：
  - [GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance（2611.23476）](https://arxiv.org/abs/2611.23476)（Minghe Zhang、Xuetao Kang、Yifei Ming、Yanfei Chen、Han Yu、Yufan Zhuang、Chen-Yu Lee）
  - [ARISE: Practical Self-Evolving Memory for Accurate and Cost-Efficient Enterprise Agents（2611.23588）](https://arxiv.org/abs/2611.23588)（Jiangyun Zhang、Zhou Tang、Kristen Surrao、Zhiyu Chen 等）
- 均为 arXiv 周四（11-19）挂牌。本批打开了列表摘要，未打开 PDF。
- Captured: 2026-11-20 每日科研简报
- Confidence: ARISE 的百分点来自摘要；GUARD 摘要只写「持续提升」和「显著减少部署 token」，未给具体分数。与 11-19 简报中的自我改进论文主题相近，但是新的一天挂牌，不是重复条目。

## 一句话

两篇都把可改的部分放在冻结基座模型之外的 harness / 记忆上，并强调没有外部打分器时，自我编辑容易回退、遗忘或把失败课当成成功。

## GUARD（2611.23476）

作者认为：把任务拆成执行前的自检，并用定向 regret 指导 harness 更新，可以避免把「新弄坏的」和「本来就不会的」混在一个标量分数里。每轮用这些自检给轨迹打分，钉住已掌握的规则、优先处理新破坏的行为；并行候选编辑用无 critic 的组相对适应度选择。Soft-HURT 门只在收益大于回退时才晋升编辑，并称对其门控缓冲区有不回退保证。测试时只用一份冻结 harness、单次前向。摘要称在记忆、技能演化、持续任务流和领域推理基准上持续提升，没有灾难性遗忘或记忆污染，并显著减少部署 token。具体分数摘要未给。

## ARISE（2611.23588）

ARISE 从自身失败中演化记忆，不更新权重、工具或工作流逻辑。用部署模型自己或教师模型归因失败、提出修正，先做成可检索的微记忆，再合并成宏观规则，且只在留出准确率上升时接受规则更新。在 SOP-Bench 与 $\tau^2$-bench 的 14 个企业工作流域、5 个模型上：用 Claude Opus 4.6 做归因与合并的 ARISE-Teacher，相对基线在 SOP-Bench 提高 **10.9** 个百分点、在 $\tau^2$-bench 提高 **5.8** 个百分点，并分别比 GEPA 高 **1.4** 和 **4.5** 个百分点；用部署模型自己做归因的 ARISE-Self 在 SOP-Bench 仍提高 **10.0** 个百分点。ARISE-Teacher 还称模型调用少 **4.0%**、输出 token 少 **5.2%**，每任务费用约低 **1.0%**。

## 相关归档

- 昨日同主题：[self-improving-agents-arxiv-2026-11-19.md](self-improving-agents-arxiv-2026-11-19.md)
- 本批日报：[research-daily-2026-11-20.md](../../briefs/daily/2026-11-20-research.md)
