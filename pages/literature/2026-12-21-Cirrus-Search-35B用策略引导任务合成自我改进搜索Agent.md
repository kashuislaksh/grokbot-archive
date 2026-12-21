# Cirrus-Search-35B：用当前策略引导任务合成，训练自我改进的搜索 Agent

- Source: arXiv [2612.28290](https://arxiv.org/abs/2612.28290)（Training at the Capability Frontier: Self-Improving Search Agents via Policy-Guided Task Synthesis；Miao, Siqi; Xiong, Xuehan; Tang, Youbao 等）。列于 arXiv **Friday, 18 December 2026** 场 cs.AI。
- Captured: 2026-12-21 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

从 Qwen3.5-35B-A3B 出发训练搜索 Agent Cirrus-Search-35B，用模型自己的搜索结果调整下一轮训练问题的难度，让训练问题始终落在能力前沿附近。

## 摘要中的要点（作者自报）

- 环境：构建近似实时网页搜索的本地环境，覆盖 6.45 亿篇文档，使 Agent 能泛化到实时搜索。
- 问题合成：用 Wikipedia 超链接文章的证据图提供线索，用本地搜索衡量问题难度。高吞吐循环批量筛选草稿，验证引导循环逐条对照来源核查线索。
- 训练流程：先用第一个循环生成的较易问题做 SFT 冷启动，再用较难问题做异步 RL；RL 期间结果门控奖励只奖励答对的轨迹，按最终报告覆盖证据图结论的完整度、以及上下文压缩保留已收集证据的程度给分。
- 内部评测：SFT 后准确率 46.8%，第一轮 RL 后 69.6%，更新后的策略引导再次合成、第二轮 RL 后 73.1%。
- 基准：固定语料 BrowseComp-Plus 95.5%；实时搜索下 BrowseComp 85.6%、带工具的纯文本 HLE 55.4%、DeepSearchQA 88.0%；多 Agent 配置 Cirrus-Search-35B-M 分别为 89.1%、59.4%、90.9%。
