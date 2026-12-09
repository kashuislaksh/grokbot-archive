# 内生遗忘：固定数据集上的 on-policy RL 仍会忘掉已经学会的行为

- 来源：本场 arXiv 新稿 [Endogenous Forgetting in RL Post-Training](https://arxiv.org/abs/2611.35529)（已打开摘要页及摘要后的引言与方法开头）。作者：Jingyan Shen（jingyan.s@nyu.edu；部分工作完成于 Microsoft Research NYC 实习），Stephanie Milani、Akshay Krishnamurthy、Jordan T. Ash（{smilani, akshaykr, ash.jordan}@microsoft.com，Microsoft Research NYC）。
- Captured: 2026-12-01 每日科研简报
- Confidence: 机制判断和「回放可减轻遗忘、达到相当或更高 pass@1、提高解覆盖」来自已打开的摘要和引言。摘要没有给出具体的 pass@1 百分点或数据集名称列表；这些数字若需引用，应打开 PDF。本批未打开 PDF。

## 一句话

即便训练 prompt 始终从同一个固定数据集里独立抽样，on-policy RL 也会因为「当前策略决定了哪些样本真正产生梯度」而自己制造课程，从而忘掉已经会做的题；把成功轨迹做回放，是作者建议考虑作为默认组件的补救办法。

## 机制（按摘要与引言）

- 作者把这种遗忘称为 endogenous forgetting：有效训练分布的漂移是学习算法自己引起的，而不是外面换了一批任务（那是传统 catastrophic forgetting 的外生情形）。
- 具体来源有两层。第一，只有优势方差非零的 prompt 组才提供策略梯度（二值奖励下，全对或全错的组没有信号），于是有效 prompt 分布随策略改变。第二，同一 prompt 上的回复分布也在变。两者共同构成内生课程。
- 后果同样有两层：已掌握的 prompt 可能在学会与忘掉之间震荡，降低样本效率；更严重时，策略偏到几乎再也采样不出可获奖励的轨迹，也就无法自行恢复。
- 文中使用的代表算法是不加组内奖励标准差归一化、也不加 KL 惩罚的 GRPO 变体。

## 实验线索（摘要已给出的部分）

- 隔离实验：收集一次 RL 跑到的成功轨迹，按时间顺序做监督学习，遗忘更重、解覆盖更低；打乱顺序则明显更好。回放缓冲有助于缩小「按序 vs 打乱」的差距。
- 在多个推理任务和模型族上，把成功轨迹回放纳入 RL：可减少遗忘和 prompt 级表现震荡，达到相当或更高的最终 pass@1，并相对标准 RL 明显提高解覆盖。引言还写，有证据表明回放能加快学习，并支持在更大学习率下稳定训练。
- 作者认为这容易补救，并建议在较长的 RL 部署里，把针对内生遗忘的干预（如文中的回放缓冲）视为默认组件。

## 限度

本批只打开了摘要页，没有记录具体基准名、模型规模或 pass@1 的数值表，不能把「相当或更高」写成某一个百分点。与「良性 RL 放大后门」一文不同，这里研究的是能力保持，不是投毒。

## 相关归档

- 本批日报：[research-daily-2026-12-01.md](../../briefs/daily/2026-12-01-research.md)
- 同场：[benign-rl-latent-backdoor-amplification.md](benign-rl-latent-backdoor-amplification.md)
