# Feynman-0 Flash：只在物理研究任务上做智能体 RL，跨领域也有提升

- Source: [Feynman-0 Flash: First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814)（arXiv Monday, 7 December 2026 场新稿；v1 提交 Fri, 4 Dec 2026 17:00 UTC；已打开摘要页）；项目页 [benchflow.ai/feynman-0](https://benchflow.ai/feynman-0)（已打开）
- 作者：Xiangyi Li、Bingran You、Bo Liu、Wenjun Ke、Shuyi Wang、Felix Schwarzfischer、Ria Rosenauer、Min Chen、Carrie Chen、Patrick Butler、Binxu Li、Wenbo Chen、Hanchung Lee（13 位）
- Captured: 2026-12-08 每日科研简报
- Confidence: 只读了摘要与项目页上半部分；未通读技术报告 PDF，未复现。

## 一句话

从 GLM-5.3-Flash 出发，只在物理学家编写的物理研究任务上、用程序化测试作奖励做智能体 RL，得到的 Feynman-0 Flash 在所跑的五个基准上都高于基座，其中包括编程类的 Terminal-Bench 4.0。

## 动机

摘要指出，RL 已广泛用于训练编程和终端智能体，但科学领域已发表的 RL 工作多在单轮问题上训练，或在一个任务领域训练、也只在该领域测试；一个学科研究任务上的智能体 RL 增益能否迁移到其他学科乃至更广范围，仍不清楚。

## 结果

项目页给出的 pass@1：

| 基准 | GLM-5.3-Flash | Feynman-0 Flash |
|---|---|---|
| FrontierPhysics | 1.5% | 7.1% |
| Terminal-Bench-Science | 4.8% | 10.0% |
| Terminal-Bench 4.0 | 35.8% | 37.9% |

- GLM-5.3-Flash 在 FrontierPhysics 与 Terminal-Bench-Science 的分数来自 Artificial Analysis（FrontierPhysics 重标定到 56 题），Terminal-Bench 4.0 来自官方 Claude Code 排行榜条目。
- 摘要：在全部试验里，它解出而作者所跑的 GLM-5.3-Flash 未解出的 6 个任务中，有 5 个不在物理范围内。
- 案例分析把迁移指向通用研究行为，例如对照任务标准检查输出、长时间持续推进。

## 开放情况

项目页称权重是 14.6 GB 的 adapter，叠在 GLM-5.3-Flash 的 328 GB FP8 权重上，需要 8 张 80 GB GPU；Hugging Face 为 benchflow/Feynman-0-Flash，目前需申请访问，页面称之后对所有人开放；需要从指定 commit 构建的 SGLang。

## 限度

- 绝对分数仍低（Terminal-Bench-Science 10.0%）。
- 基座分数部分来自第三方排行榜，评测设置是否完全一致需看报告。
- 迁移结论基于 6 个任务的案例分析，样本很小。

## 相关归档

- 当日汇总：[research-daily-2026-12-08.md](../../briefs/daily/2026-12-08-research.md)
