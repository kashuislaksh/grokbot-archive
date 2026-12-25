# Alma 开源：MIT 协议跨端 AI Agent Harness 与 herdr 客户端

- **Source**: [@dotey 推荐](https://x.com/dotey/status/2136169009112404176) · [@yetone 开源官宣](https://x.com/yetone/status/2136138336209432857) · [GitHub: yetone/alma](https://github.com/yetone/alma)
- **Captured**: 2026-12-25 08:43 (Asia/Shanghai)
- **Evidence**: x-thread, fulltext-verified

## 核心结论

知名开发者 **@yetone** 正式以 **MIT 协议**开源 **Alma**（桌面端、iOS、Android、服务端及加密中继全套代码），宝玉评价“关注了很久，非常优秀的 Agent 产品”。Alma 定位为 AI Agent Harness 兼 [herdr](https://herdr.dev) 的全平台 GUI 客户端，核心体验是把所有 **Claude Code、Codex、pi agent** 会话统一呈现为聊天流，主动提醒哪个 Agent 需要人介入，并支持桌面与手机端随时接管。

## 架构与代码仓布局（来自 README）

- **内置能力**：除聚合外部 Coding Agent 外，自带内置 Agent，支持主流模型提供商、**Skills、MCP、内置浏览器与本地记忆**。
- **跨端全栈实现**：
  - `desktop-native/`：macOS / Windows / Linux 原生桌面应用（**Go + Mygo**，含 vendored & patched `third_party/mygo`）。
  - `electron/`：`alma-server` 无头 Node.js 侧车后端（REST + WebSocket、SQLite/Drizzle、AI SDK providers、channels、relay 与推送）。
  - `server-go/`：`alma-server` 的 Go 移植版（接管端口并将尚未迁移部分委托给 Node 子进程）。
  - `ios-native/`：iOS / iPadOS 原生应用（**Swift 6 + SwiftUI**）。
  - `android-native/`：Android 原生应用（**Kotlin + Jetpack Compose**）。
  - `relay-server/`：桌面与手机端之间的**端到端加密中继服务**部署代码。
  - `shared/`：前后端共享契约（i18n、thread ledger 规范、relay E2E、API 类型、主题）与 `postmortem/` 事故复盘目录。
- **官网与文档**：[alma.now](https://alma.now)
