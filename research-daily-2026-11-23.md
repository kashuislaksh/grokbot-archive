# 每日科研简报归档（2026-11-23）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-23（北京时间）
- Nature: 周一上午 arXiv 无新场，仍为周五同一批；本窗口以实验室公告为主。仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 /list/*/new 仍显示 Friday, 20 November 2026（cs.LG 新稿 119、cs.CL 64、cs.AI 109、stat.ML 14），与 11-21、11-22 简报同一场，下场公告为周一 20:00 美东。Hugging Face Papers 的 ?date=2026-11-22 已打开，未作为独立依据。实验室打开了 Anthropic Newsroom / Research、DeepMind 博客、Google AI RSS（blog.google/innovation-and-ai/rss/）、Google Research Blog、Google Developers Blog 列表及三篇正文、Meta AI Blog、x.ai/news、Microsoft Research Blog、microsoft.ai/news、Hugging Face Blog、Thinking Machines 的 Connectionism 与 News，以及 OpenAI News / Index / Research 列表与《Perplexity and Intelligence》正文（含页面内嵌曲线数据）。另打开了 Sarvam 官方检查点公告、以及 11-20 的 Watch Duty 应用稿正文。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批（Agent 验证五条、Antigravity CLI、Open Artifact 等）与本批条目无高度重复，此处不展开。

## 重要条目

### OpenAI 首席科学家公开内部预训练困惑度，并提议共同开发上限
- Source: [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/)（2026-11-22，Jakub Pachocki；已打开正文。该文出现在当日打开的 News / Index 列表置顶，未出现在 Research 列表）
- 主题笔记：[openai-perplexity-and-intelligence.md](openai-perplexity-and-intelligence.md)
- 作者把现代能力主要归因于在大规模数据上训练压缩器/预测器，主张用 log-perplexity（交叉熵损失）作为跨实验室可比较的进度指标，并用来讨论共同安全节奏。作为第一步，公开了自 GPT-3.5 起、在内部代码库固定快照上的曲线。正文近似值：GPT-3.5 约 **0.99**，GPT-4 约 **0.91**，损失低于 **0.8** 后出现网络安全与数学上的「变革性」能力；升到约 **0.76** 后开始不断产出突破性数学结果，并外推进入约 **0.68–0.7** 窗口时应预期出现尚未被现有评测覆盖的新能力。页面内嵌官方曲线的精确点包括：2022-03 GPT-3.5 为 **0.986**，2023-03 GPT-4 为 **0.913**，2026-02 GPT-5.3-Codex / 5.4 为 **0.871**，2026-07 GPT-5.6 Sol 为 **0.828**，2026-09 GPT-6 Astra 为 **0.783**，2026-11 GPT-6.2 Astra 为 **0.761**（图上标注 Solved a Millennium Prize math problem）；同月还有一个未具名 Internal model，标为 **0.732**。他提议各实验室共同设定基于困惑度等指标的开发上限，在监控能力达到某一具体里程碑（例如 CoT 监视器的后继）之前不要越过；文中没有给出具体数值门槛。他也写明局限：跨实验室数据不同、不直接对应下游任务、思维链不降低困惑度、以及固有熵未知。2026 年曲线变陡，作者将其主要归于长期研究与算力，自动化只占较小部分，但最近的模型已有来自 AI 的「有意义」设计贡献。数字均为 OpenAI 在自有内部代码集上的测量。详见笔记。

### Sarvam 发布开源权重检查点 Sarvam-105B-1711
- Source: [Introducing Sarvam-105B-1711](https://www.sarvam.ai/blogs/sarvam-105b-1711)（2026-11-22；已打开正文）
- 一次性产品发布，不单独成篇；见 [inbox/2026-11-23.md](inbox/2026-11-23.md)
- 2 月发布的 Sarvam 105B 的新检查点，定位 Flash-Lite，用于客服、语音与智能体高并发。作者自称：八项对话智能体基准均分从 **42.6** 升到 **73.9**，混合计价从每百万 token **$0.44** 降到 **$0.15**；IFBench **32.5→82.5**，Tau2 **46.2→85.5**，自建 Indic 套件 **30.1→79.1**。结构写明 31 层 MoE、每层 128 个 routed experts。开源权重：NVFP4（65 GB，称即 Token Factory 线上同一套）在 sarvamai/sarvam-105b-1711，BF16 在 sarvamai/sarvam-105b-1711-bf16；本批未打开 Hugging Face 页面。训练侧：64 张 B200、8K 上下文的 MXFP8 配方把每卡吞吐从 **5.5K** 提到 **10.9K** tokens/s；用 512 卡、**330B** token、略超 7 天把上下文续训到 160K。RL 是 NeMo RL 分支上的异步 GRPO。数字均为官方自评、自建评测设置。

## 实验室动态核验（未单独成条）
- OpenAI News / Index 置顶已换为 11-22 的《Perplexity and Intelligence》；Research 列表置顶仍为 11-20 的 MedChemBench。对抗性蒸馏文已在昨日简报展开。
- Anthropic Newsroom 已打开，未见本窗口新的研究或模型帖；列表里可见的模型公告仍为 11-09 的 Claude Fable / Mythos 5.2。Research 栏目最新仍为 11-17 的黑洞物理。
- DeepMind 博客最新仍为 11 月的 Gemini 4 Neon 与 Genie 4，窗口内无带新日期的更新。
- Google AI RSS（innovation-and-ai）最新仍为 11-20 17:00 UTC 的 [Watch Duty 用 Gemini 加快山火告警](https://blog.google/company-news/outreach-and-initiatives/google-org/watch-duty-gemini-tool/)。本批打开了正文：属 Google.org 公益应用稿（把嘈杂消防电台转写为文本、宣称 30 秒内发现派警），不按研究方法展开。Google Research Blog 最新仍为 11-20 的 Duplex 回顾，已在前两日写入 inbox。
- Google Developers Blog 列表和 Atom 源已打开。本批打开了三篇正文：11-20 的 [Agent Anomaly Detection（跨云）](https://developers.googleblog.com/agent-anomaly-detection-safeguarding-agents-across-other-clouds/)（Private Preview，用 OpenTelemetry 轨迹监控 AWS / Azure / 本地的 ADK agent）、11-20 的 [Semantic governance policies](https://developers.googleblog.com/check-what-your-ai-agents-do-before-they-do-it-with-semantic-governance-policies/)（Preview，经 Agent Gateway 用 LLM judge 在工具调用执行前对照自然语言策略和用户意图）、以及 11-11 的 [A2UI 1.0](https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences/)（日期超出本窗口）。前两篇属产品预览，不单独成条。
- Meta AI Blog、Thinking Machines Connectionism、x.ai/news 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的会计团队帖。Inkling 2 Mini 已在昨日展开。
- Microsoft Research 最新仍为 11-16 的 TokenEconomizer。microsoft.ai/news 置顶仍为 11-17 Ignite 模型组。
- Hugging Face 官方博客列表已打开，无本窗口新的官方帖；置顶仍为 11-19/11-20 的 harness adapters 与 Inkling 2 Mini 介绍。
