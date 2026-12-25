# βBPO：通过信息投影在 RLVR 后训练中保持解多样性

- Source: arXiv [2612.38168](https://arxiv.org/abs/2612.38168)（Diversity-Preserving RLVR via Information Projection；Yunlong Hou, Xintian Pan, Fengzhuo Zhang, Jiachun Pan, Zhichao Hou, Dirk Bergemann, Zhuoran Yang；提交于 2026-12-23，列于 arXiv **Thursday, 24 December 2026** 场，cs.LG / cs.AI）
- Captured: 2026-12-25 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

针对 GRPO 等 RLVR 方法易过度锐化输出分布、压制多样正确解法的问题，论文提出基于 $\beta$-Bregman 散度信息投影的策略更新方法 **$\beta$BPO**，在数学推理上兼顾 Pass@1 并显著提升大预算 Pass@$k$。

## 摘要中的要点（作者自报）

- **问题定义**：以 GRPO 为代表的 RLVR 在提升推理准确率的同时往往造成分布过度锐化（over-sharpening），抑制备选正确解并削弱生成多样性。
- **方法核心**：将多样性损失代理为相对基模型的散度，把策略优化建模为「在目标期望奖励约束下、距基模型散度最小的信息投影问题」，由此导出基于 $\beta$-Bregman 散度信息投影动力学的表示级策略更新家族 **$\beta$-Bregman Policy Optimization（$\beta$BPO）**。
- **理论与实验**：
  - 在表格模型（tabular model）中刻画了投影流，并证明其在任意达到的奖励水平上最小化相对基模型的对应散度；
  - 在 Hyper-Grid 与 HypoSpace 基准上验证了高奖励动作间的多样性保持；
  - 在数学推理任务上保持有竞争力的 **Pass@1**，同时显著提升大采样预算下的 **Pass@$k$**，达到 **KL 散度-准确率 Pareto 前沿**。

## 为何值得记

为解决 RLVR 后训练「Pass@1 涨但 Pass@k 塌缩」提供了简洁的几何/信息投影理论框架，适合关注 GRPO 变体与 test-time scaling 协同的团队跟进。
