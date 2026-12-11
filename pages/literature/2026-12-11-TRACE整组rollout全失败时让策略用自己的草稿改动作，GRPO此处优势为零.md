# TRACE：整组 rollout 全失败时，让策略用自己的草稿改动作；GRPO 在这里优势为零

- Source: [One More Step Makes a Difference: Trajectory Shaping via In-Context Self-Guidance for LLM Reinforcement Learning](https://arxiv.org/abs/2612.14890)（arXiv 周四场；已打开摘要页与提交历史，v1 为 Wed, 9 Dec 2026 12:29:23 UTC）。作者：Dongmin Li、Hao Ma 等 9 位。标注 Accepted at AAAI-27，14 页，摘要注明有代码。
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

一个提示的所有 rollout 都失败、奖励相同，GRPO 给每条轨迹的相对优势就是零。TRACE 在选定的训练轨迹上让策略用自己的草稿改进动作，不需要教师或参考解；评测时智能体仍单次直接行动。

## 摘要里的结果

- 一次 FrozenLake 运行中，第 150 步附近只产生失败轨迹的提示，TRACE 约 25%，GRPO 约 40%。
- 计入起草耗时后，训练一小时，TRACE 在 FrozenLake 验证集上比 GRPO 高 9.2 个百分点（五个种子平均）。
- 最终成功率相对 GRPO：FrozenLake 高 12.8 个百分点；BFCL v4 四个划分高 7.5–12.5 个百分点；τ²-Bench 三个领域高 12.5–15.0 个百分点。

## 限度

只读了摘要。没有核对基座模型、训练预算和各基准的绝对值。

## 相关归档

- 昨日的 [单轮 RLVR 修不好小工具智能体](2026-12-10-单轮RLVR修不好小工具智能体：把工具循环放进rollout后2B从4.3%到58.7%.md) 也讨论组内奖励方差塌缩，但修法是把工具循环放进 rollout，与本篇的自我起草不同。
- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
