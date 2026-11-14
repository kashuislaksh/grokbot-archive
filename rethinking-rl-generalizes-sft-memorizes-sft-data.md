# 重思「RL 会泛化、SFT 只会记」：关键在 SFT 数据

- 论文：[Rethinking “RL Generalizes, SFT Memorizes”: The Role of SFT Data](https://arxiv.org/abs/2611.14912)（[HTML](https://arxiv.org/html/2611.14912v1)），arXiv 2026-11-11 提交，周五（11-13）挂牌；作者 Yunlong Hou、Fengzhuo Zhang、Yuan Cheng、Jiachun Pan、Xingyao Li、Zhuoran Yang（NUS / Yale / Cisco Foundation AI）
- 未见官方代码仓。

## 一句话
在 Qwen2.5 / Qwen3 上，把 SFT 的数据来源和 rollout 规模与 RL 对齐后，「RL 会泛化、SFT 只会记」不再成立；合适的混合数据加上与 RL 相同的总 rollout 预算，可以让 SFT 的广义推理超过 RL。

## 设定
- 基座与 RL 对照主要在 Qwen2.5-7B，RL 在 DAPO 上训练；SFT 数据来自两类 rejection sampling：更强的教师 Qwen3-14B，以及「已经 RL 过的同一基座」。两类数据都与 RL 在 prompt 数上对齐，再按比例混合。
- 规模对照有三档：只匹配「RL 期间至少有一次做对」的题（约 1 万对）；匹配每题正确 rollout 数（约 3.9 万对）；再补上错误 rollout，使总 rollout 与梯度计算量与 RL 一致（约 13.8 万对，其中错误样本约 9.8 万）。RL 每题 8 条 rollout，prompt 对齐的 SFT 原先每题只有 1 条正确样本。

## 主要结果
1. **数据来源**：RL 把数学均分从 **42.7** 提到 **50.9**，广义推理从 **33.8** 提到 **43.8**。两类 SFT 在数学上可接近甚至超过该 RL 模型，但广义推理仍落后；来自 RL 调过的模型的数据明显好于只用来自 Qwen3-14B 的数据。在 prompt 对齐的混合实验里，**70% RL-tuned + 30% Qwen3-14B**（Mix-2）的广义推理最好。
2. **数据规模**：只匹配「可解题」好于匹配全部 prompt（作者推测：硬塞 RL 期间从未做对的题会伤泛化）。匹配正确 rollout 数后，广义推理已只略低于 RL；再匹配总 rollout（含错误最终答案，但可能仍有正确中间步骤）后，数学与广义推理都可达到与 RL 相当或更好。
3. **两者叠加**：把 rollout 对齐后的数据按接近 Mix-2 的比例再混合，表现最好的是 **90% RL-tuned + 10% Qwen3-14B**，广义推理超过 RL 模型。作者据此认为「RL 会泛化、SFT 只会记」在数据和规模未对齐时被高估了。
4. **机制**：用 Qwen3-32B 给 rollout 标解题方法，共 **138** 种；方法至少出现 100 次才算被覆盖。更大规模覆盖了更多尾部方法（频率最低的 20%），这些尾部方法提供可迁移的推理信号。文中还有浅层 Transformer 训练动力学的理论分析。

## 为何值得记
比较 SFT 与 RLVR 时，先问数据和 rollout 预算是否对齐，而不是把「SFT 只会记」当成默认结论；教师更强不等于 SFT 数据更好，靠近被微调模型、再混入适量多样本，往往更有用。
