# 智能体技能的效果取决于它是否补上了任务没写出的定位信息

- Source: [What Makes an Agent Skill Effective?](https://arxiv.org/abs/2612.12725)（arXiv 周三场，列表标 Wednesday, 9 December 2026；已打开摘要页与提交历史，v1 为 Tue, 8 Dec 2026 08:25 UTC）。作者：Md Juhaer Adittya Pasha、Yash Ram Nimbalkar、Aishwarya Pramod Sawant、Parthosarothi Mahottam、Xiao Cheng。
- Captured: 2026-12-10 每日科研简报
- Evidence: abstract-only

## 一句话

在 SWE-bench Lite 上，技能把较弱模型的解决率从 30.6% 提到 88.9%，主要因为它指出了要改的文件；在 issue 已经写明受影响包的自建仓库上，技能没有可测效果。去掉技能里单独一段，通过率变化不超过 6.9 个百分点。

## 摘要里的设定与结果

技能是编程智能体开工前读取的短自然语言文档，公开分发很多，但写法多凭直觉。作者为每个任务写一份含四段的技能：步骤、示例、校验、恢复建议。再机械派生六种条件：完整技能、各去掉一段的四个变体、不加技能。

评测在 Claude Code 中进行，模型是 Claude Haiku 4.5 和 Claude Sonnet 5。任务是 SWE-bench Lite 的 12 个真实 GitHub issue，以及 12 个植入 QuixBugs 缺陷的自建仓库。每种配置六次试验，共 1,728 次完整记录的运行。

SWE-bench Lite：技能使解决率从 30.6% 到 88.9%（Haiku 4.5），从 80.6% 到 100%（Sonnet 5），主要因为把智能体指向需要修改的文件。较弱模型带技能，超过较强模型不带技能。自建仓库的 issue 已经点名受影响的包，技能对成功率没有可测影响。

去掉单独一段，通过率最多变 6.9 个百分点，12 个任务不足以分辨。轨迹指标能分开各段：去掉步骤，比去掉其他任何一段都更推迟第一次改到目标文件（p < 0.001），因为步骤把已定位的缺陷变成修复。作者把技能是否有效归结为三点：它提供了什么信息，有没有把信息变成行动的有序计划，以及规定的动作在该智能体环境里能否执行。

## 与昨日条目的关系

昨日简报的 [Do Agents Need Optimized Skills?](https://arxiv.org/abs/2612.08318) 比较的是技能优化方式：在 SkillsBench、GPT-5.5 上，不加技能时通过 97%，简单改写器通过 93% 和 83%，三种智能体式优化器各 53%。本篇问的是技能内部哪一段起作用，以及任务是否已经给出定位信息。两篇不互相否定。

## 限度

只读了摘要。12 个任务的规模限制了分段消融的分辨率，作者自己也写了这一点。

## 相关归档

- 当日简报：[2026-12-10-research.md](../../briefs/daily/2026-12-10-research.md)
- 昨日技能优化对照：见 [2026-12-09-research.md](../../briefs/daily/2026-12-09-research.md)
