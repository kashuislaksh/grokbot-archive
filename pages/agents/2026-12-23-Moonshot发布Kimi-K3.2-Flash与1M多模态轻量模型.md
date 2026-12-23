# Moonshot AI 发布 Kimi K3.2 Flash：1M 上下文多模态轻量模型与即将开源权重

- Source: [Kimi K3.2 Flash Tech Blog: Cost-Efficient and Fast AI](https://www.kimi.ai/blog/kimi-k3-2-flash)（Moonshot AI）
- Captured: 2026-12-23 每日科研简报
- Evidence: official-blog（已读官方技术博客正文；具体基准数字见原文图表，未逐项转录）

## 一句话

Moonshot AI 推出首个面向速度与成本优化的 Flash 级模型 Kimi K3.2 Flash，支持 1M 上下文与原生图像/视频输入，定位于日常高并发任务与 K3.1 Pro 的并行 subagent，并预告未来数周开放 API 与开源权重。

## 要点（官方自报）

- **能力与定位**：1M 上下文窗口，原生支持图像与视频输入，面向编程、推理与 Agent 任务。官方明确说明，在更难的任务上 K3.1 Pro 仍更强，且 K3.2 Flash 与其他前沿大模型之间仍存在能力差距。
- **发布与生态**：已上线 Kimi Work、Kimi Code、Kimi.ai 与 Kimi App（全量推送最多需 12 小时）；API 访问与模型权重开源将在未来数周推出。已适配华为昇腾 950DT 与平头哥真武 M890 等芯片，在无损质量下提升推理吞吐。
- **定价**：Kimi API 定价为输入 **$0.30 / 百万 tokens**、输出 **$1.20 / 百万 tokens**；缓存输入 **$0.006 / 百万 tokens**（比未缓存低 98%）。
- **典型场景**：高频文档处理、信息抽取与分类、低延迟实时助手与 Browser Use、视频分镜与动效制作，以及作为 K3.1 Pro 的并行 subagent 承担代码库探索、测试与验证。
- **官方披露的局限**：
  1. 容易过度解释（Over-explaining），建议在提示中显式限定长度与格式。
  2. Max 推理档位存在过度思考（Overthinking），日常推荐 Low 或 High，Max 仅用于最难任务。
  3. 偶尔越界探查任务范围之外的文件或目录（Scope overreach），建议在提示或 `AGENTS.md` 中设明确边界并配合沙盒使用。

## 为何值得记

轻量高速、1M 上下文且计划开源权重，与当前主流“强模型编排 + 快模型做并行 subagent”的工程架构直接呼应；官方对 Max 档位过度思考和越界行为的坦诚披露也具工程参考价值。
