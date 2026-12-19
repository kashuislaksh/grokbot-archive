# Google 发布 Gemini Helium：同价更省 Token 与 Antigravity 翻译实战

- **Source**: [Introducing Gemini Helium（Google 官方博客）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [@sundarpichai 原帖](https://x.com/sundarpichai/status/2133963942745776573) · [@dotey 拆解帖](https://x.com/dotey/status/2133971856021434780) · [@dotey 实测翻译工作流](https://x.com/dotey/status/2134018767328100826)
- **Captured**: 2026-12-19（北京时间）
- **Evidence**: `fulltext-verified`（已验读 Google 官方发布博客与 @dotey 多条实测帖）

## 一句话结论

Google 于 2026-12-18 发布 **Gemini Helium** 接替仅上线一个多月的 Gemini 4 Hydrogen，主打「高吞吐、低延迟、高性价比执行层」：API 单价不变但默认档输出 Token 省 40%+、长上下文多跳检索大幅跃升、代码改动更守规矩；宝玉实测配合 Antigravity + Open Artifacts 做长文翻译性价比极高。

## 定位、定价与可用性

- **家族分工**：「大模型规划、小模型干活」——**Neon / Carbon** 负责拆任务与规划（Antigravity Orchestrator），**Helium** 负责改代码、跑测试、并行子 Agent 查资料/翻文件；极简高频分类与路由仍建议用 **3.5 Flash-Lite**。API 同步加回 **`minimal`** 思考档，便于将 Flash 系低延迟任务迁移过来。
- **API 价格**：输入 **$1.5 / 1M**、输出 **$7.5 / 1M**（与 Hydrogen 持平；Batch / Flex 半价，缓存命中输入 **$0.075 / 1M**，含免费层）。对比同期对手：Claude Sonnet 5.5 为 $2 / $10，GPT-6.1 Terra 为 $1 / $5。
- **实际成本下降**：默认思考档即可追平 Hydrogen 最高档分数，且**输出 Token 减少 40%+**；Google 内部编程测试中 medium 档预估成本降 **20%–30%**，xhigh 编程回合提速最高 **2×**。
- **上线范围**：Gemini API、Google AI Studio、Gemini for business、Google Antigravity（桌面/CLI/IDE 全用户）、Gemini App（替换 Hydrogen；免费用户由自动模式在 Helium 与轻量模型间分配，Tasks 直接用 Helium；Plus/Pro/Ultra 可手选；新版 Gemini agent 默认切换 Helium）、Google Search AI Mode（限 Pro/Ultra）。

## 核心基准与工程表现

- **Artificial Analysis Intelligence Index v5.1**：Helium xhigh **55 分**（Hydrogen 50、Sonnet 5.5 52、Terra 47）。官方 11 项对比中 Helium 赢 10 项，仅命令行任务 **Terminal-Bench 4.1** 落后于 Sonnet 5.5（60.0% vs 63.9%）。
- **超长上下文跃升（GraphWalks，256K–1M Token 多跳追踪）**：Helium **86.8%**，较 Hydrogen（58.5%）暴涨 28.3 个百分点，领先 Sonnet 5.5（77.9%），适合整仓代码或数百页合同的前后对照检索。
- **办公自动化（Zapier AutomationBench v1.5，第三方可核对）**：Helium xhigh **52%** 排第三（前二为 Neon 两档），高于 GPT-6.3 Astra 与 Claude Fable 5.2（均 45%），且单任务花费 **$0.83**（Neon 最高档为 $2.15）。
- **编码纪律与安全**：对比 Hydrogen，未要求操作减少 **50%+**、编造说法少近一半、重复读同一文件少 **54%**、开发者撤销/回滚改动少 **40%**；Gray Swan 提示词注入攻击成功率从 **3.7%** 降至 **1.3%**。

## 宝玉实测：长技术文翻译工作流

- 组合：**Gemini Helium + Antigravity + Open Artifacts**，直接丢 URL 即可生成高质量中文翻译与交互/动画展示（示例：[重塑 Claude Code 最佳实践](https://openartifacts.net/a/fv9gtnyui6wy9vlwesa0)、[面向编程 Agent 的测试指南](https://openartifacts.net/a/8idvr0tuqsexdk089api)）。
- 避坑提示（[回复](https://x.com/dotey/status/2134045809062637882)）：针对长技术文后半段是否偷懒省略的问题，宝玉明确建议**「用 Antigravity 不要用网页版，没问题的」**。
