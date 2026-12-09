# 实验室「记忆」两条路线：工程层持久化，与模型 / RL 原生记忆

- Source: 宝玉转发 Tao Wang（@Tao100086）整理帖 [Tao100086/2127671985564160370](https://x.com/Tao100086/status/2127671985564160370)（2026-12-01 15:51 北京时间），转发于 [dotey/2127869765486301210](https://x.com/dotey/status/2127869765486301210)。本批读的是该帖全文和其中列出的链接，没有逐篇打开论文或博客。
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批
- Confidence: 这是一份按公司归类的阅读地图，条目与链接来自原帖；文中对各篇「核心看点」是整理者的概括，本批未核对原文。个别 arXiv 编号与日期以原帖为准。

## 一句话

主流实验室在「记忆」上可以先分成两条线：一条是应用 / 工程层的上下文与持久化记忆（Anthropic、OpenAI、Google Cloud），另一条是模型底层或用强化学习把记忆读写变成模型本能（DeepMind、DeepSeek、Meta、字节、阿里）。

## 工程层（落地优先看这几家）

- Anthropic：把上下文当成稀缺的注意力预算，强调避免 Context Rot。代表材料包括 Effective Context Engineering for AI Agents、平台上的 Memory Tool 与 Context Editing、长周期 Harness（Initializer + Coding Agent，用任务清单、进度文件和 Git 历史交接）、以及 The Components of Agent Memory（含「睡眠 / 空闲阶段」整理长期记忆的思路）。
- OpenAI：工程侧主要在 Agents SDK Cookbook 里给结构化状态注入、会话压缩 / 会话记忆的参考实现；产品侧继续迭代 ChatGPT 的自动记忆。
- Google Cloud：Vertex AI Memory Bank 与 ADK 的状态 / 记忆指南，走托管分层（会话内状态 + 跨会话抽取检索）。

整理者建议：做业务落地，先看 Anthropic 的文件 / 进度条 / 上下文清理，加上 OpenAI Cookbook 的状态注入，再加上 Google Cloud 的托管分层。

## 模型层与 RL 原生记忆（看未来 1–2 年）

- Google DeepMind：Titans / MIRAS，推理期在线学习记忆（原帖列了相关博客与论文）。
- DeepSeek Engram（DeepSeek-AI & 北大，原帖链到 arXiv:2601.07372）：与 MoE 正交的「条件记忆」，用类哈希的 O(1) 神经记忆模块卸载静态事实，把算力留给推理。
- Meta Memory Layers at Scale（2024，arXiv:2412.09764）：用稀疏可训练 KV 记忆层替换部分 FFN，记忆参数扩到 128B 量级。
- 字节 MemAgent（Seed & 清华，arXiv:2507.02259）：不改 Transformer，把超长文本变成 Agent 工作流，用端到端 RL 训练动态覆写定长记忆块，声称在 8K/32K 上训练后可外推到约 3.5M token。
- 阿里 AgeMem（arXiv:2601.01885）：把长期记忆的增删改查和短期上下文管理统一成 Agent 工具动作，用多阶段 RL 让模型自己决定何时记、何时忘、何时检索。

## 为何值得记

这是一张按「现在能用」和「模型自己会不会记」分开的索引，避免把 Memory Tool、上下文压缩和参数级记忆层混成一件事。要核对具体数字或方法，需回原论文，本笔记只保存分类和链接出处。

## 关键词

agent memory, context engineering, Memory Bank, Engram, Titans, MemAgent, AgeMem, Context Rot
