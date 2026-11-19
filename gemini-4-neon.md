# Google DeepMind 发布 Gemini 4 Neon

- Source: [Introducing Gemini 4 Neon](https://deepmind.google/blog/introducing-gemini-4-neon/)（2026-11-18，Koray Kavukcuoglu）；同文亦见于 [blog.google 镜像](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)（已打开，正文一致）
- 文末指向的 Gemini 4 Neon model card 本批未打开。
- Captured: 2026-11-19 每日科研简报
- Confidence: 价格、可用性与文中点名的基准分数已与官方博客正文核对。这些数字均为 Google 公告所报，本批未打开 Artificial Analysis、Vals、Agent Arena 等第三方榜单原文，也未打开 PDF model card。

## 一句话

Gemini 4 Neon 被定位成 Gemini 4 家族里「深度与效率」的中间档：Carbon 负责最难的长程任务，Hydrogen 负责日常快速执行，Neon 面向复杂但高频的软件工程、知识工作与科学工作流，并强调可在 Antigravity 里做编排器、调度并行的 Hydrogen 子 Agent。

## 价格与可用性

- API 报价：每百万 token 输入 **$3**、缓存输入 **$0.15**（官方称 95% 折扣）、输出 **$15**；上下文窗口 **100 万** token。
- 思考档位：官方写有四档，默认 **high**；**xhigh** 用于更难的工程/分析/科学工作，并称该档智能分数最高。默认 high 档自称每任务费用比 Carbon 低 **32%**；在 Vals 与 Agent Arena 的 high 档自称处于 Pareto 前沿，每任务费用比顶尖竞品大约低 **50%–80%**；xhigh 自称仍比竞品最高档便宜 **36%+**。
- 即日起分批推出：Gemini API 付费层（Google AI Studio、Android Studio）；Gemini for business（API 或模型下拉）；付费 Google AI Pro / Ultra 可在 Google Antigravity 使用，Pro / Ultra 也可在 Gemini 应用中选择；网络安全侧的「Neon for cyber」将在随后几天向 Fairwind 合格防御方开放。

## 官方给出的能力数字

下列分数全部摘自公告正文，未在本批独立复核：

- Artificial Analysis Intelligence Index：xhigh 档 **61 分**，总榜第 3，官称紧随更大、更慢的模型。
- Vals Index：第 2，**70.9%**；并称 Legal Research Bench 与 Tax Agent Bench 第 1。
- Agent Arena Index：全球第 2，**1336 分**，覆盖 4200+ 真实 Agent 会话；steerability（中途接受用户纠正）第 2。
- Agents' Last Exam v1.1：**75.8%**，称与领先模型相当。
- Chartography：**73.5%**。
- Zapier AutomationBench：**56.3%**（自称第 1）；Andon Labs Vending-Bench 2：**$16,843**（自称第 1）。
- 科学/数学：Terminal-Bench Science **70.5%**、RiemannBench **84.0%**、HLE-Diamond **71.3%**（自称同类最好）。
- 编程：Artificial Analysis Coding Agent Index **58.6**（自称第 1）；Terminal-Bench 4.1 **65.2%**；FrontierCode 2.0 默认 high **46.2%**。SWE-sweep：mini-SWE harness **12.8%**，在 Google Antigravity 升至 **39.0%**（官方称为 state-of-the-art，并用来说明 harness 的作用）。

工程叙述还包括：减少重复读文件、在长会话里做 context compaction，以及可在 Antigravity 中用 `/swarm` 指挥子 Agent。公告中的演示（Blender MCP 实验台、Mont Blanc 滑雪模拟、图转 10 万格表格等）本批未核验产物本身。

## 安全与「Neon for cyber」

- 官方称保持与 Carbon 相当的严重误用与提示注入防护，同时减少对合法任务的拒答：Terminal-Bench 4.0 拒答 **1.98%**，Terminal-Bench-Science **0%**。
- 内部编码使用中，思维链与动作的错位监控告警率低于 Carbon 的已有低基线，并称同一监控已部署到外部表面。
- Terminal-Bench 4.0 作弊率与 Carbon 同为 **0.0%**；公司自有 coding cheating 评测上走捷径 **2.45%**（称是 Gemini 4 各模型中最低）；agentic safety suite 错位动作率 **0.09%**；agent honesty 通过率 **99.2%**。在 agentic behavior 评测上，相对 Carbon 再把 under-service 降低 **43%–56%**、overreach 降低 **15%–35%**（随 effort 档变化）。
- Gray Swan IPI：官方称在最高思考档并开启实时防护时，该基准上攻击成功率为 **0.0%**，与其他 Gemini 模型持平。
- Neon for cyber：AutoBaxBench 困难档 **76%**（自称 SOTA，且各难度都比 Carbon 更安全）；WebExploitBench v1.2 **51.26%**（自称 SOTA，费用约一半）；SEC-bench Pro **90.5%**（自称 SOTA，每题费用约一半）；ExploitGym 称达到前沿水平且 token 约为 Carbon 的一半；Collinear CWE-bench v2 **70.7%**，相对 Carbon 提升 **3.4** 个百分点。

## 相关归档

- 本批日报：[research-daily-2026-11-19.md](research-daily-2026-11-19.md)
- 家族对照：[gemini-4-carbon-release.md](gemini-4-carbon-release.md)、[gemini-4-hydrogen-release.md](gemini-4-hydrogen-release.md)
