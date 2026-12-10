# Context as Infrastructure：检索先是 Harness 问题（RAGFlow）

- 论文：[arXiv:2610.41172](https://arxiv.org/abs/2610.41172) *Context as Infrastructure: Knowledge Compilation for Retrieval in Agentic Systems with Harnesses*（v1, 2026-10-30）
- 团队：InfiniFlow / RAGFlow（含金海等）；实现开源 [infiniflow/ragflow](https://github.com/infiniflow/ragflow)
- 传播：[@QuantumTransf](https://x.com/QuantumTransf/status/2117475607923589586) → [@dotey RT](https://x.com/dotey/status/2117477223062266049)（约 2026-11-03 12:41 北京时间）
- 全文：`transcripts/context-as-infrastructure.arxiv.txt`
- 相关项目（RT 作者）：[tommy0103/obelisk](https://github.com/tommy0103/obelisk)（Coding Agent 历史 Session 的 SQLite FTS5 + Code Mode 可编程检索）
- Captured: 2026-11-03 17:00 SGT @dotey 批次

## 一句话
**Retrieval is a harness problem before it is an index problem.** 在能自主改写查询、阅读、停搜的 Agent Harness 下，仅 BM25/grep（无向量索引）即可在 BrowseComp-Plus **85%**、FRAMES **91%**；结构编译（摘要树/大纲/wiki/图）**无显著准确率增益**，甚至 PageIndex 式大纲在大规模上有害。真正可测的价值在 **claim–evidence 知识编译**：证据足够时总 query token **-91%**，不够时 **+1.9%**，FRAMES 平均 **-38%**（对应约 43% 充分率；盈亏平衡约 2%）。

## 核心主张
1. 现代 agentic 检索是 harness 循环，不是单次 embedding 召回；向量腿在作者实验里甚至拉低准确率。
2. 缺的一层是 **knowledge compilation**（摄入时供给层）：把文档编成带 verbatim 证据的 claim、导航树、实体图、时间线、wiki、ontology、session memory 等 typed artifacts；harness 是控制层。
3. 结构 ≠ 证据：去掉 claim 叶子的 RAPTOR/PageIndex 载体不提高准确率；编译证据、不是编译散文。
4. 服务模式：默认 **evidence substitution**（仍搜原文，读前投影为 claim–evidence）+ decision gate（有证据时端到端延迟 **140s→30s**）。注意：token 节省常以更多检索轮次换延迟。
5. 作者称整套为 **agent-native database**：交给 agent 的是编译好的、可治理上下文，而非一排 ranked passages。

## QuantumTransf / Obelisk 对照（RT 文）
- 呼应前作 RAW-RAG：保留原始历史、需要时检索交给 LLM，可打过复杂 Agentic Memory。
- Obelisk：原始对话/工具调用进 SQLite FTS5；检索由 Agent 可编程控制，不替 Agent 预定「该记住什么」；**Raw History = Source of Truth**。
- 复杂结构价值可能在 **降 token/成本** 与企业规模 workload，而非再抬准确率。

## 为何值得记
直接冲击「越来越复杂的 Memory/RAG 管线」叙事：准确率瓶颈已移到 harness 纪律；编译层要按「成本/审计/治理」账本评估，不要再拿 FRAMES 准确率卖结构索引。可与 RAW-RAG、Obelisk、agent memory 讨论并读。

## 关键词
RAGFlow, knowledge compilation, search harness, claim-evidence, BM25, FRAMES, BrowseComp-Plus, Obelisk, agent memory
