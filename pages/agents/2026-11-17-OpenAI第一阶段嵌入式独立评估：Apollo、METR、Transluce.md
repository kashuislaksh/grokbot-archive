# OpenAI 第一阶段嵌入式独立评估：Apollo、METR、Transluce、Goodfire

- Source: [Our first phase of embedded assessments](https://openai.com/index/our-first-phase-of-embedded-assessments/)（OpenAI，2026-11-16，已打开正文）
- Captured: 2026-11-17 每日科研简报
- Confidence: 四家评估方的分工、访问范围与委员会监督，已与打开的正文核对。文中提到的内部监控试点、Hugging Face 事件调查，以及 METR 更广的 monitor assessment，本批未打开其链接正文。协议后半关于争议处理的细节在抓取中被截断，不在此补写。

## 一句话

OpenAI 宣布与 Apollo Research、METR、Transluce、Goodfire 签约，启动第一阶段 **embedded assessments**：独立评估方在较长时间内深入内部模型与系统，评估对齐和防护是否有效，并作公开报告。这是评估与治理安排，不是新模型发布。

## 访问与范围

按评估需要，评估方可使用与内部研究者类似的资源，包括模型 checkpoint、源代码、训练与评测数据、监控系统、技术文档，以及与负责该工作的研究者、工程师讨论。官方写，这是为了让评估方有证据和上下文去做独立评测，并发现实验室自己可能没预见到的失败。

首批重点是训练中与内部使用中的对齐和防护，作为 safety case 的补充。文中说这建立在既有的第三方评估原则之上，并提到一次对内部监控系统的试点，以及对 Hugging Face 事件的调查。官方也把这项工作与其在 White House Accord on Super Intelligence 下的独立评估承诺联系起来。

## 四家分工

- **Apollo Research**：评估模型是否会隐蔽地违背开发者意图，以及现有防护能否发现这类行为。分两阶段查看四项主张：训练没有激励 subversion；强评测与红队无法引出 subversion；内部使用中模型未尝试 subversion；若发生，其原因应当可被检测。第一阶段将提供部分公开与未发布模型及训练 checkpoint、相关训练数据与评测结果、训练干预记录、监控与标记行为，以及研究者上下文和独立测试所需的工具与算力。
- **Goodfire**：派驻可解释性研究者，用其平台分析模型内部，主要目标是训练 run 的监控、调试与对齐；主要读者是 OpenAI 内部研究者，也会在合作推进时公开收获。
- **METR**：计划两项。对齐评估针对「迄今最大的强化学习训练 run」，在约定的访问、资源与安全安排内，由 METR 自行设定优先级并迭代搜索、分析与引出实验，访问包括相关 checkpoint 采样、训练与评测 rollout，以及该 run 的错位监控记录。监控评估方面，双方已做过一次 monitor stress testing，并初步同意再做范围更广的一次，但文中写明尚待就范围达成一致。
- **Transluce**：先评估 post-training 对齐评测的质量与覆盖；将提供部分公开与未发布模型、这些评测及结果、相关行为数据与 safety case 文档。双方还打算在 2027 年初做约八周的后续评估，扩大模型范围，并查看评测结果如何进入发布决策。

## 工作方式

每项评估先约定范围与所需访问。有的测试具体安全主张，有的允许在既定系统或训练 run 内发现意外失败模式。需要接触敏感机密时，评估方在 OpenAI 办公室、使用公司设备工作。Safety and Security Committee（OpenAI Foundation 董事会下的独立监督委员会）可在评估前、中、后履行监督，接收未删节报告，并可与评估方私下沟通。官方也写：若直接访问会暴露最敏感的 IP（如权重或结构），会考虑替代方案，包括让评估方与 OpenAI 研究者一起跑分析。文中承认早期会遇到访问、场地、安全协议等现实问题，协议本身也还要随经验调整。

## 相关归档

- 本批日报：[research-daily-2026-11-17.md](../../briefs/daily/2026-11-17-research.md)
- 同日科研使用报告：[2026-11-17-OpenAI-1,819名科学家如何使用ChatGPT.md](2026-11-17-OpenAI-1,819名科学家如何使用ChatGPT.md)
