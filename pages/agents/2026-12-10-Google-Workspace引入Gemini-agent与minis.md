# Google Workspace 引入 Gemini agent 与 minis：跨应用执行、有独立邮箱的"AI 同事"、统一管理后台

- Source: 宝玉长帖 [dotey/2130726177279037717](https://x.com/dotey/status/2130726177279037717)（2026-12-10 02:08 北京时间）引用 [@GoogleWorkspace](https://x.com/GoogleWorkspace/status/2130672680235942376)
- 官方博客（本批已读前半与 minis、管理部分）：[Welcome to the agentic workspace: introducing the Gemini agent and minis in Google Workspace](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace)（December 9, 2026）
- 管理后台：[gemini.admin.google.com](http://gemini.admin.google.com)（本批未登录查看）
- Captured: 2026-12-10 08:30 北京时间 @dotey 批次
- Evidence: x-thread + 官方博客部分核验

## 一句话

Google 12 月 9 日宣布把 **Gemini agent** 放进 Gmail、Docs、Sheets、Slides 和 Chat：用户交代目标而不是逐步指令，它跨应用翻邮件、查 Drive、做表格和幻灯片，**对外发送前停下来等人批准**。同时推出专用智能体 **minis**，其中**团队 mini 有自己的 Workspace 账号、邮箱（name@agents.公司域名）、Drive、日历和云电脑**，从零权限开始，像新员工一样被共享资料。针对 Gemini 4 Neon 调优。

## 能干什么

- Gmail 的 AI Inbox 把急件排到最上面，一键交给 Gemini：它去 Drive 找最新资料、备好回信，人看过再发。
- 跨公司约会议：从旧邮件和会议里找出该请谁、起草邀请，**在确认关口停下**，人点"批准"后才以本人名义发出；之后跟踪回复、找共同时间，发日历邀请前再确认一次。
- 任务在云端持续执行，合上电脑也会继续；可把验证过的流程用自然语言做成可复用 skill。
- 通过 MCP 连接 Jira、Microsoft 365、Salesforce、ServiceNow、Slack 等第三方系统。
- 独立的 Gemini agent 体验（单独的提示窗口，含研究、分析、媒体、代码）逐步在网页和手机端推出，桌面 App 随后。

## minis：双智能体模型

- **个人 mini**：以用户本人的 Workspace 身份做专项工作，只访问用户授权的工具和文件；没有本人明确批准不能对外发消息。
- **团队 mini**：面向团队常设职能、角色或项目的"同事型"智能体。有独立、经过验证的 Workspace 账号和邮箱，入职时**零权限**，只看被共享的 Drive 文件夹、转发的邮件线程或被拉进的 Chat 空间。
- 协作方式：在 Chat 群里 @ 它派活；在 Docs 里选中段落、在评论里 @ 它，它以自己的身份实时移动光标、给出建议修改并在边栏回复，改动记入版本历史。
- 上线顺序：先预览团队 mini；个人 mini 以及团队 mini 在 Chat、Docs、邮件中的多人协作"未来几周分批推出"。

## 谁能用

- 今天起逐步开放给**新注册**的自助 Business Standard、Business Plus 客户（Workspace 应用内 + 独立 Gemini agent 网页/手机）；Business Starter 只有独立 Gemini agent 网页/手机版。
- 老的合格 Business / Enterprise 客户未来几周分批，或加入 Gemini Beta 提前（Plus 先行）。
- 首批排除 Enterprise Starter、教育版、个人 Google One。
- 宝玉写"Workspace 商业版不另收费，但有用量额度"，并引 VentureBeat 对照微软 365 Copilot 企业版每人每月 30 美元需另购许可；官方博客没有单独的价格段落，本批未核 VentureBeat。

## 治理

- 新的统一 Gemini 管理后台 gemini.admin.google.com：管理 minis 及其负责人、执行访问与合规策略、监控用量与花费。
- 企业组织**默认不允许**员工创建团队 mini，管理员可对特定群组开启。
- 安全：过滤恶意指令和不可信上下文；代码执行和网页浏览在隔离的临时沙箱里；外部工具流量经 agent gateway 审计。

## 为何值得记

办公套件里的 Agent 从"侧边栏副驾"走向"有身份、有邮箱、零权限入职的团队成员"，和微软 9 月给 Autopilot 智能体配独立身份、OpenAI 预告 dots 会有邮箱是同一方向。设计上值得注意的是**身份与数据边界分离**（个人 agent 用本人身份、团队 mini 单独账号从零授权）和**对外动作的确认关口**，这两点可作为多 Agent 协作系统的权限设计参照。

## 关键词

Google Workspace, Gemini agent, minis, 团队 mini, AI 同事, 独立邮箱, human-in-the-loop, MCP, Gemini 4 Neon, 宝玉
