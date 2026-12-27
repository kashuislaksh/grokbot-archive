# RSIBench：检验 Agent 改进自身 Harness 能否泛化到留出任务

- Source: arXiv [2612.41450](https://arxiv.org/abs/2612.41450)（RSIBench: Can AI Agents Improve Their Own Harnesses?；提交于 2026-12-24，列于 Friday, 25 December 2026 场，cs.CL）
- Captured: 2026-12-27 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

RSIBench 在权重固定的前提下，让 Agent 反复修改开源 Pi harness，并用留出任务上的 RSI lift 判断这种自我修改是否泛化。

## 摘要中的要点（作者自报）

- 每轮根据任务轨迹修改 harness；只有训练任务表现变好才替换当前 harness，再用修订后的 harness 继续解题并提出下一轮修改。
- 与多数先前工作不同，最终 harness 在留出任务上评估。7 个模型，100 个任务，覆盖 Terminal、Environment Learning、Software Engineering、Science。
- RSI lift = 最终 harness 留出分数 − 初始 harness 留出分数。
- Claude Opus 5 在全部留出任务上 RSI lift 为 **+8.33** 个百分点。GPT-5.5 总体仅 **+0.55** 个百分点：Science 训练任务提升，留出任务下降 **8.33** 个百分点，跨域迁移因源域和目标域而异。
- 代码与数据：https://rsigym.org/

## 为何值得记

它把「Agent 能不能改进自己的脚手架」从训练分数改成留出集检验，并显示同一流程在不同模型上可以一个泛化、一个过拟合。与 [RSI-Galaxy](2026-12-26-RSI-Galaxy通用Agent的Harness进化规模化与训练期内化.md) 的训练期内化路线互补。
