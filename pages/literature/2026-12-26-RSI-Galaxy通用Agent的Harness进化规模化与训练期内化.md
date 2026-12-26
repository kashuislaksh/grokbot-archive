# RSI-Galaxy：通用 Agent 的 Harness 进化、规模化与训练期内化

- Source: arXiv [2612.41368](https://arxiv.org/abs/2612.41368)（RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents；Yingxin Li, Mingqiao Liu, Kaiyu Jiang, Yiyang Fan, Muxi Diao, Lele Yang, Chunyang Li, Xikai Liu, Xiaohui Chen, Bin Wen, Tingting Gao；提交于 2026-12-24，列于 arXiv **Friday, 25 December 2026** 场，cs.AI）
- Captured: 2026-12-26 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

提出将 **Agent Harness（脚手架）** 的任务级进化、万级 MCP 任务规模化，以及「训练期把进化出的高效轨迹内化回单一通用模型」串成闭环的递归自我改进框架 RSI-Galaxy，在 Qwen3.6-27B 原生脚手架下三项基准全面超越 Static Pass@4。

## 摘要中的要点（作者自报）

- **三阶段耦合架构**：
  1. **Evolve**：把不变机制固定为即插即用的 Fixed Main Loop，通过有界 `Generate → Analyze → Evolve` 循环按任务选择性优化五个模块（Prompt、Plan、Tool、Memory、Compact）。
  2. **Scale**：聚合 **1,000+** 开源 MCP 服务构建可验证的 **RSI-Task Galaxy（10,000+ 任务）**，并生长出组合多样的 **RSI-Harness Galaxy**。
  3. **Internalize**：执行训练期 harness 蒸馏，把多样且高效的通过轨迹（含静态重试无法解出的难题）经 SFT 内化为单一通用 Agent。
- **测试期增益**：在 DeepSeek-V4.1-Flash-1017 上叠加 ReAct 即插即用进化，提升 AutomationBench **+6.33 pp**、MCPMark Verified **+5.51 pp**、SkillsBench **+4.79 pp**；在 Codex 上复现平均 **+4.48 pp** 增益，且主要集中在非简单（non-Easy）任务。
- **数据采集规模效应**：有界进化把训练池覆盖率从 $h_0$ 的 **52.4%** 提至 $h_1$–$h_5$ 的 **79.5%**（**+27.1 pp**，高于静态 harness pass@4 的 **47.8%**；在 0/4 难题上达 **65.4%**），同时将中位轮次缩短 **1.67×**（40 → 24 轮）、SFT 轨迹长度从 **155.9k 降至 126.6k**。
- **内化后表现（Qwen3.6-27B 原生脚手架）**：全面超越 Static Pass@4——MCPMark **79.53**（vs 73.23）、AutomationBench **52.33**（vs 47.17）、SkillsBench **62.92**（vs 49.26），均值 **64.93 vs 56.55**。

## 为何值得记

正面回答了「外挂复杂 Harness 提分能否沉淀进模型权重」这一核心工程命题：通过千级 MCP 环境做 harness 搜索，再把高效轨迹 SFT 内化，既提升覆盖率又缩短推理轮次与上下文开销。
