# LofiSu：一份 Anthropic Agent Infra 阅读路线（Always-on 到生产级 Runtime）

- Source: 宝玉转发 LofiSu（@SuSu698822）整理帖 [SuSu698822/2127792615206846971](https://x.com/SuSu698822/status/2127792615206846971)（2026-12-01 23:51 北京时间），转发于 [dotey/2127862361080135937](https://x.com/dotey/status/2127862361080135937)。作者说是在改 LofiBot 和 Bridge Anything 时重读 Engineering Blog、Research 和 Claude Cookbook 后整理的。
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批
- Confidence: 这是一份阅读路线和概念辨析，不是新论文。帖内部分 t.co 在展开时落到了 anthropic.com/engineering 首页（同一短链被复用），因此「The components of agent memory」「Writing effective tools」等篇名对应的准确 URL，有的要以篇名为准另找，不能只信该条实体里的重复链接。本批没有逐篇打开这些官方文章。

## 一句话

把 Anthropic 公开的 Agent 基础设施材料按六组串起来：长期运行的 Runtime、上下文工程、记忆、多 Agent、Tool / Skill、以及评测与安全；重点不是再收集链接，而是分清这些机制各自解决什么问题。

## 六组问题

1. Agent Runtime：长期运行不是让进程一直挂着，而是靠事件触发、状态持久化和任务恢复，在多次 Run 之间把工作做完。建议把 Building Always-On Agents、Effective harnesses for long-running agents、Harness design for long-running application development、Scaling Managed Agents 放在一起看。作者归纳 Runtime 需要 Event Inbox、Scheduler、Memory、Checkpoint、Session、Harness 和 Sandbox。
2. Context Engineering：Compaction 压缩当前上下文，Tool-result Clearing 清掉不再需要的工具结果，Memory 负责跨 Session 保存——不能用一个 Memory Store 全部替代。MCP 工具变多之后，动态发现工具、减少工具定义占用的 token，也是上下文工程的一部分。
3. Agent Memory：长期记忆的麻烦在于信息如何形成、合并、纠错和更新（Formation、Consolidation、Correction、Dreaming）。另外值得看 Contextual Retrieval：给 chunk 补上下文，再结合 Embedding、BM25 和 Reranking。
4. Multi-Agent：Anthropic 的 Multi-Agent Research System 是 Orchestrator-Workers，主 Agent 拆任务、子 Agent 并行、最后汇总。并行不等于一定更快，拆分、上下文隔离、通信、聚合和错误处理都有额外成本。作者特别提醒：这套经验不是通用 A2A 协议；真要做分布式 Agent，还要解决消息协议、Mailbox、身份认证、状态同步和可靠投递。
5. Tool 与 Skill：Tool 提供具体执行能力，Skill 封装完成某类任务所需的流程、知识和资源。生态变大之后，Tool Registry、Dynamic Discovery、Progressive Disclosure 和 Programmatic Tool Calling 会更重要。
6. Evaluation 与 Security：评测不能只看最终答案，还要看执行轨迹、工具选择、任务状态，以及中断后能否恢复。安全不能只靠 Prompt 里的规则，要落到 Permission、Sandbox、Trust Boundary 和 Policy Enforcement。

## 为何值得记

这比一份书单更有用的地方，是把容易混在一起的词分开了：Always-on、Compaction、Memory、Skill、多 Agent 研究系统。可与 2026-12-02-实验室「记忆」两条路线：工程层持久化，与模型RL原生记忆.md、2026-12-02-宝玉：多Agent编排器可以看成四层楼.md、2026-11-15-Anthropic收件箱、定时器、记忆、权限、发件箱.md、2026-11-08-Anthropic拆解智能体记忆：边干边记+-「做梦」（dreaming.md 交叉看。

## 关键词

Anthropic, Agent Runtime, Always-on, context engineering, compaction, memory, skills, evals, LofiSu
