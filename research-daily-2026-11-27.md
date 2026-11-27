# 每日科研简报归档（2026-11-27）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-27（北京时间）
- Nature: 周四 arXiv 新场已公布（页面标注 Showing new listings for Thursday, 26 November 2026）；实验室窗口未见 11-26 之后的新方法或新模型长文，Hugging Face 官方区有 NVIDIA 11-26 的 Nemotron 3.5 Parse 训练与开源数据博文。仅记录实际打开过的来源
- Coverage: 本批打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Showing new listings for Thursday, 26 November 2026；新稿分别为 143、74、77、14、9）。交叉与替换条目的准确计数已从列表页标题读出（cs.LG 交叉 128、替换 148；cs.CL 交叉 42、替换 61；cs.AI 交叉 171、替换 150；stat.ML 交叉 17、替换 24；cs.MA 交叉 10、替换 9），但取舍仍以各科新稿为主。Hugging Face Papers 的 date=2026-11-26 已打开作为浏览，条目来源仍以 arXiv 新稿列表为准。实验室打开了 OpenAI News / Research 列表，Anthropic Newsroom / Research，DeepMind 博客列表，Google Research Blog 列表，Google Workspace Updates 列表，blog.google/innovation-and-ai/ 栏目页，Meta AI Blog，Microsoft Research Blog，microsoft.ai/news，Hugging Face Blog 列表与 11-26 的 Nemotron 3.5 Parse 正文、llama.cpp AMD 基准看板文，以及 11-26 的 *Swarms, Flocks, Gangs* 系列开篇，Thinking Machines 博客列表，以及 x.ai/news。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。截至本批写入时，当日 @dotey 早批尚未形成 sources/2026-11-27.md，未见需要避开的高度重复条目。与近日「自改权重 / 权重空间编程」相邻的周四新稿只一句带过，见 language-models-rewrite-own-weights.md。

## 重要条目

