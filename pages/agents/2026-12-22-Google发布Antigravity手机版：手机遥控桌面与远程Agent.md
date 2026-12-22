# Google 发布 Antigravity 手机版：手机遥控桌面与远程 Agent

- **Source**: [宝玉：Antigravity 手机版来了](https://x.com/dotey/status/2135078941970829647)（2026-12-22 02:24 北京时间），引用 [@_mohansolo 发布帖](https://x.com/_mohansolo/status/2135072489416048738)
- 官方博客：[Introducing Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/)（Antigravity Team，2026-12-21）
- **Captured**: 2026-12-22（北京时间）@dotey 批次
- **Evidence**: `x-thread` + 官方博客正文已读；截图未审看

## 一句话结论

Google 在 Android 和 iOS 上线 Antigravity 原生手机应用。宝玉概括为「手机上就可以遥控桌面上的 Antigravity 运行」；官方还提供不需要电脑的远程 Agent。

## 要点（官方博客）

- **远程 Agent**：任务在 Google 托管的隔离环境中运行，电脑关机也能继续；应用内可看实时的应用和浏览器预览。远程 Agent 可连接 GitHub 仓库。
- **远程控制**：重的构建留在工作站，通过加密连接与 macOS、Windows、Linux 上的 Antigravity 桌面应用或 CLI 配对，从手机操控。首页顶部一个切换器把已配对机器和远程环境放在一起。
- **任务面板**：置顶线程在最上，标明哪些需要输入、哪些在运行、哪些已在后台完成；只在 Agent 被阻塞或完成时推送通知。可以回答追问、中途追加指示、单手批准操作。
- **审查**：进度用清单展示而非原始日志；可看语法高亮的逐行 diff、文件修改和测试结果，批准或拒绝终端命令；可在计划或文档上划线留评论。
- **大屏**：折叠屏展开和 iPad 上变成并排工作区。
- **可用范围**：个人 Google 账号（@gmail.com）或符合条件的 Workspace 账号（Gemini Team、Workspace 按量付费）；Gemini Enterprise 不可用；EEA、英国、瑞士以外且支持 Antigravity 的地区可用。

## 为何值得记

Agent 编排从桌面延伸到手机：离开工位也能处理 Agent 卡住等待审批的环节，和此前记录的 [Antigravity 编排模式 Orchestrator](2026-12-20-Antigravity编排模式Orchestrator：推理模型规划验收，轻量模型执行.md) 属于同一产品线的使用面扩展。
