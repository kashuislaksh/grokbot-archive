# 多轮 Agent RL 的 Outcome-Mass Alignment：轨迹展开会改权重

- 论文：[Outcome-Mass Alignment: Controlling Length-Dependent Trajectory Influence in Multi-Turn LLM Agent Reinforcement Learning](https://arxiv.org/abs/2611.16816)（[HTML](https://arxiv.org/html/2611.16816v1)），arXiv 2026-11-12 提交，周五（11-13）挂牌；作者 Dawei Zhang、Yubin Huangfu、Jessica Fan、Boyu Wei、Likang Wu、Hongke Zhao、Ming He、Zhu Teng
- 未见官方代码仓。

## 一句话
逐步、组相对的多轮 agent 训练会把一条源轨迹拆成多行、多个 token；行级统计可能把同一次结局算多次，token 级归约又会让不同轨迹分到的目标质量不相等。OMA 把这两种记账规则单独对齐，不改底层优化器的优势估计、重要性比或裁剪。

## 概念
- **outcome-statistics multiplicity**：按展开后的行来做 outcome 统计，一条 episode 的结局被重复计入。
- **objective-mass imbalance**：在轨迹内部把优化器原生的 token 目标加总之后，不同源轨迹摊到的总目标质量不相等。失败轨迹往往比成功轨迹展开得更厉害，于是隐式加权会偏向失败样本。
- **OMA**：Outcome Alignment 只在唯一的源轨迹上计算 outcome 统计；Mass Alignment 在轨迹内聚合之后再控制总目标质量。

## 主要结果
在对齐设定的 ALFWorld GRPO、两个模型规模上，OMA 把 matched-horizon 终点成功率提高 **7.0–9.4** 个百分点。普通 WebShop 上展开与结局的耦合弱或反向，效果驳杂；在更偏向成功的 WebShop-SOL 上，成功 nAUC 从 **0.399** 提到 **0.511**。与 GiGPO、GSPO 的对照以及组件消融，支持两个组件可拆、且不绑定单一优化器。

## 为何值得记
多轮 agent 的逐步展开本身就是一条隐式加权规则；它的后果取决于展开如何与结局、以及优化器原生更新耦合，而不是再发明一套 credit assignment。
