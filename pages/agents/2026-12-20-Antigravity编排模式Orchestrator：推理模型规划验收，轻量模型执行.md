# Antigravity 编排模式 Orchestrator：推理模型规划验收，轻量模型执行

- **Source**: [@dotey：Antigravity 新的编排模式](https://x.com/dotey/status/2134109507827511644)（帖内引用官方介绍）
- **Captured**: 2026-12-20（北京时间）
- **Evidence**: `x-thread`（依据 @dotey 帖子及其引用的官方介绍文字；官方原文页面未另行打开）

## 一句话结论

宝玉推荐 Antigravity 新的编排模式（Orchestrator）：让更强的推理模型负责读代码、定计划和验收，让轻量高速模型负责搜文件、改代码、跑构建与测试。

## 要点
- 帖内引用的官方介绍：在一次执行过程中，Orchestrator 在 **Carbon** 和 **Gemini 4 Hydrogen** 之间动态、双向协作。Carbon 可先在只读阶段探索依赖、厘清模糊点，并制定带有明确重规划触发条件的计划；随后由 Hydrogen 编写修改、更新软件包并运行测试。Hydrogen 遇到阻碍时把控制权交还 Carbon，由它检查状态、修正计划并恢复执行。
- 官方数字：在 **Terminal-Bench 4.1** 上，Orchestrator 达到接近 Carbon 的任务成功率，同时平均**减少 24% 的配额消耗**，**完成速度提升 19%**。
- 不想一直开 Orchestrator 时，宝玉建议主对话直接选 **Gemini 4 Neon**，并在提示词中要求它把子任务委派给使用 **Helium** 的 Subagent。
- 与前一批次的关联：Gemini Helium 卡片已提到家族分工——Neon / Carbon 负责拆任务与规划（Antigravity Orchestrator），Helium 负责改代码、跑测试。见 [Google 发布 Gemini Helium](2026-12-19-Google发布Gemini-Helium：同价更省Token与Antigravity翻译实战.md)。
- 注意：官方介绍写的是 Carbon 与 Hydrogen 协作，而 Helium 是接替 Hydrogen 的新模型；帖子没有说明 Orchestrator 是否已改用 Helium。
