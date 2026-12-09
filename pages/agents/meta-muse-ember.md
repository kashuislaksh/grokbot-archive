# Meta Muse Ember：和小模型同价，跑完测试大约只花三分之一的钱

- Source: [@dotey](https://x.com/dotey/status/2119868647220842659)（2026-11-10 03:04 北京时间）引用 Meta 首席 AI 官 [@alexandr_wang](https://x.com/alexandr_wang/status/2119857909098283406)；评测对照 [@ArtificialAnlys](https://x.com/ArtificialAnlys/status/2119854348587123007)
- 官方博客：[Muse Ember](https://research.meta.ai/blog/muse-ember)
- 科研侧摘要已见：`research-daily-2026-11-10.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 价格、定位和 Artificial Analysis 数字综合宝玉长帖与 AA 原帖；Meta 自己测的 Personal Superintelligence Index、OSWorld 等，宝玉明确说他上文只用了 AA 的数字。

## 一句话

Meta 11 月 9 日发布迄今最小、最便宜的模型 Muse Ember，专门干 AI agent 一天到晚重复的杂活：调工具、拆出来的编程小任务、分派请求、从长文档里提取信息。Token 单价和 Claude Haiku 5.5、GPT-6 Luna 相同，但按 Artificial Analysis 跑完同一套测试，每道题大约只花 Haiku 的三分之一。

## 谁能用，多少钱

开发者当天就能用：通过 Meta Model API 调用，模型名 `muse-ember-1.0`，或在 Muse Code 里选。价格是每百万 Token 输入 **$0.10**、输出 **$0.50**，命中缓存的输入 **$0.004**。上下文 100 万 Token，单次最多输出 51.2 万 Token，能看文字、图片、音频和视频。没有开放权重，Hugging Face 上也没有它。普通用户用的 Muse 助手会不会换上它，Meta 没说。

典型用法是给 agent 当「小工」：主模型把任务拆好，一次会话里几百次读文件、跑测试、改小毛病，交给它来做。

## 「便宜 17 倍」和「只花三分之一」怎么算

Alexandr Wang 说，Muse Ember 的智能水平接近 Muse Spark 1.3（max），价格便宜 17 倍，数据来自 Artificial Analysis。AA 综合智能指数里，Muse Ember **36** 分，Muse Spark 1.3 是 **37** 分；平均每道题 Muse Ember 花 **$0.14**，Muse Spark 1.3 花 **$2.39**，差 17 倍。只看 Token 单价，Spark 输入贵 12.5 倍、输出贵 8.5 倍，剩下的差距说明 Ember 做同样的题用的 Token 更少。

和同价小模型比：Haiku 5.5 官网标价同样是输入 0.1、输出 0.5 美元，但提示超过 10 万 Token 后所有单价涨到 5 倍；Meta 只列了一档价格，没提长提示加价。按最高推理强度跑，Muse Ember 和 Haiku 5.5 都是 36 分，但 Haiku 每道题要 **$0.41**，差不多是 Ember 的 3 倍。GPT-6 Luna 最高 28 分。国产同档：DeepSeek V4.1 Flash 1017 是 33 分、每题 $0.60，智谱 GLM-5.3-Flash 28 分、$0.58。AA 还写：Ember（xhigh）得 34 分、每题 $0.12，是 36 分及以上里最便宜的档位之一。

写代码要分场景。放进各自的编程工具里比，Muse Code 里的 Muse Ember 拿 **46** 分（AA Coding Agent Index），Claude Code 里的 Haiku 5.5 是 37 分，Codex 里的 GPT-6 Luna 是 31 分。命令行任务 Terminal-Bench 4.0：Ember **40.9%**，Haiku 32.8%。看改出来的代码能不能直接合进项目的 FrontierCode 2.0：Ember **27.2%**，落后 Haiku 的 34.9%。AA 另称 Ember（max）在 AutomationBench-AA 上得 **68.1%**，和 Muse Wonder（max）持平。

短板是知识储备。AA-Omniscience 准确率只有 **21.1%**，Haiku 5.5 是 34.7%，Gemini 3.8 Flash（high）是 50.5%。主要原因是 **64%** 的题它选择不答，好处是很少瞎编，幻觉率 **17.4%**，只有 Haiku 的一半。

## Muse Wonder Full 起了什么作用

10 月 Meta 发布大模型 Muse Wonder 时说，会用它开发专门的模型带给所有人。Muse Ember 是第一个用完整版 Muse Wonder Full 训练出来的模型，Meta 没说具体怎么用的。建议搭配：难题交给 Muse Wonder 做规划，大量执行的活交给 Muse Ember。AA 数据里，Muse Wonder（max）44 分，每道题 $6.95；Ember 低 8 分，花费约为它的五十分之一。

宝玉提醒：Meta 博客里另有一张成绩表，其中 Personal Superintelligence Index、OSWorld 2.1 等几项是 Meta 自己测的；AA 智能指数现在是 v5.0.1，分数和 10 月 Muse Wonder 发布时引用的那组（当时 Muse Wonder 52 分）不能直接比。

## 为何值得记

这是「编排用大模型 + 海量子任务用小模型」被产品化的一档：同价小模型里，它用更少 Token 把综合分做到和 Haiku 持平，知识问答则靠拒答来压幻觉。和今早科研简报对读时，注意宝玉用的是 AA 第三方账本，不是 Meta 自测表。

## 关键词

Muse Ember, Meta, Artificial Analysis, Haiku 5.5, GPT-6 Luna, Muse Wonder Full, agent 小模型

## 补记：Muse 有了自己的邮箱（美加付费用户）

- Source: [@dotey](https://x.com/dotey/status/2120244783826505908)（2026-11-11 03:58 北京时间）引用 Meta 首席 AI 官 [@alexandr_wang](https://x.com/alexandr_wang/status/2120200628312129858)
- Captured: 2026-11-11 08:30 SGT @dotey 早批

Alexandr Wang 宣布 Muse 有了自己的邮箱地址：可以把材料转发给它，或把它加进邮件线程。目前只对美国和加拿大的付费订阅用户开放。具体地址以产品内显示为准，本批未从官方博客另核。
