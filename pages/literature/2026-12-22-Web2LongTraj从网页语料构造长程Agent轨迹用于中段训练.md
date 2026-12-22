# Web2LongTraj：从自然网页语料构造长程 Agent 轨迹，用于中段训练

- Source: arXiv [2612.29491](https://arxiv.org/abs/2612.29491)（Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training；Accepted to ICLR 2027）。列于 arXiv **Monday, 21 December 2026** 场。
- Captured: 2026-12-22 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

长程 Agent 轨迹通常在人工搭建的环境中合成；Web2LongTraj 从网页语料挖掘真实多步解题记录，编译成以来源为依据的 Agent 轨迹，并扩展为长程监督。

## 摘要中的要点（作者自报）

- 筛查 3.17 亿条网页记录，得到 115 万条经审计的轨迹。
- AnchorStretch：找出早期前提与依赖它的后续步骤，在其间插入主题相近的已审计片段，拉长任务内依赖距离。
- ArtifactStitch：沿共享产物和兼容工作上下文连接轨迹的图行走，组合多任务会话。
- 两个算子把 19 亿 token 的审计池扩展为 106 亿 token 的长程轨迹，超过五倍，且不需新建任务环境。
- 在 Olmo-3-7B 与 Olmo-3-32B 上中段训练后，工具调用、多步交互、长程记忆与编程基准上持续优于同等预算基线；Olmo-3-7B 八个基准平均提升 4.7 分（Instruct SFT）和 9.9 分（Think SFT），五项通用能力均值分别提升 0.4 和 3.3 分。

## 为何值得记

为长程 Agent 训练数据提供了「语料优先」的路线，与环境合成互补；HF Daily Papers 当日 35 票。
