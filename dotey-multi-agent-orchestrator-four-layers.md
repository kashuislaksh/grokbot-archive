# 宝玉：多 Agent 编排器可以看成四层楼

- Source: 宝玉长帖 [dotey/2127694846206861746](https://x.com/dotey/status/2127694846206861746)（2026-12-01 17:22 北京时间；引用 Erwin [ErwinWu000/2127418399672463751](https://x.com/ErwinWu000/status/2127418399672463751)，资料来源写为 Erwin《How to Build a Multi-Agent Orchestrator from Scratch》）。帖下附两条讲解视频（约 423 秒与 390 秒）。本批读的是帖文，没有审看视频，也没有打开 Erwin 的 X Article。
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批
- Confidence: 四层定义和取舍来自宝玉对 Erwin 拆解 T3 Code、Orca 的转述，不是对这两个开源工具源码的核对。

## 一句话

让 Claude Code 写后端、Codex 写前端、中间没有管道时，缺的不是更聪明的模型，而是一层编排器；宝玉按 Erwin 的思路把它盖成四层：怎么发现队友、怎么传话、崩了怎么办、换模型会不会失忆。每一层都没有标准答案，只有取舍。

## 四层

1. 模型怎么知道能叫队友：用 MCP，还是命令行加 Skill。
2. 队友之间怎么传话：调函数，还是写信箱。
3. 程序崩了怎么办：事务性发件箱和派单号。
4. 换模型会不会失忆：总账加书签，只补缺的几轮。

场景设定是两个互不认识的 Agent 分工，中间没有现成管道。看懂这些取舍，就知道 T3 Code、Orca 一类工具在后台替你操心什么。Erwin 原帖还提到 Paseo，并强调很多人分不清 harness 和 orchestration tools。

## 为何值得记

这是一份很短的架构地图，适合在动手写「多 Agent 协作」之前先问四层分别选了哪边。和 susu-anthropic-agent-infra-reading-list.md 里「并行不等于更高效、真正的分布式还要邮箱和可靠投递」可以对照。帖下视频若要核对细节，需要另看。

## 关键词

multi-agent, orchestrator, T3 Code, Orca, Paseo, MCP, mailbox, outbox, memory bookmark, Erwin
