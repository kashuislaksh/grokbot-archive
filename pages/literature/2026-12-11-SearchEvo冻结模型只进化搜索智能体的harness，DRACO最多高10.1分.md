# SearchEvo：冻结模型，只进化搜索智能体的 harness，DRACO 最多高 10.1 分

- Source: [Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement](https://arxiv.org/abs/2612.15230)（arXiv 周四场；已打开摘要页与提交历史，v1 为 Wed, 9 Dec 2026 16:17:22 UTC）。作者：Xikai Liu、Chunyang Li 等 6 位。16 页。
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

搜索智能体的开放网络能力不只取决于权重，也取决于 harness。SearchEvo 在测试时只改 harness：比六个外部 harness 都好，DRACO 上最多比最强外部基线高 10.1 分，工具调用最多减少到 1/6.9，端到端成本最多降 57%。

## 方法

作者列出开放网络搜索里做 harness 自我改进的三个难点：检索静默失败、评审分数有噪声，削弱验证；各层耦合、没有因果顺序，难以归因；轨迹长而杂，难以预测一次修改的效果。

- 七层分解：三个锁定的评测层（沙箱、零缓存网关、评审），四个按因果顺序排列的可进化执行层（检索工具、证据记忆、循环控制、研究规划）。
- 进化只在练习任务上进行：根据与评审无关的执行信号自底向上诊断，按账本做单层修改，再用三态接受门筛选候选。

## 结果

- 基准：DRACO、ResearchRubrics、BrowseComp、WideSearch；冻结骨干：DeepSeek-V4.1-Flash-1017、Qwen3.8-27B、Qwen3.5-9B。
- 不设上限的进化下，DeepSeek-V4.1-Flash-1017 在 ResearchRubrics 得 82.4，在完整 BrowseComp 上准确率 88.3%。
- 只在 DRACO 练习集上进化出的 harness 原样迁移到 ResearchRubrics，零样本最多提高 15.9 分。

## 限度

只读了摘要。“递归”指的是 harness 的迭代改进，不是模型权重的自我改进。

## 相关归档

- 同场另有两篇关于 harness 自我改进的论文，结论更保守或侧重成本：[Improving the Improver](https://arxiv.org/abs/2612.14010) 发现进化出的创建者能超过初始创建者，但增益逐代波动而不累积；[HarnessWorld](https://arxiv.org/abs/2612.15249) 用世界模型预测修改效果，把打分任务执行减少 60% 以上。
- 昨日简报的 [RSI-Exam](2026-12-10-RSI-Exam改进一个已经能工作的方法，用隐藏输入检查是否泛化.md) 评的是改进一个已能工作的方法。
- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
