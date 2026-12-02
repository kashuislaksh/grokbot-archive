# 每日科研简报归档（2026-12-02）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-02（北京时间）
- Nature: 周三早间。已打开的 arXiv /list/*/new 已换到 Tuesday, 1 December 2026：cs.LG / cs.CL / cs.AI / stat.ML 新稿分别为 282、142、208、20，交叉投稿分别为 273、78、392、29。本批核验 [localtime](https://arxiv.org/localtime) 时写 Tue, 01 Dec 2026 19:40 EST，并写下一场最早在周三 20:00 EST（北京时间周四 09:00）公布；此时周二场列表已经可以打开。cs.MA/new 两次 curl 只得到 80 字节空页，本批未计入该列表。实验室侧同日有 Ai2 DR Tulu 2、IBM/Hugging Face 的 CUGA–VAKRA harness 博文，以及 DeepMind 为 Antigravity 增加的文献技能。仅记录实际打开过的来源。
- Coverage: 打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML 的新稿列表（Tuesday, 1 December 2026）以及 localtime。也打开了 OpenAI News 列表（未打开 12-01「OpenAI and AWS expand partnership at re:Invent」正文），Anthropic Newsroom 列表，DeepMind 博客列表及其 12-01 Antigravity 文献博文正文，Google Research Blog 列表，Meta AI Blog 列表，Microsoft Research Blog 列表，Hugging Face Blog 列表及其 12-01 CUGA 博文正文，Thinking Machines Connectionism 列表，Ai2 研究博客列表、DR Tulu 2 博文、技术报告页与 Hugging Face 模型卡，以及昨日已打开的 Beyond the Model 介绍页（本批未再通读）。信息几何、最优传输、目标跟踪与量化金融不在本简报范围；本场中的 Fisher 几何 / Reasoning RL 文未收入。当日尚未见到 2026-12-02 的 @dotey 早批入库文件，本批没有与之对照的重复条目。

## 重要条目

### 1. Ai2 发布 DR Tulu 2：4B 开放深度研究智能体，在模拟搜索环境里直接做 RL

12-01 博文 [Introducing DR Tulu 2](https://allenai.org/blog/dr-tulu2)（已打开正文）是 Beyond the Model 一周四弹的第二弹（第一弹是昨日的 Olmicro）。配套框架 DR-Anything 从文档集合和种子自动构造训练问题、评分标准和本地搜索环境，把原先主要依赖商业搜索 API 的长程 RL 转到离线模拟：博文写第一代 DR Tulu 仅搜索 API 就约 5000 美元/次、约 1000 万次查询；本次模拟侧 17.52 美元对实网 4,548 美元，搜索等待 0.8 秒对 186 秒。技术报告页 [DR Tulu 2: Scaling Simulated Environments for Deep Research Agents](https://allenai.org/papers/dr-tulu2)（已打开）写本地检索把每次 rollout 的搜索等待缩短 233 倍，并称未观察到 sim-to-real gap。

DR-Tulu2-4B 从 Qwen3.5-4B 直接 RL，模型卡写明没有 SFT、也没有教师蒸馏，上下文 128K，每次最多 150 次工具调用。按 General Web → Science → Finance 训练后，十项基准平均从起点 30.8 升到 49.3；在已评开放 DR 智能体中九项领先，相对带页面摘要器的 Tongyi DeepResearch 平均高 9.7 分，相对 Nemotron 3 Super 120B-A12B 的 DR 智能体平均高 8 分以上，并与 Qwen3.5-397B-A17B 的 50.2 只差 0.9 分。唯一落后是 BrowseComp-Plus：Tongyi 加摘要器 53.6，对 53.1。详见 [ai2-dr-tulu-2.md](ai2-dr-tulu-2.md)。

### 2. IBM：同一模型只改 harness 配置，CUGA 在 VAKRA 多跳任务上从 19% 到 52.8%

12-01 Hugging Face 博文 [Harness Engineering Through Configuration: What VAKRA Taught CUGA](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra)（已打开正文）。模型始终是 GPT-OSS-120B，对照是同一模型上的 LangGraph ReAct。作者把工具短名单、原生 function calling（一次调用看结果再走下一步）和最终答案管线做成 CUGA 的配置项，而不是为基准写死逻辑。测试集四项能力均超过对照，最大增益在多跳（19% → 52.8%，对照 27.9%）；工具选择从 12% 到 67.9%。带策略的多源多跳上，CUGA 为 33.4%，高于 GPT-5.5 + ReAct 的 28.8%，但在前三项上前沿模型仍然更高。作者写部分首次运行分数和收益拆分是估计值，全部为单次运行。详见 [ibm-cuga-vakra-harness.md](ibm-cuga-vakra-harness.md)。

### 3. DeepMind：Antigravity 增加 Dataset Curator 与 Citation Checker

12-01 博文 [Accurate scientific data curation and citation verification with Google Antigravity](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)（已打开正文）。这是 Antigravity 科学文献插件里的两组技能，外加改进的 Paper Finder。Dataset Curator 在 12 个专家整理基准、共 1,036 篇论文上做程序化 F1（不用 LLM 自动打分）：Gemini 4 Carbon 平均 0.65 F1、约 1.05 美元/篇，Neon 为 0.63 F1、约 0.38 美元/篇（API 目录价，不含 harness 定价）。Citation Checker 分两层：文献是否存在、引用是否支持命题。在 17 篇、969 条参考文献上，Gemini 4 Argon 的存在性检查精度 90.2%（±0.7%）、召回 70.1%（±1.8%）；命题抽取与核验的 Carbon 数字见 inbox。这是产品与评测新闻，本批不另开主题笔记。

### 4. NL2Repo-Pro：测试通过率会高估「整个库是否交付完整」

本场新稿 [NL2Repo-Pro: Benchmarking Multilingual Production-Scale Library Development Feature by Feature](https://arxiv.org/abs/2611.38050)（已打开摘要页；Heli Qi 等，TokenWave AI / 早稻田 / 东京大学 / CMU 等）。150 道任务来自真实库，中位 7.4 万行，覆盖五种语言和 14 类项目。智能体只看到分层的需求说明，不能访问网络，也看不到原库测试；评分按功能验收率（FAR）：一个功能被接受，当且仅当直接调用其代码的测试全部通过。四个前沿系统里 Claude Opus 5.5 最强，测试通过率 87.2%，FAR 只有 61.7%，150 个库里只有 7 个所有功能都被接受；其余三套 FAR 为 22.5%–47.1%。在 2026 年新建的 44 个库上名次不变，且没有任何系统写出隐藏测试名的 1%。在 Opus 5.5 与 GPT-6.1 Sol 测试通过率都至少 95% 的 32 道任务上，通过率只差 1.7 分，FAR 差 16.2 分。未单独成篇。

### 5. Skill-Venus：按当前步骤需要再检索 skill，而不是只看初始请求

本场新稿 [Skill-Venus: Towards Agent-Oriented Skill Search](https://arxiv.org/abs/2611.38132)（已打开摘要页；Venus Team / 蚂蚁集团）。现有 skill 搜索多按用户初始请求一次检索；作者把 skill-search 做成元技能，让智能体在执行中按当前步骤生成查询、检查候选、加载后再搜。用近 10 万道可执行任务收集轨迹，按相关性、采纳和效用做掩码对比学习。三个智能体模型上，平均端到端任务分提高 6.3%，skill 搜索调用减少 26.4%。未单独成篇。

### 6. 同一套紧凑 MoE 换 coding harness，做成的 issue 集合并不相同

本场新稿 [What Compact MoE Models Reveal About Coding Harnesses](https://arxiv.org/abs/2611.38385)（已打开摘要页；Pawel Zarzycki）。四个开源紧凑 MoE（Qwen3-Coder-30B-A3B、Nemotron-Nano-3-30B、gpt-oss-20b、Gemma-4-26B-A4B）在 413 道 SWE-bench-Live MultiLang 上，分别跑 Codex CLI、OpenCode、mini-SWE-agent、SWE-agent 和 DeepSeek harness。每个模型和每个 harness 都有独有成功。在 411 道共同可评分 issue 上，Qwen 在 DeepSeek harness 做成 100 道、在 SWE-agent 做成 101 道，只有 63 道两边都成功；75 道结果不同的 issue 里，有 59 道两边轨迹都记录了编辑尝试。作者发布 8,260 条保留结果和 8,256 条轨迹。这与昨日简报中的 GUI Harness Tax 是同一类观察，本批不另开主题笔记。

## 实验室动态核验（未单独成条）

- OpenAI News 列表 12-01 置顶为 [OpenAI and AWS expand partnership at re:Invent](https://openai.com/news/) 条目（公司新闻，本批未打开正文，不转述）。其下仍为 11-30 的《People must remain in control of the future》，该声明已在昨日简报指向 @dotey 早批笔记，本批不再展开。
- Anthropic Newsroom 列表可见页面日期 December 2, 2026，置顶仍是已有的 Claude Fable / Mythos 5.2 等条目，本批未见需要新开的 12-01/12-02 研究博文。
- DeepMind 博客列表同日还有 December 2026 的 CellGemma（细胞扰动预测）。本批只确认列表条目，未打开正文，不收入简报。
- Google Research Blog、Meta AI Blog、Microsoft Research Blog 列表、Thinking Machines Connectionism 本批未见需要新开的 12-01/12-02 条目。
- Hugging Face Blog 12-01 除 CUGA 文外还有 State of Open Source on Hugging Face: Fall 2026 等条目（部分标注 11-30）；本批未打开这些页面，不展开。
- Ai2 博客列表除 DR Tulu 2 外，11-30 的 Olmicro 与 Beyond the Model 介绍已在昨日覆盖。

## 本场未展开的相关新稿（仅列标题，摘要已在列表或摘要页读过）

- [Beyond Task Success: A Tool-Use Agent Efficiency Benchmark](https://arxiv.org/abs/2611.38972)（TAE-Bench，191 道长程工具任务，用人工证据图评估效率；本批未把结果数字写入简报）
- [Wait...what was I doing? A Case Analysis of How Compaction Methods Shape a Coding Agent's Continuity](https://arxiv.org/abs/2611.38421)
- [How Harnesses Reshape Agentic Search](https://arxiv.org/abs/2611.39796)
