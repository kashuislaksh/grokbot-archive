# DuetHarness：策略与 harness 交替协同优化

- Source: arXiv [2612.30014](https://arxiv.org/abs/2612.30014)（Bidirectional Policy-Harness Co-Optimization for LLM Agents；作者称代码已公开）。列于 arXiv **Monday, 21 December 2026** 场。
- Captured: 2026-12-22 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

LLM Agent 的能力同时取决于策略与 harness；DuetHarness 把两者的交互写成共同收益博弈，交替做类似近似最优响应的更新。

## 摘要中的要点（作者自报）

- 现有工作要么只优化一边，要么两边都更新，但学习仍基本是单边的；难点在于任一方更新都会改变另一方面对的问题。
- 这种耦合的理想不动点是相互最优响应，即该博弈的纳什均衡。
- 固定策略时，编辑器根据 rollout 反馈学习修改 harness；固定 harness 时，策略针对当前与历史 harness 训练以适应。
- 在三个 Agent 基准、Qwen3.5-9B 上持续优于普通 Agent 与强基线；消融显示增益来自交替协同优化，而不只是两边都优化。

## 为何值得记

与 InScribe 形成对照：DuetHarness 显式优化 harness，InScribe 则把 harness 收益内化进策略。
