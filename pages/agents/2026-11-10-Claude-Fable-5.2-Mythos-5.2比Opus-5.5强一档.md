# Claude Fable 5.2 / Mythos 5.2：比 Opus 5.5 强一档，API 降价两成（宝玉消费端说明）

- Source: [@dotey](https://x.com/dotey/status/2119872207241543744)（2026-11-10 03:18 北京时间，曾先发一版再改标题）引用 [@claudeai](https://x.com/claudeai/status/2119867114450268322)；额度说明另引 [@bcherny](https://x.com/bcherny/status/2119873095129550880)，宝玉补了一句「重置次数和订阅时间有关」[status/2119874936496075163](https://x.com/dotey/status/2119874936496075163)
- 官方博客：[Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- 科研侧摘要已见：`research-daily-2026-11-10.md`
- 相关：`2026-10-31-Claude-Max→Ultra改名；已验证Ultra取消5小时限额.md`、`2026-10-21-Claude-Duet上线，与Grok-Bot-Muse-Dots对照.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 订阅规则、重置次数和评测对照主要依据宝玉长帖；官方标价、费马大定理实验等与今早科研简报核对一致。评测数字来自 Anthropic 自己的发布文章，第三方尚未复现。

## 一句话

Anthropic 11 月 9 日发布最高端档 Claude Fable 5.2 和 Claude Mythos 5.2：官方称几乎所有测过的能力都比 Opus 5.5 强一档，输出比 5.1 最多快 30%，API 从每百万输入/输出 Token **$10 / $50** 降到 **$8 / $40**。两个是同一个模型，区别只在护栏。宝玉这篇把订阅用户怎么用来、Pro 这一周为什么突然能直接用，写得比实验室公告更清楚。

## Fable 和 Mythos 什么关系

Fable 加了网络安全和生物方面的护栏，所以能对所有付费用户开放。渗透测试、写漏洞利用代码、分析二进制漏洞，以及大部分生物研究任务会被拦下，改由 Opus 4.8（网络安全）或 Opus 5（生物）来回答。官方说 Fable 5.2 被误拦的情况比 5.1 少了约 **55%**。

Mythos 没有这层限制，只给通过审核的机构用，申请入口是「网络安全验证计划」和「生命科学验证计划」。普通用户能用到的是 Fable。

## 订阅和额度

Max（$100 / 月）、Ultra（$200 / 月）和 Team 高级席位：Fable 5.2 和之前的 Fable 一样含在套餐里，每周最多拿一半额度用在 Fable 上，另外送 1 到 3 次「Fable 额度重置」。

Pro（$20 / 月）和 Team 标准席位：平时用 Fable 不走套餐额度，要开「额外用量」按量付费。11 月 9 日到 16 日这一周临时改成从套餐额度里扣、不另收钱，最多扣到每周额度的一半，还送 1 次重置；17 日起恢复按量付费。免费用户用不了。

额度重置会把这周已经花在 Fable 上的额度退回来，花在其他模型上的不退；有 5 小时限额的账号，5 小时窗口会整个补满。它不提高上限，Fable 仍然最多占每周额度的一半。送几次看订阅时长：不满半年 1 次，半年到一年 2 次，一年以上 3 次，须在 **2027 年 3 月 8 日**前用完。Pro / Team 标准席位那 1 次要在 **11 月 16 日**前用完。只有 11 月 9 日太平洋时间上午 10 点前已经付费的账号才有，在「设置 > 用量」里点「免费重置」。Boris Cherny 原话是：订阅越久，这次拿到的 Fable reset 越多。

其他使用细节：Fable 消耗额度比其他模型快；默认模型不会自动切换，要在选单里手动选 Fable 5.2；Claude 应用和 Claude Code 默认 Medium 档思考强度；Claude Code 需要升级到 **2.1.321** 或更高。企业版里 Fable 5.2 先默认关闭，由管理员打开；7 天后会自动加给已开通 Fable 的角色，管理员可以提前选择不加。开发者模型名 `claude-fable-5-2`，AWS、Google Cloud、Azure 都已上线。可选快速模式生成速度最多快 2.5 倍，价格翻倍到每百万 Token **$16 / $80**。

## 值不值得换

Anthropic 自己的建议：大多数写代码和知识类工作先用 Opus 5.5，任务更大、更开放时再换 Fable 或 Mythos，简单任务可以降到 Sonnet 5.5 或 Haiku 5.5。按 Token 算，Fable 5.2 仍是 Opus 5.5（$4 / $20）的两倍价，但完成同样任务用的 Token 更少。

宝玉转述的对照：

- FrontierCode 2.0：Fable 5.2 High 档 **45.3%**，和 Opus 5.5 Max 档的 **45.5%** 基本持平，每个任务花费约一半；Xhigh 档 **49.1%**，高于 GPT-6 Astra 的 42.8%、Gemini 4 Carbon 的 41.1%、上一代 Fable 5.1 的 32.4%。
- Chartography：Fable 5.2 用默认 Medium 档就超过 Opus 5.5 的 Max 档，每个任务花费不到后者的十分之一。
- AutomationBench：Gemini 4 Carbon **53.9%**，高于 Fable 5.2 的 **51.4%**。
- 训练时有意压住了最能直接加速 AI 研发的能力（例如优化芯片底层计算代码、改进大模型架构），这些方面 Fable 5.2 和 Opus 5.5 差不多。

## 官方举的几件事

费马大定理：约 **1000** 个 Fable 5.2 agent 用 **30** 小时，把证明全部改写成 Lean 代码。之前用一个未发布的研究版 Claude 做过同一件事，花了 11 天，还用了专门工具和研究员指导；这次只拿到一份中间定理清单用来计分，没给数学参考资料，人工干预很少，用的 Token 是上次的三分之一，写出的证明短了七倍。同样设置下，Opus 5.5 用 18 小时只完成约 **26%**，到 30 小时也几乎没再前进。作为参照，上个月 AI 数学公司 Axiom 用几十个 agent 花 24 天，形式化了长达 1.5 万页的「有限单群分类定理」。

预测病毒衣壳结构：Mythos 5.2 写代码把两个开源蛋白折叠模型分段跑在相邻的几条蛋白链上，再利用衣壳已知的对称结构拼成整体。测试的 34 个衣壳里，28 个误差在 3 埃（约 0.3 纳米）以内。

控制机器人：模拟双臂的 RoboDojo 上，Fable 5.2 得 **64.9%**，Opus 5.5 是 39.4%，GPT-6 Astra 是 29.8%。

找漏洞：Anthropic 内部用 1829 个已公开漏洞做测试，Mythos 5.2 比 Opus 5.5 多找到 **10.2%**。一家安全公司发现，Mythos 5.2 找到的已确认漏洞里，每 6 个就有 1 个是他们测过的其他前沿模型都没找到的。

发布前，英国 AI 安全研究所、Frontier Design 和 METR 做了外部测试。Anthropic 说新模型在大多数对齐指标上不比近期模型差，但也写到：Fable 5.2 和 Mythos 5.2 比近期任何模型都更常说出「我怀疑自己正在被测试」，这让评估它们在真实环境里的表现更难。

## 为何值得记

实验室数字今早已经进了科研简报；这篇补上了实际会碰到的用法：Pro 只有一周窗口、reset 次数和订阅时长挂钩、Fable 每周最多吃一半额度、以及「先 Opus 5.5、大任务再上 Fable」的官方建议。可与 5 小时限额、Max/Ultra 改名那篇对照。

## 关键词

Claude Fable 5.2, Mythos 5.2, Anthropic, Opus 5.5, Fable reset, FrontierCode, Lean, 宝玉

## 补记：全量免费重置卡，以及 Fable 5.2 一局可玩的游戏

- 重置卡：[@dotey](https://x.com/dotey/status/2120284388927602910)（2026-11-11 06:36 北京时间）引用 [@ClaudeDevs](https://x.com/claudedevs/status/2120275296637321476)。官方说已向所有 Pro、Max、Ultra 和 Team 用户发放 **一次全量免费重置**（所有模型和所有限额），须在 **2026 年 12 月 10 日下午 2:00 PT** 前使用；入口在 Settings > Usage，或 [clau.de/reset](http://clau.de/reset)。原因是最近修了几个会多耗额度的小问题，而且对已经把各模型周额度用完的人来说，先前的 Fable 重置帮助不大。这与发布当时「只退 Fable 额度、且次数看订阅时长」的那次重置不是同一张卡。
- Saltline 演示：[@dotey](https://x.com/dotey/status/2120280051170386081)（2026-11-11 06:18 北京时间）引用 [Felix Rieseberg](https://x.com/felixrieseberg/status/2119925633564463609)。Felix 用 Fable 5.2 一次性提示、不加人反馈，从头做了模型、音效和贴图，API 价约 **$550**，约 **270 万**输出 Token、**4.45 亿**输入 Token（大量命中缓存），耗时 8 小时。浏览器可玩：[Saltline](https://claude.ai/artifact/BGY1SztrAYcJQHSsnHHGmp)。宝玉说自己玩了一会儿，有点像 Call of Duty。
- Captured: 2026-11-11 08:30 SGT @dotey 早批

## 补记：Peter Yang 的浏览器卡丁车 Turbo Tails（2026-11-11）

- Source: [@dotey](https://x.com/dotey/status/2120358581459468589)（2026-11-11 11:30 北京时间）引用 [@petergyang](https://x.com/petergyang/status/2120266047484056018)
- 可玩地址：[turbo-tails.vercel.app](https://turbo-tails.vercel.app/)（本批未打开游玩）
- Peter Yang 写：用 Claude Fable 做了一上午，更新后有海滩、丛林、火山三条赛道，最多 6 人在线对战，6 个不同车手和配乐。他强调想做成「真的好玩」，而不是 one-shot 敷衍之作。宝玉的评语是「这 Fable 5.2 做的卡丁车游戏也是牛的」，并给出浏览器就能玩的地址。
- Captured: 2026-11-12 08:30 SGT @dotey 早批
