# MAG：用单模型按层深共享参数统一 Agentic RAG 的检索、重排与搜索规划

- Source: arXiv [2612.37124](https://arxiv.org/abs/2612.37124)（MAG: Unifying Retrieval, Reranking, and Search Planning through Shared Parameters；Dongxu Yang, Yuyu Luo, Youmin Chen, Ying Zhao, Xiaojian Liao；列于 arXiv **Wednesday, 23 December 2026** 场，cs.CL / cs.AI / cs.IR，同步入选 HF Daily Papers）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

MAG 用同一个 4B 模型共享一套权重，通过不同输入格式与层深截断（4 层检索、12 层粗筛、32 层精排与规划）统一 Agentic RAG 的三阶段流水线，兼顾高召回与显存/时延效率。

## 摘要中的要点（作者自报）

- **核心洞察**：在多跳搜索后期，Agent 当前子查询往往直接点出衔接原问题与候选段落的关键实体。在 MuSiQue 后期跳的相同候选集上，同时看原问题与当前查询的 **12 层**重排器优于只看原问题的 **32 层**重排器（未引证据 recall@10：**54.0%** vs 50.0%）；遮蔽该实体后 12 层得分骤降至 43.5%。
- **层深分工架构（MAG）**：单一 4B 模型共享全部权重——前 **4 层**做检索，前 **12 层**做浅层过滤（从 100 篇中筛出 20 篇送入全深度重打分，重排耗时降低 **26%** 而最终召回相近），全部 **32 层**做精排与搜索规划。
- **性能与显存权衡**：在 MuSiQue 上达到 **94.85%** 最终 recall@10；若为各任务训练独立适配器，测试召回仅多涨 0.7 个百分点，但推理合并后峰值 GPU 显存从 **13.7 GB** 飙升至 **20.9 GB**。

## 为何值得记

为本地或低显存部署的 Agentic RAG 提供了一条干净的架构压缩思路——不必维护检索器 + 重排器 + 规划器三套独立模型，直接用单基座按层深早退分工。