### Maco-RL：混合任务强化学习扩展智能体能力（arXiv:2611.34703）
- Source: [Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning](https://arxiv.org/abs/2611.34703)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[maco-rl-mixed-task-arxiv-2026-11-27.md](maco-rl-mixed-task-arxiv-2026-11-27.md)
- 不必先训练专家再蒸馏，直接在多域上训练同一套策略。Qwen3.5-27B 的 overall score 从 **43.6** 到 **54.2**，持续扩域后再到 **60.1**，达到 Qwen3.8-27B 当时的前沿；对 Qwen3.8-27B 再做 Maco-RL，把这条前沿再往外推 **+5.7**。摘要称优于单任务 RL，且策略更新计算更少。详见笔记。

### 并行子智能体何时有助于写代码？（arXiv:2611.33893）
- Source: [When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction](https://arxiv.org/abs/2611.33893)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[parallel-subagents-coding-arxiv-2026-11-27.md](parallel-subagents-coding-arxiv-2026-11-27.md)
- 在 NL2Repo / ProgramBench 的仓库构建任务上，随机抽取时 hidden-test 通过率大约只高 **1 到 5** 个百分点，成本最高约 **3.8** 倍。困难任务收益更大；一句话让 GPT-5.6 Sol 先探测参考程序，就能以更低成本收回大部分收益。子智能体主要在过早停止自检、长会话原地踏步、或任务受益于模块化代码时值得用。详见笔记。

### PRIOR：SFT 预调用推理影响 RL 能否留住工具使用（arXiv:2611.33648）
- Source: [PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL](https://arxiv.org/abs/2611.33648)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[prior-sft-tool-use-retention-arxiv-2026-11-27.md](prior-sft-tool-use-retention-arxiv-2026-11-27.md)
- token 预算大致对齐、工具调用深度不同的三套 SFT，走同一套 RL 后训练准确率接近，但工具发起率在 Low 上升、Medium 下降、High 崩溃；High 轨迹的预调用推理明显更少。按预调用推理长度过滤 High 数据，可以提高 RL 之后的准确率和「调用了工具时最终答对」的比例。摘要未给具体百分点。详见笔记。

### 为保留而调参：SFT 的遗忘没有想象中那么严重（arXiv:2611.34579）
- Source: [Tune for Retention, Not Just Gain: SFT Forgets Far Less than You Think](https://arxiv.org/abs/2611.34579)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[tune-for-retention-sft-arxiv-2026-11-27.md](tune-for-retention-sft-arxiv-2026-11-27.md)
- 挑战「SFT 因 off-policy 而必然遗忘、保留能力必须 on-policy」的说法。更低的学习率和 batch size 可以在相近新任务收益下几乎不遗忘；按收益与保留联合选超参时，普通 SFT 可以与 SDFT 竞争。摘要为定性结论，未给百分点。详见笔记。

### TransHarness：可迁移的 harness 进化（arXiv:2611.33757）
- Source: [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/abs/2611.33757)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[transharness-arxiv-2026-11-27.md](transharness-arxiv-2026-11-27.md)
- 针对 harness 进化拟合进化基准、增益带不到新任务的问题。只用分布外 **300** 条源轨迹，DeepSWE v1.1 **76.4%**、Terminal-Bench 2.1 **95.5%**，分别比最强基线模型 GPT-6 Astra 高 **2.4** 和 **5.6** 个百分点。详见笔记。

### 让模型自己管理上下文（arXiv:2611.34147）
- Source: [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/abs/2611.34147)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[model-driven-context-nooa-arxiv-2026-11-27.md](model-driven-context-nooa-arxiv-2026-11-27.md)
- 在 NVIDIA 开源 harness nooa 上，把压缩交给模型自己的上下文 API。OfficeQA Pro v2、**32K** 预算下 GPT 6.1 从 **21%** 到 **56%**；Kimi 输入 token 最多少 **41%**。复用未改动后缀的 KV cache，单次请求 prefill 最多降 **15%**。详见笔记。

## 实验室动态核验（未单独成条）
- OpenAI News / Research 列表无本窗口新稿；蛋白质设计与 Astra 寻行星仍为 11-24 置顶。
- Anthropic Newsroom 页面出现「November 27, 2026」日期字样，但置顶仍为 11-09 的 Claude Fable / Mythos 5.2，未见对应的新稿条目。Research 栏目无本窗口新方法帖。
- DeepMind 博客列表无 11-25 质谱技能文之后的新稿；Gemini 4 Neon、量子算法、Genie 4 等为既有条目。
- Google Research 博客最新仍为 11-25 的社交推理文，已在昨日展开。
- Google Workspace Updates 列表无 11-24 MCP 公告之后的新智能体治理稿。blog.google/innovation-and-ai/ 栏目页未检出本窗口新研究长文。
- Meta AI Blog、Microsoft Research（仍为 11-16 TokenEconomizer）、microsoft.ai/news（仍为 11-23 Rocket）、Thinking Machines 博客（最新仍为 11-13 的 End-to-End 4-Bit Training）、x.ai/news 无本窗口新模型或方法帖。
- Hugging Face 11-26 置顶包括 NVIDIA 的 *[Building on Nemotron 3.5 Parse: Open Data, Fine-Tuning, and Faster Inference](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin)*（已打开正文）：先 SFT 再以 GRPO 做 RLVR。文中对照用的是开发检查点而非最终发布模型：循环输出从 126 页降到 29 页（约少 77%），触到 9,000 token 上限的从 185 降到 35，整体分从 66.24 到 71.38（表格 +5.18、图表 +4.15），并开源约 9.98M 张合成图表、1M 张合成表格、7.9M 页多语 OCR 数据。属方法与数据发布，见 inbox，不单独成篇。同日 ggml-org 的 llama.cpp AMD 基准看板是本地推理性能测试工具，与本简报方向关系弱，不展开。11-26 的 *[Swarms, Flocks, Gangs](https://huggingface.co/blog/training-swarms)* 是多智能体训练系列的教学开篇，不是新方法结果，见 inbox。
- 周四新稿中与近日权重空间编程相邻的有 *Scalpel and Brush*（[arXiv:2611.33426](https://arxiv.org/abs/2611.33426)，已打开摘要页）和 *Do We Really Need an LLM for Weight-Space Programming?*（[arXiv:2611.34612](https://arxiv.org/abs/2611.34612)，已打开摘要页），不展开，见 [language-models-rewrite-own-weights.md](language-models-rewrite-own-weights.md)。另有 MedSkill-E²（[arXiv:2611.34250](https://arxiv.org/abs/2611.34250)）：技能「启用但使用不足」的平均差距 **43.94** 个百分点，进化后自主使用准确率提高 **33.33–55.17** 个百分点；SPLICE（[arXiv:2611.34777](https://arxiv.org/abs/2611.34777)）：长程智能体全失败 group 上，比 GRPO 高 **2.8–9.8** 个百分点；CARE-OPD（[arXiv:2611.34756](https://arxiv.org/abs/2611.34756)）：SWE-bench Verified **59.5%**，相对异步在线 on-policy 蒸馏端到端训练时间少 **45%**、环境动作少 **44%**；EgoUseBench（[arXiv:2611.34466](https://arxiv.org/abs/2611.34466)）：在线第一人称设定的平均成功率比普通计算机使用低 **26.3** 个百分点；REE（[arXiv:2611.34646](https://arxiv.org/abs/2611.34646)）：100 道科研改进题上，Claude Opus 5.5 / GPT-6.1 Sol 分别在 **86% / 81%** 的题目上超过可比条件下的专家起点解。以上均见 inbox，不单独成篇。
