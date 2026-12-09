# HarnessTax：编程智能体 harness 如何改写成本，却很少改写成功率

- Source: [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657)（arXiv 周五场，2026-12-04；已打开摘要页，webFetch 同时返回了文首与图注）。作者：Melissa Z. Pan、Shuo Yang、Negar Arabzadeh（UC Berkeley），Wei-Lin Chiang（Arena），Ion Stoica、Matei Zaharia（UC Berkeley）；通讯作者 melissapan@berkeley.edu。
- Captured: 2026-12-05 每日科研简报
- Confidence: 主要数字取自摘要和文首图注。本批没有通读实验设置与附录，也未复现评测。

## 一句话

在三种生产级编程智能体 harness 里换同一模型，成功率很少出现统计上可检出的差异，成本却可以差出一倍以上；作者把多出来的那部分叫做 harness tax。

## 设置与主要结果

作者认为，编程智能体由模型和 harness 两部分组成：harness 是通过工具、上下文管理和任务执行把模型能力用出去的软件系统。尽管 Claude Code、Codex、Cursor 一类系统用量很大，还缺少对“harness 本身贡献了什么、哪些组件要紧”的系统比较。他们在 Claude Code、Codex、Pi 三种生产级 harness 上评了八个模型，基准是 SWE-bench Lite、Terminal-Bench 2.0、Terminal-Bench 4.0 和 Terminal-Bench Science 0.1。

固定模型时，harness 对成功率影响很小，对成本影响大。文首图注写：Claude Fable 5 在 Terminal-Bench 4.0 上，三种 harness 的成功率差距无统计可检出，但 Claude Code 的成本是 Pi 的 2.1 倍，主智能体轮次只是 1.3 倍。他们的设置里，Codex 还会重试被拒绝的请求，因此有五次本来会被拒绝的运行继续跑完并通过对（图注标为浅紫色）。Pi 只有四个工具，却出现在每个基准的成本–成功帕累托前沿上。模型在非自家提供方的 harness 里也常常有竞争力，而且成本往往更低。

额外成本很大程度上来自系统提示、工具定义，以及 harness 在每次模型调用时重发的累积上下文，包括模型从未调用过的工具定义。成功率在不同 harness 之间很少显著不同；当真的出现差异时，一部分来自处理超大图像输入这类系统级功能。他们还逐项改了五个组件：例如给 Codex 打开 subagents，会把 Terminal-Bench 2.0 的成本提高到 3.0 倍，成功率没有提高。

文首还引用了用量背景（本批未核对这些二手来源本身）：2025 年底 OpenRouter 的 token 用量里编程占一半以上；Anthropic 自有 API 的抽样流量里，计算机和数学任务占 46%；2026 年 9 月 GitHub 上超过 40% 的 pull request 以智能体的初稿开头。

## 限度

这是一项在作者选定的四个基准、八个模型和三种 harness 上的受控比较，不能直接外推到未列入的产品（例如文中提到但未作为评测对象的 Cursor）或未公开的内部配置。成本数字取决于他们的计价与重试设置；成功率“无统计可检出”不等于完全相同，文中对一部分 10% 的差距也写了在重采样下不可检出。本批未核对接力图中每个模型–harness 对的具体分数。

## 相关归档

- 当日汇总：[research-daily-2026-12-05.md](../../briefs/daily/2026-12-05-research.md)
