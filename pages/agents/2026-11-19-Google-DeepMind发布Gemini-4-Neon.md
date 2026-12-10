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

- 本批日报：[research-daily-2026-11-19.md](../../briefs/daily/2026-11-19-research.md)
- 家族对照：[2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md](2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md)、[2026-11-13-Google发布Gemini-4-Hydrogen.md](2026-11-13-Google发布Gemini-4-Hydrogen.md)

## 更新 2026-11-20：宝玉对照独立评测的长帖，以及「是不是在替代 Argon」的跟帖

- Source: [@dotey 长帖](https://x.com/dotey/status/2123214459703267673)（2026-11-19 08:39 北京时间）引用 [@sundarpichai](https://x.com/sundarpichai/status/2123167780988125621)（2026-11-18 21:33 UTC）；跟帖 [@weberzzzzz「Argon下线了」](https://x.com/weberzzzzz/status/2123232139768643751)，[宝玉：「看来就是替代 Argon 的」](https://x.com/dotey/status/2123236039187894735)（2026-11-19 10:04 北京时间）
- 本批另打开：[Artificial Analysis · Gemini 4 Neon](https://artificialanalysis.ai/models/gemini-4-neon)、[Neon vs Carbon 对照页](https://artificialanalysis.ai/models/comparisons/gemini-4-neon-vs-gemini-4-carbon)、[Neon vs Argon 对照页](https://artificialanalysis.ai/models/comparisons/gemini-4-neon-vs-gemini-4-argon)
- Captured: 2026-11-20 08:30 北京时间 @dotey 早批（该长帖发在前一批次启动当口，前一批未收入）
- Confidence: API 价（输入 $3 / 缓存 $0.15 / 输出 $15）、100 万上下文、Pro/Ultra 可在 Gemini 应用中选用、官方表格里 AutomationBench 56.3%、Terminal-Bench 4.1 上 Opus 5.5 略高（65.8% 对 65.2%）、FrontierCode 2.0（47.3% 对 46.2%）、Chartography 上 GPT-6.2 Sol 略高（75.1% 对 73.5%），与前一批已打开的官方博客及本批检索到的 model card 一致。Artificial Analysis Intelligence Index 上 Neon（xhigh）**61**、Carbon（high）**60**、Argon（high）**50**，以及 Neon xhigh 每题 **$6.44** / **21.5 分钟** / 约 **110** tok/s、Carbon high 按 $4/$20 计价每题 **$7.76** / **37.5 分钟** / 约 **55** tok/s，已与本批打开的 AA 页面核对。宝玉写 Carbon「约 36 分钟」「约 57 tok/s」，与当前页面的 37.5 分钟、55 tok/s 属同一数据源的四舍五入或当时快照差异，下面以本批打开的页面为准。宝玉写的「总排名第三，只排在 GPT-6.2 Astra 和 Claude Fable 5.2 之后」沿用的是发布时谷歌/他的口径；本批打开的 Neon 型号页在 Intelligence 栏写的是 **#6 / 95**，且页面说明该栏是在同类（同价格带等）里比较，本批未能在 AA 上打开一张完整的全站总榜，排名会随新模型加入而变，不要把「第三」当成已再次核对的实时总榜。编程智能体指数（Neon + Antigravity 59，Fable 5.2 / Opus 5.5 配 Claude Code 均为 58；每任务 $6.86 / $15.47 / $12.61）以及 AA-Briefcase「呈现质量」Neon 1771、Sonnet 5.5 1726，本批未在已打开的 AA 页上找到同一口径的数字（对照页上的 AA-Briefcase v1.1 总分是 Neon xhigh **1699**、Carbon high **1611**），仍视为宝玉转述。Hydrogen 综合指数 54、Neon 默认输出上限 6.5 万 token、旗舰默认 12.8 万等规格对照，本批未打开 Hydrogen 页或 OpenAI/Anthropic 型号页复核。

### 家族位置：中间档，和 Argon 的定位重叠

宝玉写，Gemini 4 七周内出了 Argon（9 月 30 日）、Carbon（11 月 10 日对所有人开放）、Hydrogen（11 月 12 日）和 Neon。谷歌这次家族对比图只列 Carbon（最强、最难最长的项目）、Neon（中间）、Hydrogen（最快最便宜，免费用户可用），图里没有 Argon；他也写谷歌没宣布 Argon 下线，开发者当时仍能走 API，而且 11 月 10 日介绍 Carbon 时还说 Argon「仍是大多数软件开发和知识工作的理想选择」，这和 Neon 现在的定位基本重合。

跟帖有人说「Argon下线了…………」，宝玉回「看来就是替代 Argon 的」。这是评论者的观察加上他的推断，不是谷歌公告。长帖本身仍写当时 API 可调用 Argon。是否下线，以谷歌后续官方说明为准。

### 已与 AA 对上的性价比对照

在 Artificial Analysis Intelligence Index 上，Neon xhigh 61 分，Carbon high 60 分，几乎持平，但更便宜、更快：Neon xhigh 每题 $6.44、约 21.5 分钟、输出约 110 tok/s；Carbon high 按 $4 / $20 的正常价算是每题 $7.76、约 37.5 分钟、输出约 55 tok/s。宝玉的解释仍然成立：Neon 并不是靠少吐 token 省钱（他写 xhigh 其实多用了约 15% 的输出 token），而是单价更低、输出更快。Neon 默认 high 档在对照页上同样是 60 分，每题 $3.74，不到 Carbon high 的一半。Argon high 综合指数 50，输出约 66 tok/s；价格上 Argon 与 Carbon 同为优惠期 $2/$10、11 月 30 日后恢复 $4/$20，到期后 Neon 的 $3/$15 比它们便宜 25%。这些价格档与前一批官方笔记一致。

相对旗舰，宝玉写 GPT-6.2 Astra 与 Claude Fable 5.2 均为输入 $8、输出 $40，Neon 是它们的 37.5%；下一档 Claude Opus 5.5 为 $4/$20，GPT-6.2 Sol 为 $2/$10。本批未再次打开这两家官方价目页。

### 为何值得记

前一批笔记主要记录官方公告和官方表格。这条长帖把 Neon 放进 AA 的每题费用与耗时坐标系里，并指出它和 Argon 的产品定位可能重叠——后者仍是推断。独立榜的名次会变，费用和速度数字应以 AA 当时页面为准。
