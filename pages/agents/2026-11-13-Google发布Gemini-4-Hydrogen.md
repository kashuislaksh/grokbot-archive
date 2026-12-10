# Google 发布 Gemini 4 Hydrogen：对标同档主力模型的快省执行层，免费 API 层就能用

- Source: [@dotey 长帖](https://x.com/dotey/status/2120945309714919886)（2026-11-13 02:22 北京时间）引用 [@sundarpichai](https://x.com/sundarpichai/status/2120940236805169182)
- 官方博客：[Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)（2026-11-12，Koray Kavukcuoglu）
- 开发者文档：[What's new in Gemini 4 Hydrogen](https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen)
- 价格页：[Gemini Developer API pricing](https://aistudio.google.com/docs/pricing)
- Gemini App 帮助中心：[About Gemini models](https://support.google.com/gemini/answer/18648722)
- 对照：[2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md](2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md)
- 宝玉另列、本批未打开正文：[Business Insider 内测报道](https://www.businessinsider.com/google-hydrogen-test-new-gemini-4-flash-model-ai-2026-11)（Hugh Langley，2026-11-11）；[Artificial Analysis 综合指数](https://artificialanalysis.ai/)
- Captured: 2026-11-13 08:30 SGT @dotey 早批
- Confidence: 定位、价格、谁能用、思考档、与 3.8 Flash 的官方对比（2.5 倍速度、Terminal-Bench 4.1 从 18.2% 到 57%、编造内容少五倍以上），以及 Antigravity Orchestrator 的 24% / 19%，已与官方博客、开发者文档、价格页和 Gemini App 帮助中心核对。与 Sonnet 5.5、GPT-6.1 Terra 的逐项评测分数和对方标价，来自宝玉转述的 Google 对比图，本批未能从博客正文（多处是图）里逐项核到；Artificial Analysis 官网分数本批未打开核对。

## 一句话

Google 于 2026 年 11 月 12 日发布 Gemini 4 Hydrogen（模型名 `gemini-4-hydrogen`）。它是 Gemini 4 系列里主打快和省的一档，接替 Gemini 3.8 Flash，面向日常写代码和跑 agent，也可以给 Carbon 打下手。Gemini App 的 Plus / Pro / Ultra 用户可在模型菜单里手动选；免费用户只能靠「自动选择模型」被路由到它。开发者在 AI Studio 和 Gemini API 的**免费层就能用**（按频率限量），这一点和 Argon、Carbon 不同。

## 在系列里怎么分工

官方把三个 Gemini 4 模型写成同一套 100 万 Token 统一上下文、长解码架构上的分工：

- **Carbon**：最强，留给最难、最长的任务
- **Argon**：处理大多数复杂任务，比 Carbon 省 Token
- **Hydrogen**：负责日常写代码、跑 agent，或在多模型工作流里当执行层

宝玉还写到：Google 公布的 Artificial Analysis 综合指数里，Hydrogen 默认档 51 分，略高于 Argon 的 50 分，开到最高档 54 分；Carbon 在该官网是 60 分。官方博客正文确认了 Hydrogen 默认 high 档 51、高于 Argon 的 50，xhigh 档到 54。Carbon 的 60 分来自既有笔记和宝玉转述，本批未打开 Artificial Analysis 官网复核。宝玉提醒：他写这篇时，该官网已经列出 Hydrogen，但还没有它的分数；Sonnet 5.5 最高档 54.5、Terra 51.3 可以在官网核对——这两项本批也未打开官网核对。

一天前 Business Insider 报道 Google 员工在内部开发平台 Jetski 上测试代号 Hydrogen 的模型。和 Carbon 一样，内部代号直接成了正式名。本批未打开这篇报道正文，以上按宝玉转述。

## 价格和引入期

付费 API 单价（每百万 Token 输入 / 输出）已与价格页、开发者文档核对：**$1.50 / $7.50**，整个 100 万 Token 上下文窗口统一定价，没有引入期优惠。隐式缓存输入为 **$0.075**（95% 折扣），不支持显式缓存。思考 Token 计入输出。免费层免费但限频率，且免费层内容会用来改进产品，付费层不会。

对比（价格页已核）：Argon、Carbon 的引入价 $2 / $10 到 **2026 年 11 月 30 日**，12 月 1 日起涨到 $4 / $20，到时 Hydrogen 的单价不到它们的四成。Gemini 3.8 Flash 现在的优惠价 **$0.75 / $3.75 到 2026 年 12 月 31 日**，2027 年 1 月 1 日起涨到 $1.50 / $7.50。因此今天从 3.8 Flash 换到 Hydrogen，单价会先翻倍，明年 1 月起两者持平。

宝玉写批量和 Flex 档再打五折。价格页在付费层总述里写了 Batch API「五折」；本批未在价格页正文里核到单独的 Flex 档表述，以控制台和价格页更新为准。

宝玉还列出同档对比标价：Claude Sonnet 5.5 为 $2 / $10，GPT-6.1 Terra 为 $1 / $5，即 Hydrogen 是 Sonnet 5.5 的四分之三、比 Terra 贵一半。这两家标价本批未打开对方价格页核对。

## 谁能用

- **Gemini App**：帮助中心确认，Google AI Plus、Pro、Ultra 可在模型菜单里手动选 Hydrogen；没有付费计划的用户不能手动选，只能打开「自动选择模型」，需要多想一点的问题系统可能交给 Hydrogen，大多数问题仍用 Flash-Lite。关掉自动选择，全部用 Flash-Lite。宝玉写 Plus 为每月 $4.99，本批打开的帮助中心页没有列出美元价格，以订阅页为准。
- **Google 搜索**：官方博客写明所有用户都能用到 Hydrogen。
- **Antigravity**：官方博客写给付费的 Pro 和 Ultra 用户。开发者文档还写，Antigravity 的 Managed Agents 现在默认用 `gemini-4-hydrogen`。
- **开发者**：AI Studio 和 Gemini API 的免费层就有 Hydrogen；Argon 和 Carbon 都不在免费层。

帮助中心给消费端列的思考档是 Low / Medium / High，没有写 xhigh；并写若不另选思考档，应用里默认是 Low。API / 开发者文档则是 `low`、`medium`、`high`（默认）、以及新增的 `xhigh`。消费端和 API 的默认档不一致，不要混用。

## 能力：官方数字和宝玉转述的对比图

官方博客相对 3.8 Flash 的说法，已核对：Hydrogen 完成任务快 **2.5 倍**（官方写的是默认 high 档）；Terminal-Bench 4.1 从 **18.2%** 提到 **57%**（博客同时出现 4.0 和 4.1 两个名字，4.1 的这一对数字在博客正文里）；编造内容少了五倍以上（官方英文是 “cutting fabricated claims by more than 5x”，与宝玉写的「少了八成以上」一致）；读文件、搜索这类操作能一次并行发出好几个。上下文 **100 万 Token**，输入、思考和输出共用；输出可超过 64K、最长到 100 万（需后台执行或客户端续写）。

Google 建议把 Hydrogen 和 Carbon 搭配用：Carbon 做规划、啃难题，改代码、跑测试交给 Hydrogen。Antigravity 新加了 Orchestrator，在同一个会话里自动在两个模型间切换。官方测的结果是，成功率接近全程用 Carbon，额度少用 **24%**，速度快 **19%**。开发者文档写：Carbon / Argon 默认思考档是 medium、最高 high；Hydrogen 默认 high，并多一档 xhigh。非流式单跳输出，Hydrogen 可达 65,536 Token，Carbon / Argon 的 REST 非流式单跳是 32,768。

以下同档对比来自宝玉转述的 Google 公布评测图，本批未能从博客纯文本里逐项核到，当作 Google 自报，不要直接当第三方复现：

- 10 项评测里 Hydrogen 7 项第一。差距最大的是 SWE-sweep（找到并修好 bug、又不弄坏原有代码）：Hydrogen 13.5%，Sonnet 5.5 3.1%，Terra 5.8%。Sonnet 5.5 赢了另外 3 项：Terminal-Bench 4.1（63.9% 对 57.0%）、OSWorld（83.9% 对 77.6%）和科学任务。
- 算上每个任务的花费、三家都开到最高档时：Hydrogen 54 分、每任务约 $3；Sonnet 5.5 也是约 54 分、每任务约 $10；Terra 51 分、每任务不到 $1。拿同样的 51 分比，Terra 比 Hydrogen 默认档便宜一半，但 Hydrogen 只用了 Terra 不到一半的时间。

官方博客另有一批未出现在宝玉对照表里的自报分数，供检索：Agent Arena 第 5；HLE-Diamond 58.8%（同档领先）；Vals Tax Agent Bench 52.3%（总榜第 1）；Vals Legal Research Bench 55.8%（并列第 1）；MKA 53.4%；Agents’ Last Exam v1.1 71.6%。这些本批未做第三方核对。

## 11 月 13–14 日后续（@dotey 11-14 早批）

Google 官方账号 11 月 13 日发了一段演示：在 Google Antigravity 里用 Hydrogen 写代码，让 Google Sheets 的成千上万个单元格画出并逐帧重算海岸列车、云和落叶。宝玉引用这条时拿它和 Anthropic 同一时期的 Claude Sheets 对照——一边让 Agent 更好地操作表格，一边用表格画画——并顺口提到「微软的 Office 365 还在当机中」。演示视频本批没有观看，只根据官方推文整理。Office 365 是否有过真实故障，本批没有核对官方状态页。

11 月 14 日 07:13，Antigravity 相关负责人 Varun Mohan（@_mohansolo，简介写 building @antigravity @GoogleDeepMind）发帖：为纪念一周高强度发版，重置所有人在 Antigravity 上的 Gemini 额度。宝玉 07:17 引用并写「Antigravity 也重置了」。这是产品侧的额度重置声明，不是 API 价目变更。

## 为何值得记

Gemini 4 三个模型的分工已经齐了：Carbon / Argon 仍是贵的推理层，Hydrogen 把「快省执行层」放到免费 API 层和搜索里。对日常写代码和跑 agent，它是 3.8 Flash 的官方升级路径；和 Carbon 搭配、用 Orchestrator 自动切换，是 Google 这轮明确推销的用法。消费端默认思考档和 API 不一致，换模型时要注意。发布次日已有官方 Sheets 演示，以及 Antigravity 全员额度重置。

## 关键词

Gemini 4 Hydrogen, gemini-4-hydrogen, Gemini 4 Carbon, Gemini 4 Argon, 3.8 Flash, Orchestrator, Antigravity, Artificial Analysis, SWE-sweep
