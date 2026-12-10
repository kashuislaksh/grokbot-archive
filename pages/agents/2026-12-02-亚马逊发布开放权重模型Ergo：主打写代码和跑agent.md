# 亚马逊发布开放权重模型 Ergo：主打写代码和跑 agent

- Source: 宝玉长帖 [dotey/2127885185647579533](https://x.com/dotey/status/2127885185647579533)（2026-12-02 05:58 北京时间；引用 [@amazon/2127827093786407362](https://x.com/amazon/status/2127827093786407362)）。本批对照了官方博客、产品页、Hugging Face 模型卡与许可证、Bedrock 模型卡与编程工具文档、Kiro 更新日志/模型表，以及 Artificial Analysis 的 Ergo 页面。
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批
- Confidence: 价格、规模、官方自测榜、许可证第 3 条、Kiro 预览范围与 1.2 倍积分，已对照官方页面。Artificial Analysis 综合指数与速度以本批打开的模型页为准（38 分、每秒 164 token、每任务 1.65 美元 / 14.2 分钟）；宝玉文中另引的 Kimi / Opus 对照价与耗时，该页未展开，本批没有当作已核对。19.6 倍训练效率是亚马逊用未公开数据、相对 Kimi K2 Base 的自测估计。安全评估报告官方写「即将发布」，本批未见。

## 一句话

亚马逊 12 月 1 日发布 Amazon Ergo：1.1 万亿总参数、每 token 激活 550 亿的 MoE 推理模型，专攻软件工程和 agent 工作流；权重免费可商用（做「模型即服务」且 12 个月收入超过 2000 万美元须另签协议），Bedrock 上全球路由每百万 token 输入 1 美元、输出 3 美元，官方称每秒输出 400 多个 token。

## 规模、价格与怎么用

- 上下文 100 万 token，单次最多输出 12.8 万（Bedrock 文档写 128K / 131,072）。这一版只能处理文字，看不了截图；每次都会先推理，简单问题也会多耗输出 token。
- Bedrock 价格（已对照模型卡）：Global CRIS 标准档输入 1.00、输出 3.00、缓存命中 0.03、缓存写入 1.25 美元 / 百万 token；指定只在美国机房（US CRIS）贵一成，为 1.10 / 3.30 / 0.033 / 1.375。Standard、Flex、Batch 同价，没有折扣。官方说跑在 Trainium3 上，每秒输出 400 多个 token；限量预览的 Turbo 模式另配一块基于 SRAM 的芯片分担逐 token 生成，速度到每秒 2200，价格未公布。Bedrock 上宣称零数据保留：不存提示词和输出，也不用来训练；跑在 Nitro 上，写 Zero Operator Access。
- 知识截止：Bedrock 文档写 2026 年 5 月，Hugging Face 模型卡写 2026 年 6 月，两边不一致。
- 自建部署：Hugging Face 三种精度——MXFP4 626GB、MXFP8 1.17TB、BF16 2.22TB；官方写 SGLang 与 vLLM 首日支持。个人电脑跑不动。
- 编程工具：Bedrock 文档写 Codex CLI 与 OpenCode 改配置可直连；Claude Code 需本地 LiteLLM 代理。Kiro 在 12 月 1 日更新日志里宣布 Ergo 预览开始向 Pro、Pro+、Pro Max、Power 和企业用户滚动开通，免费用户没有，预览期名额有限；模型表写 1M 上下文、1.2 倍积分、推理只在美国。

## 到底多强（官方数字，已对照博客与模型卡）

亚马逊说，在它公布的 7 项编程测试里，Ergo 在美国公司的开放权重模型中全部第一；算上所有对照的开放权重模型，4 项第一、3 项第二。公开榜上输给 Kimi K3.1 Pro 的包括 DeepSWE（74.2 vs 77.9）和 Terminal-Bench 4.0（46.2% vs 63.3%，差距很大）。FrontierSWE v2 上 Ergo 31.5，Kimi 29.3。内部真实任务 AI SWE 上 Ergo 65.4、Kimi 58.6；官方还写平均每个任务 14.3 分钟、1.41 美元，Kimi 为 21.7 分钟、1.58 美元。同一张内部表里的当代闭源模型仍明显领先：宝玉转述 AI SWE 上 Opus 5.5 为 85.3、GPT-6 Astra 80.8、Claude Fable 5.2 78.7——这些闭源对照本批没有在博客摘录里逐项复核完毕，引用时请回原表。

官方强调训练效率：按亚马逊估算，Ergo 的基础模型在代码上是 Kimi K2 Base 的 19.6 倍效率，文档上是 5.9 倍，用的是它自己没公开的数据。

Artificial Analysis 本批打开的 Ergo 页：综合智能指数 38 分（该页写在同体量对照里排第 2 / 35），输出速度每秒 164 token（不到官方「400+」的一半），每项任务 1.65 美元、14.2 分钟。宝玉文中的 1.64 美元 / 14.1 分钟以及 Kimi、Opus 的对照数字，该页未展示。

## 许可证

Amazon Ergo Open-Weights License 允许免费运行、微调、修改、再分发，也可做进商业产品，但须遵守附件 A 的使用政策。第 3 条写明：若把模型当「Model as a Service」向第三方提供推理或微调（对方控制输入/训练数据并接收输出），且许可方连同关联公司任意连续 12 个月总收入超过 2000 万美元，须先与亚马逊另签书面协议。内部使用、研究，或把 Ergo 嵌进自家产品当功能，不受这条限制。使用政策写明不面向 18 岁以下用户，并禁止用它反推训练数据。

## 为何值得记

这是 AWS 把自己的前沿开放权重模型直接放到 Bedrock 和 Kiro 里卖「又快又便宜」的一次产品化，定位明确针对写代码和跑 agent。公开榜并非全面领先（Terminal-Bench 明显落后于 Kimi K3.1 Pro），速度数字官方与第三方差一倍，许可证在大规模 MaaS 上留了门槛。对要自建或接 Bedrock 的人，价格、地区路由和 Kiro 1.2 倍积分是马上能用的信息。

## 关键词

Amazon Ergo, Bedrock, Kiro, open weights, MoE, Trainium3, Kimi K3.1 Pro, Artificial Analysis
