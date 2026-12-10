# DeepSeek Harness「Super-agent」架构：Router/Worker 两层 + 事件驱动

- 原文（英文官方版）：[DeepSeekHarness 帖](https://x.com/DeepSeekHarness/status/2116857257245987236)，2026-11-01 19:37 北京时间；中文原版先发，英文为机翻
- 转发链：[@tianyi（Tianyi Cui）](https://x.com/tianyi/status/2116859582639403080) 宣布英文版并招 Agent 产品经理/设计师 → [@dotey RT](https://x.com/dotey/status/2116945018569232541)
- 原型代码：[deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)（MIT，2026-10-31 建仓，2026-11-02 查询时约 7.4k★；声明仅为验证思路的原型，非官方产品）
- 全文存档：clippings/2026-11-02-DeepSeek-Harness「Super-agent」架构.article.md
- 作者：Yujia Qiao 实现并执笔，DeepSeek Harness 团队

## 核心论点
单任务已受模型能力限制越来越少，多任务受**人的注意力**限制（人通常只能同时盯 3–5 个活跃 session）。解法是让 agent 脱离"单个手动驱动的 session"，成为跨 session 持续存在、并行处理多任务的实体，即 Super-agent。四个特征：**Continuous**（IM/GitHub 等多入口感觉是同一个 agent）、**Productive**（并行、可在前一任务没完时接新指令）、**Proactive**（监听环境事件，值得做才做，否则安静）、**Persistent**（常驻在线、自动从异常恢复）。

## 五个模块
1. **两层架构**：长寿命 **Router 层**只负责与人交互和派单（可以不给 Bash），是全局序列点/记忆；**Worker 层**每任务一个隔离上下文 session，用最强模型，不直接对人说话，只向 Router 汇报。Router 用较轻模型即可。Router 在一次推理期间积压的事件会合并进下一轮（batching），Prefill 并行，所以积压越多摊销越低。
2. **事件驱动 Trigger**：群聊、邮件、日历、code review、CI 结果都是 Trigger。
   - 过滤：Fast Path 代码规则（来源、群、白名单；每源可设"只响应明确请求/候选/忽略"）+ Slow Path LLM 语义策略（可用 prompt 随时增删策略）。
   - 路由：同一 PR/IM 话题/邮件链 = Thread；Worker **订阅** Thread 后，后续事件由代码直通（pass-through），Router 只处理无订阅者的新事件。订阅多对多，多个 Worker 订阅同一 Thread 可自行发现冲突。
   - 上下文：把窗口当缓存，**Inline & Spill**（先给 ID+摘要，按局部性内联邻近内容，超长截断留指针）；对象间以 ID 成引用图，Router 可逐跳回溯旧任务，叫 **Chain of Recall**。
   - **投机执行**：后台先做（如收到会议邀约先查冲突写草稿；群里报 bug 先静默复现修复，确认有简单修复才发声，否则全程安静）。
3. **全双工多通道**：耗时工具改为异步 start()/stop()，结果作为新事件回到 session（DeepSeek Harness 已实现但默认未开）；IM 回复硬上限 100 词，GitHub/邮件则结构化详写。
4. **计算/状态/环境分离**：Agent Loop 放无状态云容器，session 状态进数据库；执行环境留在原地，端上只跑轻量 daemon，支持 BYOM（自带机器），设备重新上线时自动续跑。与 Anthropic "Decoupling the brain from the hands"（managed agents）思路相同，差别在优先接个人电脑。
5. **Watchdog**：独立于主系统、由定时消息驱动的 agent session，既查基础设施故障，也用模型判断 Worker 是否在原地打转/偏题；维护者可用自然语言问它、让它在线调 prompt 和触发规则。

## 初步实验（合成负载，作者自称仅供参考）
约 300 条消息/轮（约 20 条真工作请求），每设计跑 5 次：

| 设计 | 完成时间 p50/p95（分钟） | cache-read tokens/轮 |
| --- | --- | --- |
| Super-agent | 12.4 / 15.7 | 23.2M |
| 去掉 pass-through | 12.6 / 15.5 | 31.8M |
| 单 session + subagent，中性 prompt | 20.4 / 29.5 | 6.1M |
| 单 session + subagent，鼓励委派 prompt | 13.8 / 29.0 | 10.8M |

- 中性 prompt 下 5 次都没调 subagent；鼓励委派时 5 次中 4 次委派，剩下 1 次自己干造成长尾。结论：是否委派不该靠 prompt 和模型临场判断，而应由架构保证。
- 去掉 pass-through：时间几乎不变，但 Router 决策多约 30%，token 多约 37%。
- Router 压测：需决策的 Trigger 从约 1 增到 40 条/分钟，平均 batch 1.0→2.8，单请求 2.5s→3.9s，每决策摊销 6.4s→1.6s。

## 开放问题
Router 何时/如何分片、Worker 间是否直连；长期记忆是数月尺度的瓶颈；无 session 后产品如何呈现任务（聊天窗口居中是路径依赖）；按"共享哪些上下文"来划分实例、实例间 A2A；安全：云端 Loop 吃外部事件 + 端上有私有代码和凭证，一次注入可接管所有端点，需"用凭证但看不到凭证"。

## 为何值得记
这是对"常驻、事件驱动的个人/团队 agent"最系统的公开架构文之一，且与 Grok Bot 这类 bot 的形态（routine/listener 触发、子 agent 执行、人只做签字）高度同构；表格里的委派数据可直接用来论证"主 session 不干活"的设计。可与 2026-10-28-Agent使用实践清单.md（人只能并行 3–4 窗）、2026-10-28-多Loop-Agent-Manager：从IC到「管一堆Agent」.md、2026-10-30-Mainplane用上下文检索替代Compaction.md 对照。

## 另见
2026-11-08 官方插件生态长文与「Agent 时代操作系统」表态：`2026-11-09-DeepSeek-Harness想当Agent时代的操作系统.md`
