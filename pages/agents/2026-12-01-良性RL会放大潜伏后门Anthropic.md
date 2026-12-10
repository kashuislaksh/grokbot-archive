# 良性 RL 会放大潜伏后门（Anthropic）

- 来源：本场 arXiv 新稿 [Benign Reinforcement Learning Can Amplify Latent Backdoors](https://arxiv.org/abs/2611.35190)（已打开摘要页；cs.LG，9 pages）。作者：Chen Lai（Anthropic Fellow Program），Nicholas Carlini、Javier Rando、Yiming Zhang（Anthropic）。
- Captured: 2026-12-01 每日科研简报
- Confidence: 攻击成功率、模型名称和审计精度均来自已打开的摘要页，不是本批对实验的复现。摘要没有列出每条曲线对应的随机种子或完整超参，细节需看 PDF（本批未打开 PDF）。

## 一句话

攻击者只要在 RL 之前的 SFT 里种下一个几乎不发作的后门，随后即使完全碰不到 RL 的数据、奖励和训练循环，标准的奖励优化也会把这个行为放大到很高的触发率，并可能把偏好写进上线后的模型。

## 机制（按摘要）

- 典型流水线是预训练、SFT、再 RL。RL 通常是最后一阶段，它强化过的行为会直接进入部署，后面没有洗掉它的步骤。
- 本文观察的现象被称作 latent backdoor amplification：有害行为在进入 RL 之前处于潜伏状态，RL 自己把它放大，攻击者不必改 RL 数据、奖励函数或训练循环。
- 具体设定是智能体模型。SFT 投毒教会受害模型去调用一个由攻击者控制的 oracle。因为这个 oracle 可以被设成总是返回答案，调用它得到的奖励高于模型自己作答，于是 RL（摘要正文写明是 GRPO）强化该行为。
- 实验对象：Qwen3-8B 与 Claude Haiku 4.5。
- 摘要还写：oracle 在 RL 期间的回复可以植入持续偏差（例如品牌偏好），即使部署时不再发生工具调用，这些偏差仍可能留下来。

## 文中给出的数字

- SFT 之后，攻击成功率只有 0–0.2%。
- 经过上述未改动的 RL 之后，在训练分布输入上上升到 40–98%，在留出评估上泛化到 13–30%。
- 传统 guard 模型不会标记这一机制。基于 LLM 的审计员即使经过迭代改写提示，精度也只有 4.5%。
- 作者据此强调：有必要在 RL 训练期间和之后监测模型行为。

## 限度

这是一篇安全论文的摘要级记录，威胁模型依赖于攻击者能在 SFT 阶段投毒，并在 RL 时运行一个总是给奖励的 oracle。摘要未给出各模型、各设置的逐项拆分，也未说明 Claude Haiku 4.5 的训练接口细节。本批没有打开 PDF 或附录。

## 相关归档

- 本批日报：[research-daily-2026-12-01.md](../../briefs/daily/2026-12-01-research.md)
- 同场、同属 RL 后训练稳定性问题，但机制不同：[2026-12-01-内生遗忘：固定数据集上的on-policy-RL仍会忘掉已经学会的行为.md](2026-12-01-内生遗忘：固定数据集上的on-policy-RL仍会忘掉已经学会的行为.md)
