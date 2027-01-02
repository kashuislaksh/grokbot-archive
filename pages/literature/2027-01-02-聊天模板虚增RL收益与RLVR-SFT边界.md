# Derail, Then Repair 与 When RLVR Sharpens and SFT Expands：聊天模板虚增 RL 收益及 RLVR/SFT 边界

- Source:
  - arXiv [2612.49352](https://arxiv.org/abs/2612.49352) *Derail, Then Repair: How a Chat Template Inflates Reported RL Gains in Math Language Models*（cs.CL / cs.LG，2026-12-30 提交，2027-01-01 挂牌）
  - arXiv [2612.49359](https://arxiv.org/abs/2612.49359) *When RLVR Sharpens and SFT Expands: Reliability, Coverage, and Boundaries in Small Math Models*（cs.LG / cs.CL，2026-12-30 提交，2027-01-01 挂牌）
- Captured: 2027-01-02 08:50（北京时间）
- Evidence: abstract-only
- Authors: Tusher Bhomik, Soumik Bhattacharjee

## 一句话结论

同一团队的两篇配套论文揭示了当前数学 RLVR 论文中普遍存在的评测失真：**把从未练过对话的 Base 模型塞进 chat template 会先将其打崩 11–26 个百分点，RL 训练迅速「修好模板失真」却被算作 RL 收益**（在 Oat-Zero-1.5B 上该虚增项占 38.8 分总涨幅的 **69%**，公平净增益仅 **12.0 分**）；剥离模板效应、改用统一中性 prompt 并拆分单次准确率（reliability）与 64 次采样覆盖率（coverage）后，RLVR 在小模型上主要做「锐化」而非扩展解题边界，长推理 SFT 才显著扩覆盖，且种子/GPU 差异（1–2 分）已接近 RL 算法间差异。

## 核心发现（据两篇摘要）

1. **模板「先破坏再修复」虚增（2612.49352）**：
   - 在 MATH-500 上，仅套用 chat template 就令 **Qwen2.5-Math-1.5B** Base 准确率从 **61.5% 跌至 34.8%**（大量输出偏题，作者称为 *derailing*）；跨 6 个 Qwen Base 模型（1.5B–8B）降幅达 **11–26 分**。
   - 作者将汇报增益拆解为三项：**Base 模型的 prompt 惩罚** + **同一中性 prompt 下的公平增益** + **训练后模型的残余 prompt 效应**。
   - 对公开 RL checkpoint 审计显示：4 个预注册规则覆盖的 checkpoint 中有 2 个（均属 Oat-Zero 系列）的模板惩罚至少占训练模板下总涨幅的一半；其中 **Oat-Zero-1.5B** 的模板惩罚占 38.8 分涨幅的 **69%**，公平增益实为 **12.0 分**。
   - 匹配对比（Qwen3-1.7B-Base）表明，使用 chat template 时训练早期熵下降幅度约为中性 prompt 的 **4 倍**，主要发生在消除 derailing 阶段。
2. **RLVR 锐化 vs. SFT 扩展边界（2612.49359）**：
   - 每题采样最多 **64 次**，区分 **reliability**（单次准确率）与 **coverage**（至少答对一次的概率）。
   - 在统一 plain prompt 下，Qwen2.5-Math-1.5B 上三种 RL 算法仅将 reliability 提高 **0.7–3.1 分**，coverage 始终停留在 Base（93.2%）的 **±0.6 分**内，增益集中于 Base 原本就会做一部分的题目。
   - SFT 效果强依赖解题轨迹质量：NuminaMath 长推理解答将 coverage 推高 **+2.4 分（MATH-500）**与 **+4.8 分（OlympiadBench）**；MATH 短解答反而令 reliability 跌 **14.9 分**且无覆盖增益。
   - 该规律并非绝对：在 **Qwen3-1.7B-Base** 上，GRPO 在两次独立运行中均令 coverage 提升 **+2.2 分**；同时，仅更换随机种子或 GPU 型号就会带来 **1–2 分**波动（与换 RL 算法相当）。

## 与本仓既有卡片的关联

- 直接呼应昨日归档的 RL 种子噪声审计：[RL后训练汇报增益是否超过随机种子噪声](./2027-01-01-RL后训练汇报增益是否超过随机种子噪声.md)。两篇共同指出：阅读 RLVR 论文必须核查「中性 prompt 公平基线 + coverage + 多种子复现」。
