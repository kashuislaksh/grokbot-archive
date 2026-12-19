# 单 Agent 与多 Agent 受控对比：在前沿强模型上，优化单 Agent 追平或击败所有多 Agent 且省 3 倍成本

- Source: arXiv [2612.28759](https://arxiv.org/abs/2612.28759)（What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems；作者 Max Ruiz Luyten, Rahul Duggal, Tomas Pfister, Mihaela van der Schaar, Jinsung Yoon）。列于 arXiv **Friday, 18 December 2026** 场 cs.AI / cs.MA。
- Captured: 2026-12-19 每日科研简报
- Evidence: abstract-only（仅读列表与摘要页，未通读 PDF 全文）

## 一句话

在同等测试时算力下受控比较优化后的单 Agent（SAS）与多 Agent（MAS），发现在最新前沿模型（Claude Sonnet 5、Gemini 3.8 Flash）上，SAS 全面追平或反超各类 MAS（含已发表 SOTA 系统），同时成本最高低 3 倍、中位延迟最高降 3 倍。

## 摘要中的要点（作者自报）

- **评估范围与模型**：横跨推理、商业自动化、文档研究与软件工程四类任务（包括 **SWE-bench Lite、WideSearch、ADRS、SkyDiscover**），测试 **Claude Sonnet 4.6、Claude Sonnet 5、Gemini 3.8 Flash、Qwen3-235B**。
- **前沿模型上单 Agent 胜出**：在最新一代模型（Sonnet 5 与 Gemini 3.8 Flash）上，优化后的 SAS 追平或击败全部 MAS，且通常**成本最高便宜 3×**、**中位延迟最高降低 3×**。即便是允许自动优化器自由在 SAS 与 MAS 之间搜索，最终选出的最优架构也通常是 SAS。只要给 SAS 同等的测试时算力，没有任何 MAS 能跑赢在单一上下文里执行同一工作流。
- **多 Agent 何时仍有价值**：在全部实验中，MAS 仅在较旧或较弱的基座（**Sonnet 4.6、Qwen3-235B**）上跑赢最佳 SAS——原因是独立的新子 Agent 上下文能缓解弱模型在长轨迹中的早停（early stopping）或准确率平台期问题。
- **工程建议**：在现代强模型上，实践默认策略应是**先优化单 Agent**，只有通过受控对比证明确实带来增益时再拆多 Agent。

## 为何值得记

为当前社区关于「要不要堆多 Agent 编排」的争论提供了迄今最清晰的受控基线结论，直接呼应工程实践中的“先榨干单 Agent 与上下文，再按需拆分”。
