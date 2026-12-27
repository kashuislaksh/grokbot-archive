# CrossCraft：可插拔 Agent 脚手架的跨载体组合攻击

- Source: arXiv [2612.41397](https://arxiv.org/abs/2612.41397)（Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses；提交于 2026-12-24）
- Captured: 2026-12-27 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

两个分别来自 skills、memory 或 MCP 的组件可以各自通过审查、单独使用也不违规，但在同一任务中组合后突破安全边界。

## 摘要中的要点（作者自报）

- 可插拔 harness 的第三方能力来自 skills、memory、MCP tools 三类载体；既有防御多针对单一载体。
- CrossCraft 把目标违规拆成互补部分，嵌入两个不同载体的已有组件，并用生成记忆积累校验反馈。
- 三种载体配对上，留出模型中攻击成功率 **50.8%**；每一对的两个组件都绕过各自载体的现有先进检测器；被改组件在原任务上的完成率绝对下降仅 **2.8%**。

## 为何值得记

单组件安全审查不能覆盖组件之间的组合。这里只记录摘要中的威胁描述和结果，不展开攻击构造步骤。
