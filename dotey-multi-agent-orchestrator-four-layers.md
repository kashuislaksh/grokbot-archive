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
## 追加 2026-12-03：Erwin 第二篇——从样板间到能开工的车间（已读 X Article）

- Source: 宝玉 [dotey/2128218433359606181](https://x.com/dotey/status/2128218433359606181)（2026-12-03 04:03 北京时间；引用 [ErwinWu000/2128133510900883789](https://x.com/ErwinWu000/status/2128133510900883789)）。Erwin 的 X Article 已打开全文前半至 Closing Thoughts 开头：《How to Build a Multi-Agent Orchestrator from Scratch (Part 2)》（https://x.com/i/article/2127766374751825920）。接口返回的正文在结尾句 “Getting ACP harness drivers, work” 处被截断，最后一两句可能不完整；宝玉帖下另有两条讲解视频，本批未审看。
- 宝玉的场景还是：Claude Code 写后端、Codex 写前端、两个 Agent 同时改一个仓库，要么抢同一个文件，要么抢同一个端口，各自改得都对，合到一起却跑不起来。他说上一期搭好的编排器还只是样板间。结论是：**代码交给程序，怎么干交给模型；先做 ACP 驱动、worktree 隔离和流程关卡，沙箱等团队大了再加。**

Erwin 正文把「编排器如何驱动底层 harness」和「多 Agent 并发」当成生产上真正难的部分，并和 Part 1 的方向做了对调：

- **MCP 对 ACP。** MCP 是编排器作为 server、向外暴露能力给模型调用；ACP（Agent Client Protocol）是编排器作为 client、向下驱动并打断底层 harness，接管会话流和权限回调。实践走了三阶段：无头 CLI（单向、权限批准容易卡住）→ 各家原生 SDK（双向有了，但每家一套适配）→ ACP（被比作 coding agent 的 LSP，把文件、终端、权限也收进同一协议）。他承认 ACP 在各 Agent 上的落地还远未完成，所以成熟工具往往对 Claude Code、Codex 这类旗舰仍走私有协议，以保证功能完整，其余才走 ACP，减少适配成本。
- **隔离的三层，以及隔离不够。** 从窄到宽：目录/文件锁（实现简单，但严重破坏并行，Git 暂存区和构建产物仍可能冲突）；Git worktree（源文件隔离了，端口、全局缓存、本地 API 凭证仍会打架）；worktree 再进 Docker（源文件、端口、环境变量都分开，内存更重）。即便进了容器，逻辑冲突仍在：后端在自己的分支改了响应字段，前端按旧字段写，两边单独看都干净，一合并就坏。他建议不要幻想用机制抓尽逻辑冲突，而是把人类大团队已经用过的规范写进调度：先锁定共享接口或类型文件再并行（他估计单这一条能消掉大约 80% 的集成冲突，这是文中的经验判断，不是对照实验）；像 CODEOWNERS 那样给每个 worker 可写路径白名单，改 package.json 这类共享文件就交给协调者；worker 不直接合进 main，而是进 merge queue，由编排器逐个 rebase 并跑 CI，冲突再把上下文送回该 worker。
- **确定性与自主性的三派。** 确定性图编排（LangGraph、Microsoft Conductor 一类 DAG）：可审计、可重放、路由不费额外 token，但编码这种高探索工作很难预先枚举所有分支。混合编排（他称为目前编码编排器的甜区，举 Orca 的 DAG 调度和 T3 Code 的 workflows）：外层用确定性状态机锁死计划→实现→测试→独立审查→合并这类硬关卡，关卡内部交给原生 harness 自由发挥。高自主软引导（提示词和 Skill，如 Claude Code 的 Agent Teams、Paseo 里的协作 Skill）：上限高、改流程便宜，下限更依赖模型是否听指令。指导原则：依赖关系、质量关卡和成本上限交给确定性代码，执行自由度留给模型。
- **外层沙箱。** 只靠各家原生沙箱不够：成熟度参差，弱的那一环会把安全门拆掉；单 Agent 沙箱挡的是破坏宿主机，看不见跨 harness 的共享缓存和本地资源；不同角色也不该同一权限（实现者要读写，审查者只需只读）。所以要在项目级加一层统一外壳：密钥放在外层或代理里按策略注入；按角色决定挂载目录、IO 和工具；把各 harness 冒上来的权限请求（包括 ACP 回调）收到编排器自己的统一批准界面。

文章收尾写：若要自己做一层轻量编排，不必第一天就把每个模块做重；先把 ACP 驱动等核心件做起来。这一点和宝玉「先做 ACP、worktree 和流程关卡，沙箱后加」的读后感一致。
