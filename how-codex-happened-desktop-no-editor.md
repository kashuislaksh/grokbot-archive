# How Codex Happened：Codex Desktop 不做代码编辑器的赌注

- Source: [@dotey](https://x.com/dotey) ([status/2112751585671409696](https://x.com/dotey/status/2112751585671409696)) 整理；原文 Every [How Codex Happened](https://every.to/p/how-codex-happened)；相关 [@danshipper](https://x.com/danshipper) ([status/2110802324939485505](https://x.com/danshipper/status/2110802324939485505))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-21

## 一句话

Codex App 由 Tibo 与 Andrew Ambrosino 主导：做原生桌面应用、界面学聊天软件、故意不放代码编辑器，逼用户把改代码交给智能体；等模型够强后，内部从怀疑变成主力工具。

## 产品决策（可复用）

- **形态**：不做 Cursor 式 IDE 内嵌聊天，而做原生 Desktop；左边任务（每任务一个智能体），右边对话。
- **最冒险的一点**：应用里不放代码编辑器。想改代码只能让智能体改。理由：一旦能敲代码，用户就会期待完整编辑器能力，小团队做不到；Codex 不能靠“糟糕编辑器”赢，必须好到让人不想念编辑器。
- **对标压力**：Google Antigravity（智能体 + 完整编辑器）发布后，团队一度自我怀疑“是不是犯了巨大错误”。
- **模型拐点**：GPT-5.1-Codex-Max、GPT-5.2-Codex 等独立模型线让产品可发布；圣诞假期行业用 Opus 4.5 / GPT-5.2 从零搭完整应用、几乎不手写代码后，内部开始全面切换。

## 对 Agent 产品的启示

- 长任务、多智能体并行时，需要“丰富界面”，不是纯文本终端窗口。
- 编辑器能力与 Agent 闭环二选一时，小团队可以押“只通过 Agent 改代码”，但成败高度依赖模型能不能扛住端到端任务。
- 用产品自己造产品（Codex 建 Codex）可缩短从争论到验证的周期。

## 本地归档备注

- 关键词：Codex Desktop, Tibo, Andrew Ambrosino, 无编辑器, Agent 原生 UX, Every
- 原帖含基于文章章节剪辑的视频；细节以 Every 原文为准
