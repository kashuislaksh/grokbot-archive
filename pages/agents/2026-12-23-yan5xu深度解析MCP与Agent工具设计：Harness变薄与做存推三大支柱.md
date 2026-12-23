# yan5xu 深度解析 MCP 与 Agent 工具设计：Harness 变薄与「做、存、推」三大支柱

- Source: https://x.com/yan5xu/status/2134976432480944478 | https://x.com/i/article/2134962092793114624 | 宝玉推荐 https://x.com/dotey/status/2135193408327340427
- Captured: 2026-12-23 08:40 (UTC+8)
- Evidence: x-article-fulltext（约 2 万字技术长文，宝玉评“干货推荐，相当的有技术含量，需要反复阅读才能消化吸收”）
- Full text: [长文全文](../../clippings/2026-12-23-yan5xu：MCP生态反转与Agent工具设计的做存推三大支柱.article.md)

## 一句话结论

2026 年初社区一度高喊“CLI 杀死 MCP”，但年底大厂 MCP 生态反而逆势爆发；根因不是 MCP 协议本身不行，而是早期把底层 REST API 原样包成 MCP 丢掉了“UI/App 层”，且团队把业务定制塞进了本该变薄的 Harness。好的 Agent 工具应围绕**「做、存、推」三大支柱**设计。

## 关键事实与数据

- **年初 CLI 浪潮**：2026 年 2 月 OpenClaw 创始人 Peter Steinberger 公开炮轰 MCP、Andrej Karpathy 称 CLI 是 Agent 最顺手界面、HN 热文《MCP is dead. Long live the CLI》447 分；微软（Playwright CLI）、Cloudflare（cf）、钉钉、企微、腾讯会议、知乎相继发布官方 CLI。
- **年底 MCP 生态反转**：
  - **Atlassian Jira MCP v2**（10 月底，按任务而非按接口重构）：工作日日调用超 **1,500 万次**，月活近 **200 万**，自 3 月起增长 **8 倍**。
  - **Google Workspace MCP Server**（11 月 24 日发布，12 月 18 日扩充 Tasks 与 Chat）。
  - **Salesforce MCP Server**（12 月初）：仅暴露 **5 个工具**，背后串联 **28,000+ 接口**。

## 核心架构判断

1. **为什么大多数 MCP 效果差**：直接把底层 API 映射给模型，等于拿掉了原本面向人类的 UI/App 层（状态汇总、工作流编排、约束校验全没了）。
2. **让 Harness 退回薄层，沙盒只是工具**：模型迭代逼着 Harness 变薄，但业务定制不断往主框架塞逻辑导致回归测试和发版泥潭；正确做法是将定制化下沉到工具层，让基座模型升级直接转化为整体能力提升。同时明确：**Agent Loop 是本体，沙盒只是 Agent Loop 上的一个工具**，并非一一对应。
3. **Agent 工具设计的「做、存、推」三大支柱**：
   - **做（Tools / Tasks / Elicitation + 动态 `<hint>`）**：按任务意图设计动作而非照搬底层接口；把分钟/小时级异步任务和原位人工审批接进执行边界；用返回尾部的动态 `<hint>` 替代塞满系统提示词的厚重说明书，在踩到边界那一刻就近给出指引。
   - **存（Record System）**：每个 Agent 工具都应管好自己的记录系统，把共享状态与工具层 Memory 从临时聊天窗口里解放出来——长期运行的 Agent，持续沉淀的数据本身就是智能来源。
   - **推（Events）**：翻转驱动方向，内置异常感知与因果自包含事件（带 `eventId`、`cursor` 与上下文负载），避免“哑巴通知”逼着模型连查三次。

## 为何值得记

把 2026 年全年关于 CLI vs MCP、Thin Harness、Sandbox 定位以及工具层状态/事件设计的争论收束成了一套可落地的工程范式，与 Lee Robinson CS146S 讲座中的 Harness 原则高度互证。
