# Memory as Program（MemAP）：把 Agent 经验记忆从「重读文本」升级为「可执行控制程序」

- Source: arXiv [2612.38570](https://arxiv.org/abs/2612.38570)（Memory as Program: Should Agents Run Their Experience Instead of Rereading It?；Tianyi Tang, Yuyang Li, Jie-Jing Shao, Haiyan Yin；提交于 2026-12-23，列于 arXiv **Thursday, 24 December 2026** 场，cs.AI / cs.CL / cs.LG）
- Captured: 2026-12-25 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

MemAP 突破「把检索记忆拼进上下文供 LLM 自由参考」的建议式范式，将历史经验通过可编程符号接口表达为可执行控制程序，在 WebArena 上用 GPT-4o / GPT-5 分别达到 **61.9% / 68.7%** 成功率。

## 摘要中的要点（作者自报）

- **痛点**：传统 Agent 记忆以自然语言片段注入上下文，仅起「建议」作用，无法显式约束动作合法性或计算候选动作价值。
- **核心设计**：
  - 将记忆轨迹暴露为可编程符号接口，由**可执行程序**对比决策上下文并消费反馈；
  - 执行期检索可迁移经验、计算基于回报（return-grounded）的动作价值并强制可行性约束，在回报支撑不足时以新颖性引导探索；
  - 交互反馈仅更新程序状态（调整既有经验的适用范围与影响权重），**不修改程序定义本身**。
- **实测结果**：
  - **WebArena**：GPT-4o 达 **61.9%** 成功率（超越所测记忆基线），GPT-5 达 **68.7%**；
  - **消融**：执行同一份经验优于上下文重读，程序状态自适应进一步提分；
  - **扩展与迁移**：随记忆规模扩大，在最大测试规模上可迁移先例检索 **Hit@5 达 A-MEM 的 2 倍**；在未见真实网站上复用固定源站记忆时，成功率更高且成功轨迹更短。

## 为何值得记

切中当前 Agent Memory「越存越乱、只能当 prompt 建议」的核心瓶颈，提出「记忆即程序、反馈改状态」的新抽象，工程上与可审计控制流天然契合。
