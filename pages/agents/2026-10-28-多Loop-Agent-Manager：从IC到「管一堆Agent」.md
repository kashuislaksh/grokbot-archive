# 多 Loop / Agent Manager：从 IC 到「管一堆 Agent」

- Source: [@dotey](https://x.com/dotey)
  - 主帖 ([status/2115162837844889943](https://x.com/dotey/status/2115162837844889943))，引用质疑帖 [@YanyuRensheng](https://x.com/YanyuRensheng/status/2114889715723948077)
  - 跟帖 KPI ([status/2115175958768488768](https://x.com/dotey/status/2115175958768488768))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-28（约 03:24 / 04:17 SGT）
- Confidence: 作者实践观点，非产品公告

## 一句话

宝玉认为多 loop、多 Agent 自执行自验证会成趋势：人从 IC 变成 Manager of Agents——拆任务、对齐、验收、合并、背锅；注意力稀缺 + Agent 异步耗时 → 必须并行开多个任务。好的 Agent 管理者应用知识库 / Skill / 优化 AGENTS.md 当「培养 Agent」的 KPI。

## 为何是趋势

- 日常交给 Agent 的任务常半小时甚至更久；单线程干等低效。
- 应同时开多个任务：人持续分派与验证结果。
- 「就算要摸鱼老板也不让闲」——最终每人被迫多 loop；现在还不需要则珍惜摸鱼窗口。

## 对质疑的回应（摘要）

1. Agent 已有纠错能力，配好工具可做大量验证（含视频剪辑抽帧多模态分析）。
2. 有验收标准与检验工具即可不知疲倦自我修正。
3. 与预期不一致无法避免 → 人工介入调整；好 Manager 不会等到 deadline 才看进度——前期 Plan/文档/原型对齐，中间设小里程碑。
4. Agent 犯错成本低（小时级 vs 人周级），多数只需小改而非推倒重来；频繁介入、耗注意力会是常态——这是当 Manager 的代价。

## 跟帖：Agent 管理者的「培养」指标

> 管理人的经理在执行/交付/建设团队之外还有「培养人」；管理 agent 的经理有没有相应评价指标？

答：好的 Agent 管理者应沉淀知识库和 Skill，优化 **AGENTS.md**，从而大幅提升 Agent 理解项目、执行特定任务的效率。

## 本地归档备注

- 关键词：multi-loop, Agent Manager, IC, AGENTS.md, Skill, 验收, 异步
- 相关：`2026-11-11-Manus-AI-Native组织改造要点（@dotey提炼）.md`（组织侧并发 Session）

## 更新 2026-10-28：Stephan 多 Agent 管理经验（宝玉转发）

- Source: [@dotey](https://x.com/dotey/status/2115275551208284204) RT [@Stephan_Talk](https://x.com/Stephan_Talk/status/2115275382303953140)（引用宝玉多 loop 主帖）
- **粒度**：别切太细（几分钟级会晕）；任务偏**小时级**最舒服；设计阶段多花时间对齐文档再放跑；单任务勿拖到天级（易跑歪，曾有几天任务最终全回滚）。
- **验收**：绿测用例≠质量；要从设计出发做端到端验证。推荐 pstack 元 skill：`/create-verification-skill`、`/create-formal-verification-skill`（及对应维护元 skill）。
- **节奏**：异步通知 → 做完当前检查点再切；勿一有完成就切。窗口极限约 **3–4**。


## 更新 2026-11-15：主会话协调器 + 可点开的任务

- Source: [@dotey 主帖](https://x.com/dotey/status/2121434782433190063) 及后续跟帖，详见 `2026-11-15-宝玉：只盯主会话或自己管一堆Session都不够，理想是协调器+可点开的任务.md`
- 和本篇「人变成 Manager of Agents、必须并行、不能等到 deadline 才看」是同一条线上的产品问题：只有主会话时细节不可见，自己管一堆 Session 又太累。他现在给出的形态是——人盯主对话，协调器分诊任务，任务可点开干预；主会话里还要沉淀任务和成果；对普通任务更倾向 Bot 而不是先建 Project 再开 Session。他也明确说，对 Agent 还不能当甩手掌柜，必要的 micromanagement 少不了。
