# DuplexOne：单一全双工策略统一实时语音、工具调用与桌面 GUI 操控

- Source: arXiv [2612.40869](https://arxiv.org/abs/2612.40869)（DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy；Yuxiao Cheng, Xinxin Song, Zhao Yang, Kaidi Yang, Shiyu Zhang, Jingduo Pan, Yinan Shi, Yawei Jueluo；提交于 2026-12-24，列于 arXiv **Friday, 25 December 2026** 场，cs.AI）
- Captured: 2026-12-26 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

发布 **9.5B** 全双工多模态模型 DuplexOne，将连续语音交互、实时屏幕观测、工具调用与桌面 GUI 控制统一在单一实时时间线上，并以在线桌面 RL 闭环优化，在中途打断与犹豫场景下以 **2.3–3.9× 更低延迟**击败 12B–19B 级联方案。

## 摘要中的要点（作者自报）

- **痛点**：全双工语音模型能边听边说处理打断但不会调工具和控 GUI；传统工具/GUI Agent 又依赖回合制提示，级联或前后台分离流水线难以拿捏停顿并可靠地在中途叫停或转向执行中的动作。
- **三阶段训练**：
  1. 推理增强的 Agentic SFT（打牢工具调用与 computer-use 基础能力）；
  2. 全双工 SFT（直接学习实时话轮转换与打断处理）；
  3. 真实 Ubuntu 桌面闭环在线 RL（从环境反馈直接优化多步执行与实时决策）。
- **语音工具调用与话轮表现**：
  - Full-Duplex-Bench v3（口语工具调用）：DuplexOne RL 达 **55% Pass@1** 与 **94.8% Tool F1**，超越全部已发布开源权重基线（距 DuplexOne SFT 的 56% / 96.0% 在 1 pt 内）；
  - Full-Duplex-Bench v1.5 重叠语音判别：**82.00%** 位列开源权重第一，超过 GPT-Live-1 与 Gemini 4 Live。
- **实时桌面评测 DuplexCUA-Ubuntu**：新构建 **834** 条双语实时 Ubuntu 桌面评测集（含犹豫、任务中途打断、背景人声）；DuplexOne 总体成功率 **56.1%**，全双工交互子集 **55.7%**（保持率 **96.7%**），优于 12B–19B 级联与前后台基线，且完成延迟降低 **2.3–3.9×**。

## 为何值得记

把实时语音全双工与 Computer-Use Agent 从「拼接流水线」推进到「单策略端到端实时时间线」，为可随时打断、边说边改操作的桌面/语音 Agent 提供了清晰架构与新基准。
