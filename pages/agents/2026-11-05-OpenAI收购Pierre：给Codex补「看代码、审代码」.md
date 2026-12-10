# OpenAI 收购 Pierre：给 Codex 补「看代码、审代码」

- 官方：[OpenAI to acquire Pierre Computer Company, Inc.](https://openai.com/index/openai-to-acquire-pierre/)（2026-11-04）
- 中文长帖：[@dotey](https://x.com/dotey/status/2118010240587239540)（2026-11-04 23:59 北京时间 / 15:59 UTC）
- 跟帖（早知 Codex 用 Pierre）：[@dotey](https://x.com/dotey/status/2118011083797807403) → 引 [2026-05 帖](https://x.com/dotey/status/2051864435858276833)
- 官方 X：[@OpenAINewsroom](https://x.com/OpenAINewsroom/status/2117999237745049883)
- 相关已有笔记：`2026-11-03-AI写代码太快，Git扛不住：OpenAI-Pando-vs-Anthropic-Scion.md`（Pando）
- Captured: 2026-11-05 09:00 SGT @dotey 批次

## 一句话
OpenAI 宣布将收购 Pierre Computer Company（金额未披露）。Codex App 里浏览文件、看 diff 已在用 Pierre 开源的 Trees / Diffs；收购动机是 agent 写码量暴涨后**审查**成为瓶颈，并与内部 Pando 搭配，目标是把「agent 建第一个分支 → 部署上线」整条链路放进 Codex。

## 要点
- **已在 Codex 里的组件**：Trees（文件导航）、Diffs（改动审阅；含 Edit mode，审到问题可当场改那一行）。
- **Pierre 其他产品**：Highlights（流式语法高亮，跟随 agent 打字更新）；Code Storage（给 App 用的类 Git 存储/历史 API）。
- **动机**：并行 agent 产出让人审代码成瓶颈；本周刚公开内部源控后端 Pando（见相关笔记）；野心是 Codex 成为开发者与 agent 一起做大项目的地方。
- **对用户**：OSS 继续开源并继续贡献；Code Storage 客户收购完成后可继续用，功能会逐步并入 Codex（单独保留多久未说）。
- **交易**：尚须监管等常规 closing 条件；完成前两家独立。
- **宝玉早知**：2026-05 分析 Codex 源码时已指出 TreeView / Diff View 来自 `pierrecomputer/pierre`。

## 与 Pando 的关系
Pando 是 OpenAI **内部** agent-scale 源控后端（仍走 Git 协议）；Pierre 补的是面向 Codex 用户侧的**导航 / 审阅 / 存储 API** 与开源组件。详见 `2026-11-03-AI写代码太快，Git扛不住：OpenAI-Pando-vs-Anthropic-Scion.md`，此处不重复 Pando 规模数字。

## 为何值得记
「Agent 产能」瓶颈从训练/推理延伸到**审查与源控 UX**：收购 Pierre = 把审代码工具链并入 Codex 产品面，而不仅是内部工程。

## 关键词
OpenAI, Pierre, Codex, Trees, Diffs, Highlights, Code Storage, Pando, code review, agent-scale
