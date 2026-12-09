# Thinking Machines × Mantic：训练可扩展的预测智能体

- Source: [Training a Scalable Forecasting Agent (Guest Post with Mantic)](https://thinkingmachines.ai/news/training-a-scalable-forecasting-agent/)（The Mantic team，与 Thinking Machines 合作；页面标注 Nov 24, 2026。本批打开了新闻正文，未打开文中引用的图、先前博文或 PDF）
- Captured: 2026-11-28 每日科研简报
- Confidence: 准确率、成本倍数与训练细节均来自已打开的官方博文，属自评，本批未独立复核。11-24 发布后的 11-25 至 11-27 简报核验了 Connectionism 博客，未打开 News 栏目，故本批补记。

## 一句话

在 Tinker 上对 Inkling 2 Small 做端到端智能体后训练（检索 + 预测同一次 rollout），官方称在 200 道持出数值题上与 Claude Fable 5.2（medium）大致相当，单次预测便宜约 **15** 倍。

## 设定与主要数字

- 评测：对 Metaculus、Polymarket、Kalshi 及他们自己平台上的 **200** 道持出数值题算 mean log score，对照单次预测成本；预测时点均在 2026-09-15 之后（Inkling 2 Small 的知识截止日期）。
- 训练栈搭在 Tinker 上：可扩展到数千个并发 rollout；异步 RL 搭配 StableReinforce，文中称实验运行时间加快 **3** 倍。
- 公开题不够用：2026 年上述平台约 **848k** 道已结算数值题，去重后约 **304k**，去掉体育、天气和加密价格后约 **6.6k**，再去掉低质量题后约 **3.9k**。他们用新闻生成约 **45,000** 道合成题做训练，并写明在合成题上的提升可以泛化到公开持出题。
- 研究工具必须是点时的（只返回提问时点之前的信息）。若按第三方 API 限速硬跑，文中称这次训练大约要 **九年**；他们改为把数据摄入自建库。例子：维护一份 Wikipedia 全文修订的点时副本，索引并嵌入后约 **1.32 TB**。
- 奖励有噪声，所以把结果 log score 与「参考预测」（用一组前沿模型在同一问题上过同一套 harness）下的期望 log score 混合，以降低单次结算的随机性；文中也写明这会偏向前沿模型自己的误差。
- 训练中行为会变化：低 effort 时比基座更省成本地找到关键信息；高 effort 时更像量化分析，更穷尽地检索并写代码。文中一例（韩国 2026 年 8 月煤炭与石油产品生产者价格指数）：基座 **25** 次工具调用、**4** 次代码调用，中位数 **225**；后训练模型 **49** 次工具调用、**9** 次代码调用，中位数 **272**。这是个案，不是评测均值。

数字与比较均为官方自评。
