# Computer Use：AI 没有手，怎么操作电脑？

- Source: [@dotey](https://x.com/dotey) ([status/2113694852281938162](https://x.com/dotey/status/2113694852281938162))；附两段讲解视频（横屏 ~6.9 min + 竖屏 ~6.4 min）
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-23
- Nature: 机制讲解 / Agent 桌面操控架构

## 一句话

模型只负责「看和想」，真正点鼠标、开软件的是另一段执行程序；二者一圈圈「看 → 想 → 做 → 查」。Mac 能后台跑、Windows 往往要占桌面，差异来自系统能力而非模型本身。

## 要点（帖文提纲；口播细节见视频）

帖文明确要回答的四个问题：

1. **定位**：它怎么知道按钮在哪——截图视觉、辅助功能（Accessibility）树、以及软件接口各自怎么用。
2. **前后台**：为什么在 Mac 上能躲在后台干活，在 Windows 上却常常要占着你的桌面。
3. **速度**：新模型 GPT-6 Astra 变快了多少，这些数字出自谁（归因很重要，避免口头传播失真）。
4. **安全**：它在你电脑上乱点，安全边界是什么。

架构拆分（帖文核心）：

- **感知 + 规划**：多模态模型看屏/读 UI 状态，决定下一步。
- **执行器**：独立程序把动作落到 OS（点击、键入、启动应用）；不是模型「长出手」。
- **闭环**：做完再查，失败则下一圈——与 Claude Computer Use / 桌面 Agent 产品同构。

## 本地含义

评估桌面 Agent 时分开看「模型」与「执行层/权限模型」；Mac 后台能力可能影响产品形态；安全默认假设「能点就能乱点」，需要确认框、allowlist 或沙箱。

## 关键词

Computer Use, Accessibility, screenshot, agent loop, Mac background, Windows desktop, GPT-6 Astra, safety
