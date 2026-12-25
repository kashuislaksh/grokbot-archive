# In-gram：用上下文 N-gram 内存减少混合语言模型的 Softmax 注意力层

- Source: arXiv [2612.39155](https://arxiv.org/abs/2612.39155)（In-gram: In-Context N-gram Memory for Hybrid Language Models with Fewer Attention Layers；Keston Aquino-Michaels；提交于 2026-11-11，列于 arXiv **Thursday, 24 December 2026** 场，cs.CL / cs.LG）
- Captured: 2026-12-25 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

针对软件 Agent 轨迹中「照抄最长历史匹配后续 token 即可预测 **78.8%** 下一 token」的现象，提出按 N-gram 哈希常量代价读写的 **In-gram** 内存，使更少 softmax 注意力层的混合模型在 16k Agentic 上下文上实现更低 loss 与更小状态体量。

## 摘要中的要点（作者自报）

- **动机**：开源混合架构（线性注意力 + softmax 注意力，比例高达 7:1）中，softmax 注意力的 KV cache 仍随上下文线性膨胀，而其核心职责之一是逐字召回前文（verbatim recall）；在软件 Agent 轨迹里，直接复制最长历史匹配之后的 token 就能预测 **78.8%** 的下一 token。
- **机制**：引入 **In-Context N-gram Memory（In-gram）**——每次出现一个 N-gram 时往其哈希地址槽写入一条 note，后续再次遇到同一 N-gram 时以每 token 常量代价读取该槽。
- **实验结果（16k-token Agentic 上下文，等训练步数）**：
  - 训练 **164M** token 后，**无任何 softmax 注意力层 + In-gram** 的模型比参数量匹配的 3:1 混合基线 loss 低 **0.102 nats/token**；
  - 训练量扩大 8 倍至 **1.31B** token 后，**7:1 混合 + In-gram** 比无 In-gram 的 3:1 和 7:1 混合模型均低 **0.06 nats**；
  - **显存优势**：In-gram 状态体量在 16k 会话时比单层 softmax 注意力 KV cache 小 **2.8×**，在 131k 时小 **6.0×**。

## 为何值得记

非常精准地抓住了 Coding / Agent 长轨迹高重复召回的结构特性，用极简哈希 N-gram 记忆卸载 softmax 注意力的逐字复制负担，对下一代超长上下文混合架构（Linear Attention + Memory）极具启发。
