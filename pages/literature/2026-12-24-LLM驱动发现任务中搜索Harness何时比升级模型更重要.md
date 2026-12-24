# LLM 驱动发现任务中：搜索 Harness 何时比升级模型更重要？

- Source: arXiv [2612.36303](https://arxiv.org/abs/2612.36303)（When Does the Harness Matter for LLM-Driven Discovery?；Furong Jia, Xinheng Ding, Chengrui Qu, Monica Agrawal, Akash Srivastava；列于 arXiv **Wednesday, 23 December 2026** 场，cs.AI）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

在统一评测器与双预算口径下系统对比 11 种搜索 Harness 与 5 项发现任务后，作者发现选对 Harness 常比升级基座模型更关键，但「谁是最佳 Harness」高度取决于预算计量单位与基座模型本身。

## 摘要中的要点（作者自报）

- **基准覆盖**：涵盖数学构造、GPU 内核优化、语言模型训练共 **5 项发现任务**，用双模型基座和统一评测器横向对比 **11 种搜索 Harness**（独立采样、贪心细化、树搜索、进化搜索、Agent 导向搜索等）。
- **核心发现**：
  1. 搜索 Harness 在多数设定下显著优于独立采样，且**挑选 Harness 往往比升级基座模型带来更大收益**。
  2. **预算口径剧烈影响排名**：按「API 成本」还是按「候选评估次数」计量会彻底改写结论——等 API 成本下，不同 Harness 提出的候选数可相差近 **20 倍**；切换预算单位会让 **50%** 的任务-模型组合榜首易主。
  3. **模型与 Harness 强交互**：切换基座模型会反转 **41%** 的 Harness 两两排序，甚至决定贪心细化是否受益于改由 Coding Agent 而非固定流水线驱动循环。
  4. 同分 Harness 往往找到截然不同的程序，同一 Harness 重复运行也会走出不同搜索路径。

## 为何值得记

给「Harness 工程 vs 换更强模型」这一高频争论提供了受控对照证据，并警示评测搜索/进化型 Agent 时必须同时报告 API 美元成本与评估次数两套预算维度。
