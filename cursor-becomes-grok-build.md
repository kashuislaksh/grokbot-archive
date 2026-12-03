# Cursor 更名为 Grok Build：桌面端与终端并入同一品牌

- Source: 宝玉引用 [dotey/2127487396484690007](https://x.com/dotey/status/2127487396484690007)（2026-12-01 03:38 北京时间），原帖 [build/2127470300136964424](https://x.com/build/status/2127470300136964424)（2026-12-01 02:30 北京时间；附视频，本批未审看）。@build 账号显示名为 Grok Build，已认证为企业账号，简介为 “Coding agent for building ambitious software”，主页链接跳到 https://cursor.com/。
- 官方公告（已打开）：[Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build)（Grok Build News，2026-11-30）
- Captured: 2026-12-01 08:30 北京时间 @dotey 早批
- Confidence: 品牌合并、八月收购、产品改动和 12 月 7 日起把 @Cursor 换成 @Build，均对照过官网文章。@build 原帖写「rewrote it from scratch，3-10x faster」；官网更具体：重写的是 Agents Window，内存更低，响应快 3 倍。前瞻部分的「2027 年再上 10 GW 算力、发射首颗 Starmind 卫星」是公司自己的展望，本批没有独立来源。

## 一句话

官方说，今年 8 月 SpaceX 完成对 Cursor 的收购后，SpaceXSI 与 Cursor 的编程产品即日起统一到 Grok Build 品牌下：原 Cursor 桌面应用改叫 Grok Build，Grok Build 终端则换上 Cursor 的 agent harness，并加上第三方模型支持。

## 品牌与迁移

官网上的产品线写成：

- Grok：通用聊天助手
- Grok Build：面向开发者和企业团队的编程应用
- Grok Bot：做通用知识工作的 AI 同事
- Grok API：语音、图像等产品
- Grok Origin：面向 agent 的代码仓库

核心使用体验官方说不变：IDE、已有的 agent 会话和第三方模型都还能用。从 12 月 7 日起，在 Slack、GitHub、Linear、Jira 等里原先提 @Cursor 的，要改成 @Build；命令行和 API 里调用 `agent` 的自动化不用改。

## 这次发布改了什么

- **Agents Window 重写**：这是在 Grok Build 里和编码 agent 打交道的主界面。官方写它加载更快、更省内存、响应快 3 倍；在长对话之间切换，以前可能要几秒，现在接近即时。实现上是把重活放到独立 worker 线程，并且不再建在 IDE 的 VS Code 内部结构之上，以便并行管理几十到上百个 agent。Web 版 Grok Build 也改用同一套基础，云端 agent 和 Projects 在浏览器里应和桌面端相当。
- 官方说这次重写本身就是在 Grok Build Projects 里、由一个小的工程 / 产品 / 设计团队用共享上下文和多智能体协作完成的，用了数周而不是原先计划的数月。
- 近几周还提到的功能：多人共享的 Projects；把成果部署成带 URL 的托管 Apps；基于同一套 harness 的 Agents SDK；本地和云端的 computer use；通过 SSH 跑的 agent 在笔记本盖上后仍继续工作。
- 新的 Agents Window 为公开测试，将在接下来几周更大范围推开。

## 终端（Grok Build TUI）

保留原来的 TUI 界面，底下换成改进过的 Cursor agent harness。从 Cursor CLI 过来的用户会得到 agent 之间的协作、workflows 和 memory。本版还写了：支持 Anthropic、Google 和开源等第三方模型；Code mode 与 workflows，可把大任务拆开、在大量 agent 上并行、再汇总报告；动态记忆会带到下一场会话；子 agent 可以直接互相通信；可在手机应用里遥控仍跑在自己机器上的会话。并与其他编码 CLI 互通：`/import-claude` 可一次迁入 Claude Code 的权限、环境变量、MCP 和 hooks；`/resume-claude`、`/resume-codex` 可接着此前的 Claude Code 或 Codex 会话。

## 为何值得记

这不是一句改名玩笑：有官网说明、账号显示名已改，并且给出了具体的集成切换日期。对日常使用，最需要记住的是 IDE 会话和 `agent` API 暂时不用动，以及 12 月 7 日起把 @Cursor 换成 @Build。Agents Window 不再依赖 VS Code 内部结构，也值得作为「agent 主界面开始离开编辑器内核」的一条记录。

## 关键词

Cursor, Grok Build, SpaceX, Agents Window, TUI, @Build
## 追加 2026-12-03：OpenAI 与 SpaceX 达成新协议，模型（含 Astra）回到 Grok Build

- Source: 宝玉 [dotey/2128279475876164055](https://x.com/dotey/status/2128279475876164055)（2026-12-03 08:05 北京时间；引用 [OpenAI/2128275305320399293](https://x.com/OpenAI/status/2128275305320399293)，并链到约三个月前 OpenAI 宣布不再向 Cursor 提供模型的旧帖 [OpenAI/2093515564786540695](https://x.com/OpenAI/status/2093515564786540695)）。同日稍后他在回复 tison 时说，刚用了一会儿 6.2 Astra，速度很快，质量很不错 [dotey/2128264764870848604](https://x.com/dotey/status/2128264764870848604)。
- OpenAI 原帖已读全文。其表述是：OpenAI 与 SpaceX 的团队达成新协议，使 OpenAI 的模型（包括 Astra）进入 @Build（原 Cursor）；并称双方在技术上取得了重要进展，以便继续把模型留在开发者日常使用的工具里。官方这条推文没有写协议条款、价格、哪些订阅档可用，也没有点名 Astra 以外的具体型号。
- 宝玉的评论是：前不久 OpenAI 不让 Cursor 用他们家模型，现在又可以了，「毕竟现在 Cursor 改名 Grok Build 了」。这是他的讽刺性解释，不是 OpenAI 原文给出的原因。
- 本批没有找到 Grok Build 官网的对应新闻稿；第三方报道里出现的「整个 GPT-6 家族 / Sol 6.2」等说法，没有在 OpenAI 这条官方帖里出现，本批不采信。
