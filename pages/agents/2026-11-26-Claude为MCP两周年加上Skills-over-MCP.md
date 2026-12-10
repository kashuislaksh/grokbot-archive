# Claude 为 MCP 两周年加上 Skills over MCP、Tasks 和 Elicitation

- Source: [@dotey/2125421676582043960](https://x.com/dotey/status/2125421676582043960)（2026-11-25 10:49 北京时间），引用官方 [@ClaudeDevs/2125289794871963935](https://x.com/ClaudeDevs/status/2125289794871963935)（2026-11-25 02:05 北京时间）；该帖线程后续还说明了 File Uploads 即将推出
- 官方说明（已打开正文）：[MCP servers can now ship skills, run tasks, and more with Claude](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)
- Captured: 2026-11-26 08:30 北京时间 @dotey 早批
- Confidence: 三项能力的含义、发布状态和套餐范围，以官方说明为准。宝玉对「Skills 与 MCP 一起发布以避免版本不一致」「Tasks 做异步后台」「Elicitation 在删仓库前要完整输入仓库名」的解释，与官方例子相符，但是面向使用的概括，不是规范条文。本批未观看他附的两段演示视频，也未在 Claude / Claude Code 里实际打开这些能力做复核。

## 一句话

MCP 两周年之际，Claude 把更多「像和另一个 Agent 协作」的能力接到了协议上：Skills over MCP 进入公开测试，服务器可以随工具一起发布技能；Tasks 和 Elicitation 正式可用，分别用于长时间后台任务，以及在敏感操作中途向用户确认。官方还预告 File Uploads 即将推出。

## 官方怎么说

官方文章把这次更新概括为：Claude 可以更像对待另一个 Agent 那样对待 MCP 服务器——向它学习、把工作交给它、并在过程中交换输入和文件。文章还写，这些能力属于开放 MCP 规范及其扩展，支持它们的服务器也可以在其他兼容客户端里工作，不只限 Claude。

**Skills over MCP（公开测试）**：工具名称和说明只能告诉 Claude 服务器能做什么，覆盖不了具体工作流。服务器现在可以随工具发布 skills，为多步任务提供手册；Claude 只在需要时加载，省上下文；skills 随服务器更新，用户不必再单独安装一份。官方举例：Shopify 端到端改店铺，HubSpot 做客户开通，Atlassian 调用组织上下文，Carta 即将支持从上传文件起草和发放股权。适用范围：在 Claude 和 Claude Code 里对 Pro、Max、Ultra 默认开启，Team 需管理员打开，Enterprise 即将推出。

**Tasks（正式可用）**：以前工具调用必须完成，Claude 才能继续。现在服务器可以跑耗时操作，甚至完整的 Agent 循环，Claude 先干别的，完成后再取回结果。官方举例：ZoomInfo 用它做过去要好几轮提示才能完成的账户和联系人调研。

**Elicitation（正式可用）**：服务器可以在调用中途停下来，用表单或链接向用户要输入，然后再从停下的地方继续。官方举例：Supabase 在创建付费项目或执行破坏性 SQL 前确认费用；Railway 在删除服务等可能破坏性变更前询问；GitHub 要求用户输入仓库名称，然后 Agent 才能删除该仓库。Tasks 和 Elicitation 对 Pro、Max、Ultra 正式开放，正在向 Team 和 Enterprise 铺开。

**File Uploads（即将推出）**：宝玉主帖没有单独展开。官方和 @ClaudeDevs 跟帖写，Claude 将能把 PDF、表格和图片交给 MCP 服务器，而不经过上下文窗口。将在 Claude 和 Claude Code 向 Pro、Max、Ultra 以及符合条件的 Team / Enterprise 推出。

文章还给出一组背景数字：MCP SDK 每月下载超过 **7 亿** 次，Claude 上已有超过 **1 万** 个 MCP connectors。过去一年的配套改进包括：工具搜索可按需加载工具定义，在多服务器场景下可把它们占用的上下文减少 **85% 以上**；最新规范是无状态的；企业托管授权扩展让管理员一次授权、用户自动连接；MCP Apps 扩展把完整界面做到对话旁边或全屏。

## 宝玉的解释

他把官方帖概括成三个能力：

1. Skills over MCP：以前 skills 和 MCP 可以分开发布，但版本管理是大问题——工具说明更新了、skills 还是旧的，就会出事；现在可以一起发布，避免两边版本不一致。
2. Tasks：把一部分耗时较长的任务变成异步后台执行，Agent 不必空等，可以先做其他事，完成后再继续。
3. Elicitation：在敏感操作之前确认。例如删除 GitHub 仓库时，不只是点一下确认，还得完整输入一遍仓库名称，避免 Agent 搞错、人又随手点了确认。

这三条与官方文章和 GitHub 的例子一致。关于「一起发布避免版本不一致」，是他从使用者角度做的概括；官方更强调 skills 随服务器更新、用户无需另装。

## 关键词

MCP, Skills over MCP, Tasks, Elicitation, File Uploads, Claude, Claude Code, Anthropic
