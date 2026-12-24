# MiniSkydive：免训练的开源全双工实时桌面操作 Agent

- Source: arXiv [2612.35593](https://arxiv.org/abs/2612.35593)（MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction；Chang Nie, Xiaoyu Liu, Yuhao Ji, Shaoqi Dong, Yuxuan Du, Chaoyou Fu；列于 arXiv **Wednesday, 23 December 2026** 场，cs.CL）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

MiniSkydive 提出免训练的全双工实时 Computer-Use Agent 架构，将持续音视频感知与动作执行解耦，并在共享上下文上融合快执行（System 1）与慢规划（System 2），实现边听边动、即时打断的实时桌面协作。

## 摘要中的要点（作者自报）

- **痛点**：现有开源 CUA 多为回合制且依赖重型推理，无法满足实时桌面人机协作；而新兴全双工多模态模型（如 MiniCPM-o 4.5）主要面向口语对话，桌面操作能力不足。
- **三项核心设计（免训练）**：
  1. **感知-执行解耦**：持续音视频感知与 GUI 动作执行分离，允许 Agent 在用户说话的同时主动操作，并对中途打断即时响应。
  2. **共享上下文上的快慢双系统**：将低延迟 GUI 控制（System 1）与按需深度规划（System 2）统一在共享上下文上。
  3. **紧凑滚动上下文 + 按需原始历史召回**：限制上下文长度的同时保留长程操作细节。
- **实验结果**：
  - **OSWorld-Verified**：以减少 **18.4%** 步数追平深思熟虑型 CUA，领先实时 CUA Freefall **28.1%**。
  - **Skydive-Arena**（受控实时基准）：虽与闭源 Skydive 仍有差距，但归一化得分超 Open-Skydive **22.6%**。
  - **OmniInteract**（流式交互）：Global IA-QTF1 指标领先包括 Gemini 2.5 Flash Live 与 MiniCPM-o 4.5 在内的所有全双工/全模态基线至少 **12.9%**。

## 为何值得记

把「全双工流式交互」与「桌面 GUI 操作」用免训练快慢双系统串起来，是开源 Computer-Use Agent 从回合制批处理走向实时人机协作的重要工程样板。
