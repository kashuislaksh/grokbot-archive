# RESCUE：智能体 RL 中整组 rollout 都失败时梯度为零，把失败轨迹经执行认证后改写成合成任务再利用

- Source: arXiv [2612.22000](https://arxiv.org/abs/2612.22000)（Rescuing Zero-Gradient Groups in Agent Reinforcement Learning through Execution-Certified Hindsight Relabeling；作者 Shang, Xiaotang 等）。列于 arXiv **Tuesday, 15 December 2026** 场的 cs.LG 新稿与 cs.AI 交叉；摘要页提交历史 v1 为 Mon, 14 Dec 2026 11:14 UTC（北京时间 12-14 19:14）。摘要页注明 Accepted at AAAI 2027。
- Captured: 2026-12-16 每日科研简报
- Evidence: abstract-only（只读了摘要页与提交历史，未通读全文）

## 一句话

软件工程智能体的 RL 中，每次仓库级 rollout 要跑几分钟沙箱执行，60% 到 80% 在二元奖励下失败；在组相对策略优化下，一个任务的 rollout 全部失败就没有梯度，这些成本没有产生学习信号。RESCUE 只在执行结果表明失败 rollout 的补丁达成了可迁移到其他实现的行为时，才把它回收成正向训练数据。

## 摘要中的要点

- 认证：复用为计算奖励已经得到的逐测试结果；要求另一份独立实现能复现这一行为变化；剔除只是复述原始 diff 的测试；把认证后的行为回译成一个带 fail-to-pass 测试的合成 issue。
- 训练：合成 issue 与对应轨迹训练一个单独的「事后」通道，筛掉不匹配的配对并衰减过时的配对；在策略 GRPO 本身不变。
- 实验：在 SWE-Gym 与 R2E-Gym 上训练 Qwen2.5-Coder-7B 和 14B，在与训练仓库不相交的 SWE-bench Verified 子集上评测。
- 作者自报：rollout 预算相同时，7B 解决率从 14.1% 到 18.2%，高于奖励塑形、回放、任务生成和事后 SFT 等基线（最强为 16.9%）；达到「丢弃失败组」基线的最终表现只需 0.61 倍 rollout，把认证执行的开销按比例计入后为 0.70 倍。去掉认证会让补丁变大，并使回归翻倍。

以上均为作者自报。

## 为何值得记

针对编程智能体 RL 中「全失败组无信号」的浪费提出带执行认证的回收办法，并给出开销计入后的成本对比；与 12-11 入库的 [TRACE](2026-12-11-TRACE整组rollout全失败时让策略用自己的草稿改动作，GRPO此处优势为零.md) 处理的是同一类问题，可对照阅读。
