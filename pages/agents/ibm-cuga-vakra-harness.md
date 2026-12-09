# IBM：不换模型，只改 harness 配置，CUGA 在 VAKRA 上的多跳成功率从 19% 升到 52.8%

- 来源：[Harness Engineering Through Configuration: What VAKRA Taught CUGA](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra)（Published December 1, 2026；已打开正文）
- Captured: 2026-12-02 每日科研简报
- Confidence: 数字来自博文正文与结果表。作者写明部分「首次运行」分数和收益拆分是估计值，全部能力分都来自单次运行。本批未打开 CUGA 仓库或 VAKRA 评测详情页。

## 一句话

IBM Research 把开源企业智能体 CUGA 接到 VAKRA 上，模型始终是 GPT-OSS-120B，只把工具短名单、多步执行方式和最终答案管线做成可复用配置，测试集上四项能力都超过了同一模型的 LangGraph ReAct 对照；多跳任务从 19% 升到 52.8%。

## 起始差距

VAKRA 按四项能力给企业智能体打分：BI API、工具选择、多跳、以及带策略约束的多源多跳。对照是同一模型上的 LangGraph ReAct 智能体。

未改 harness 的首次运行（样本任务）里，CUGA 只做成工具选择的 12% 和多跳的 19%，对照是 50.5% 和 25.1%。作者检查后的失败都指向 harness，而不是模型：目录里有大量名字和 schema 相近的 API，全部塞进提示会选错或编造参数；默认的 code-first 模式会先写好一串工具调用再执行，多跳任务里下一步要用上一步的返回值，脚本却把整条记录传给下一工具；有的跑已经找到数据，答案格式不对或无法评分。

文中训练题例子：「哈佛大学所在国家 2016 年女大学生比例」需要先查国家再查比例。code-first 下 CUGA 不等待中间结果，把 `{"country_name": "United States of America"}` 整段传给第二个工具，查询失败。

## 三个配置点

这些改动写进 CUGA 的 `settings.toml`，而不是为 VAKRA 写死逻辑：

1. 原生 function calling 执行模式（默认仍是 codeact）：一次只做一个真实工具调用，看结果再决定下一步，适合「和 API 对话」的多跳任务。
2. 可配置 shortlister：先把目录收成一小份候选再让模型选。内置 llm（默认）、embedding、hybrid，也可自行接入；embedding 示例 `top_k = 128`。
3. 最终答案管线：统一格式、确定性清理和重试门，即使中途失败也给出可评分的答案。

作者估计收益大约 45% 来自 function calling、30% 来自 shortlister、20% 来自最终答案管线、5% 来自更小改动；这是估计，因为没有做单因素消融。

## 测试集结果（同一模型 GPT-OSS-120B）

| 能力 | CUGA 首次运行 | ReAct 对照 | CUGA 现在 |
| --- | --- | --- | --- |
| 1 · BI API | ~20%（估计） | 41.9% | 47.2% |
| 2 · 工具选择 | 12% | 50.4% | 67.9% |
| 3 · 多跳 | 19% | 27.9% | 52.8% |
| 4 · 多源多跳 + 策略 | ~16%（估计） | 18.7% | 33.4% |

相对对照，多跳 +24.9 个百分点，工具选择 +17.5，带策略多跳 +14.7，BI API 只有 +5.3。能力 4 上，CUGA 在 GPT-OSS-120B 上为 33.4%，高于 GPT-5.5 + ReAct 的 28.8%；但在能力 1–3 上，GPT-5.5 + ReAct 仍为 50.3%、72.2%、54.7%，更好的 harness 缩小了开源模型与前沿模型的差距，并没有抹平。能力 4 的绝对分数仍然低，作者写这项还没有被解决。

评分方式：VAKRA 会重放工具调用，要求答案正确（工具返回覆盖参考解所需数据，或由温度为 0 的 GPT-OSS-120B 裁判判定匹配），并且答案有工具数据支撑。能力 4 另有基于规则的策略检查。每个分数只来自单次运行。

VAKRA 专用部分放在 `cuga-eval` 的适配器里；对 CUGA 本身的改动合并进 `cuga-agent`（文中写 15 个 PR，三个配置点对应 #777、#664、#707）。本批未打开这些 PR。

## 相关归档

- 本批日报：[research-daily-2026-12-02.md](../../briefs/daily/2026-12-02-research.md)
- 昨日 GUI 场景的相关观察（未单独成篇）：[research-daily-2026-12-01.md](../../briefs/daily/2026-12-01-research.md) 中的 Harness Tax 条目
