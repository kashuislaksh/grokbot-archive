# Agent 全自动 Loop 与人在回路取舍：宝玉复盘 yetone 工作流

- **Source**:
  - `@dotey` 复盘帖：[2138343685464948914](https://x.com/dotey/status/2138343685464948914)
  - `@dotey` 补充回复：[2138376267682484691](https://x.com/dotey/status/2138376267682484691)（回复 `@jesse_z11` [2138375698515660846](https://x.com/jesse_z11/status/2138375698515660846)）
  - `@yihong0618` 引发讨论帖：[2138267839509549186](https://x.com/yihong0618/status/2138267839509549186)
  - `@yetone` 原始工作流帖（2026-10-13）：[2109855710444237018](https://x.com/yetone/status/2109855710444237018)
- **Captured**: 2026-12-31（北京时间）
- **Evidence**: `x-thread`

## 讨论背景

2026 年 10 月，`@yetone` 分享了极简的高产出工作流：用 Claude Code + 官方 Opus 5.5 并行运行 3 个自动 `loop`，每天晚上抽空处理遗留问题（主要是 UI/UX）。3 个月后，`@yihong0618` 感慨这套公开工作流并未批量催生下一个 yetone 或 xuanwo，「任何时代是否能牛逼还是在人」。

## 宝玉（`@dotey`）的实测复盘：为什么放弃全自动 Loop

`@dotey` 表示自己第一时间试用了 yetone 的工作流并跑了一段时间 `loop`，最终主动放弃、回到 **Human-in-the-loop（人在回路）**：

1. **决策失忆与无脑合 PR**：全自动 loop 产出的 PR 会让人倾向于直接「无脑合并」，时间一长根本不记得合并了什么、当初为什么做某个技术决定，丧失对代码库演进的心智模型。
2. **丧失过程中的思考与灵感**：手工逐条带 Agent 处理 Issue / PR 时，人会同步思考「做了什么、为什么一起做出这个取舍」，而在协作推进过程中往往会自然触发新的想法与产品灵感。
3. **「带孩子」类比**：全部甩给全自动循环就像全部交给保姆带孩子，固然省心，但也失去了与项目一起成长、真正理解系统的机会。

## 与「去人化高产出」是否矛盾？

当 `@jesse_z11` 追问这种慢节奏的人在回路方式，是否与 X 上热捧的「尽量把人从 workflow 中摘除来释放更高产出」相矛盾时，`@dotey` 给出一句分界线总结：

> **「算不上矛盾，一个是怎么做（how），一个为什么做或者不做（why / whether）。」**

## 工程启示

- **适合全自动 Loop 的场景**：边界清晰、可机械验证、只需审计结果的任务（例如同日 `@dotey` 分享的 Codex `/loop` 每日只读监控 Cloudflare 费用）。
- **需要 Human-in-the-loop 的场景**：核心产品架构演进、需要持续保持代码理解与产品直觉的仓库，防止「高吞吐 PR 合并」稀释维护者对系统边界的掌控。
## 2027-01-01 延伸：第三种范式——按 Project 的 Orchestrator Agent（@howie_serious 与 @dotey 讨论）

- **来源**：`@howie_serious` [2138436615391596982](https://x.com/howie_serious/status/2138436615391596982)、`@dotey` 追问 [2138437071111114894](https://x.com/dotey/status/2138437071111114894)、`@howie_serious` 方案回复 [2138659248603283469](https://x.com/howie_serious/status/2138659248603283469)、`@dotey` 总结 [2138690512638906455](https://x.com/dotey/status/2138690512638906455)。
- **人机协作三种范式对比**：
  1. **范式 1（按 Issue / Human-in-the-loop）**：人同时对接多个 Agent 会话，人是协作中心；把控强但容易精力透支（burnout）。
  2. **范式 2（全自动 Loop / Human-out-of-the-loop）**：往全自动狂奔、「大撒把」；易丧失系统理解与决策记忆。
  3. **范式 3（按 Project / Orchestrator Agent）**：把工作单位从 Issue 提升到 Project，协作中心转移给编排 Agent——**Plan & Design 阶段完全 Human-in-the-loop**（人亲手敲定重要细节、产出项目文档与 `project-milestones-issues` 拆解），**Build-Test-Deploy 阶段交给 Orchestrator**，人只与编排主会话交互。
- **落地方式与体感**：
  - `@howie_serious` 采用极简本地方案：在 Claude App 里用 Fable 或 Opus 作为主对话（负责项目管理、Issue 分派与验收），由子对话负责具体执行；从范式 1 切到范式 3 后，原需一周的项目一天即可完成，且明显消除 burnout、重回专注与心流，同时不丧失对复杂系统的理解。
  - **代价**：Token 消耗明显上升，每周额度轻松烧完。
  - `@dotey` 概括该形态：「类似于一个 bot 的会话，一直聊，让它自己分配和归档子会话」。
