# 每日科研简报归档（2026-11-28）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-28（北京时间）
- Nature: 周六无新的 arXiv 场次。已打开的 /list/*/new 仍显示 Thursday, 26 November 2026，与昨日简报同一场；/list/cs.LG/recent 的日期轴为 Thu 26、Wed 25、Tue 24、Mon 23、Fri 20，没有 Fri 27。arXiv [Availability of submissions](https://info.arxiv.org/help/availability.html)（已打开）写明投稿通常在周日到周四公布，周五、周六无公告；2026 假期名单含 Thursday 2026-11-26，但周四场已在昨日挂牌。本批以实验室核验为主，并补记昨日周四场中未展开、且数字清楚的智能体评测，以及 11-24 因只核验 Connectionism、未打开 News 栏目而漏掉的 Thinking Machines / Mantic 博文。仅记录实际打开过的来源
- Coverage: 再次打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（仍为 Thursday, 26 November 2026；新稿分别为 143、74、77、14、9；交叉与替换与昨日一致：cs.LG 128 / 148，cs.CL 42 / 61，cs.AI 171 / 150，stat.ML 17 / 24，cs.MA 10 / 9；总条目 419、177、398、55、28）。Hugging Face Papers 的 date=2026-11-27 已打开作为浏览，用来发现昨日未展开的周四稿，条目来源仍以 arXiv 摘要页为准。实验室打开了 OpenAI News / Research / Index，Anthropic Newsroom / Research，DeepMind 博客列表与 RSS，Google Research Blog 列表与 11-23 的 DeepCrossAttention 正文，Google Workspace Updates 列表，blog.google/innovation-and-ai/ 栏目页及其 RSS，Google Developers Blog 列表，Meta AI Blog，Microsoft Research Blog，microsoft.ai/news（重定向至 microsoft.ai/blog），Hugging Face Blog 列表，Thinking Machines 的 Connectionism 博客与 News 列表及 11-24 预测智能体正文，以及 x.ai/news。也打开了 arXiv 可用性说明页。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已入库（Electronics 101、Ryo Lu《the race is not inevitable》、Antigravity 桌面端自动压缩、Open Artifact 平替 Claude Design），与本简报条目无高度重复，不必避开展开。

## 重要条目

### Thinking Machines × Mantic：训练可扩展的预测智能体
- Source: [Training a Scalable Forecasting Agent](https://thinkingmachines.ai/news/training-a-scalable-forecasting-agent/)（2026-11-24；已打开正文）
- 主题笔记：[thinking-machines-mantic-forecasting-agent.md](thinking-machines-mantic-forecasting-agent.md)
- 在 Tinker 上对 Inkling 2 Small 做端到端智能体后训练。官方自评：200 道持出数值题上与 Claude Fable 5.2（medium）大致相当，单次预测便宜约 **15** 倍。公开可用题过滤后约 **3.9k**，另生成约 **45,000** 道合成题；用点时工具和带参考预测的混合奖励做 RL。数字均为官方自评。详见笔记。

### OS-Omni：跨平台长程计算机使用基准（arXiv:2611.34232）
- Source: [OS-Omni: Benchmarking Generalist Computer-Using Agents on Long-Horizon Workflows Across Platforms](https://arxiv.org/abs/2611.34232)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[os-omni-cua-benchmark-arxiv-2026-11-28.md](os-omni-cua-benchmark-arxiv-2026-11-28.md)
- v1 覆盖 Windows / Ubuntu / macOS / iOS / Android / Web，每平台 **48** 题，另加 **12** 条桌面+安卓跨平台流程。人机研究平均 **67.54** 步，对照 OSWorld 参考 **15.0** 步。最强 Claude Opus 5.5 平均成功率 **68.5%**，落后人类参考 **77.3%** 约 **8.8** 个百分点；Linux 上前沿模型超过人类，iOS 和 macOS 上落后超过 **25** 个百分点。详见笔记。

### 用代码做视觉推理：编码智能体目前比视频模型更可靠（arXiv:2611.34813）
- Source: [Solve Vision with Code: Coding Agents Are Stronger Visual Reasoners Than Video Models](https://arxiv.org/abs/2611.34813)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[solve-vision-with-code-arxiv-2026-11-28.md](solve-vision-with-code-arxiv-2026-11-28.md)
- 在 VBVR-Pro-Bench 的 **500** 题上，编码智能体写程序渲染答案视频，与视频生成模型共用同一首帧、提示和规则评判器。Codex + GPT-6 Astra **0.923**，Claude Code + Fable 5.1 **0.894**，Gemini CLI + Gemini 3.1 Pro **0.893**，各自比最强视频模型高出 **0.22** 以上；开源最好的 GLM-5 为 **0.572**。详见笔记。

### DRBench Pro：专业深度研究智能体的知识覆盖基准（arXiv:2611.34852）
- Source: [DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents](https://arxiv.org/abs/2611.34852)（周四新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[drbench-pro-arxiv-2026-11-28.md](drbench-pro-arxiv-2026-11-28.md)
- **144** 题、**24** 个领域、**44,102** 条结构量规，主评知识广度与深度（几何平均为整体覆盖）。16 个深度研究智能体里，最好的整体覆盖为 **57.04%**。摘要称量规与人工标注接近。详见笔记。

## 实验室动态核验（未单独成条）
- OpenAI News / Research / Index 列表置顶仍为 11-24 的蛋白质设计与 Astra 寻行星，无本窗口新方法或新模型稿。
- Anthropic Newsroom 页眉日期为 November 28, 2026，置顶研究/模型公告仍为 11-09 的 Claude Fable / Mythos 5.2，其后可见 11-20 IPO 交割等已有条目，未见对应的新研究稿。Research 栏目最新可见 11-25 的 Migrating our Messages API to Rust（工程迁移，本批只在列表页见到标题与日期，未打开正文）和 11-23 的 Working with AI（访谈/经济栏目，未打开正文），均不作为方法更新展开。
- DeepMind 博客列表与 RSS 最新仍为 11-24 的质谱技能文与 11-23 的量子算法智能体文，已在此前简报展开；其后无新稿。
- Google Research Blog 最新仍为 11-25 的社交推理文（已在 11-26 简报展开）。11-23 有 [Supercharging transformer residual connections](https://research.google/blog/supercharging-transformer-residual-connections/)（已打开正文，Kyriakos Axiotis、Thomas Fu）：介绍 DeepCrossAttention（DCA），称用可学习权重和深度方向的交叉注意力动态组合先前各层输出，以减轻传统残差的信息稀释；博文写在参数几乎不增加的情况下，最多约 **三倍** 速度达到同等质量，并在 LM1B / C4 上最多用约 **五分之一** 训练步数达到标准 Transformer 的表现。属架构博文，日期已过数日，见 inbox，不单独成篇。文中指向 ICML 2025 论文及 PDF 链接（含 https://arxiv.org/pdf/2603.15031），本批未打开 PDF。
- Google Workspace Updates 列表 11-27 有 Weekly Recap：可见 Chat 中智能体/应用消息支持表格与标题、Meet 网页端 1080p，以及此前 11-24 已报过的 MCP / CLI / 用量档与管理策略复述。本批只读了列表页摘要，未单独打开 weekly recap 全文，属产品汇总，不展开。
- blog.google/innovation-and-ai/ 栏目页与 RSS 最新仍为 11-20 的 Watch Duty 公益应用稿，无本窗口新研究长文。Google Developers Blog 列表最新可见 11-24 的 Agent Retrieval / SearchDocuments 与 11-23 的 Semantic governance policies 产品帖；其中治理政策文已在 11-23 简报打开，本批未再打开这两篇正文。
- Meta AI Blog、Microsoft Research（仍为 11-16 TokenEconomizer）、microsoft.ai/news（仍为 11-23 前后既有条目）、Thinking Machines Connectionism（最新仍为 11-13 的 End-to-End 4-Bit Training）、x.ai/news（最新仍为 11-16 的会计团队帖）无本窗口新模型或方法帖。本批额外打开了 thinkingmachines.ai/news，因而补上上述 11-24 预测智能体文。
- Hugging Face 官方博客列表 11-27 置顶为 Taking Trainium3 to the Track: Generating Videos with LTX-2.5，属 AWS Neuron / 视频生成合作稿，本批只在列表页见到标题与日期，未打开正文，与本简报方向关系弱，不展开。11-26 的 Nemotron 3.5 Parse、Swarms 开篇和 llama.cpp AMD 看板已在昨日处理。

周四新稿中本批补打开摘要页并写入 inbox、不单独成篇的还有：Stable Gated DeltaNet-2（[arXiv:2611.34051](https://arxiv.org/abs/2611.34051)），约 1.6B 模型、相对 GDN-2 把 128K 平均 RULER 提高 **6.80** 分，混合设定下九项下游平均准确率提高 **0.62** 分；Revisiting LLMs as Context Engineers（[arXiv:2611.30494](https://arxiv.org/abs/2611.30494)，Submitted 23 Nov，属补记），8B 量级上没有单一 LCE 方法在所有任务上胜过包括 CoT 在内的基线，收益与失败模式多样性呈负相关（r = -0.5，p ≤ 0.05）；When an AI agent makes a mistake in a database（[arXiv:2611.30483](https://arxiv.org/abs/2611.30483)，Submitted 23 Nov，属补记），预注册研究，Layer A 无模型的 22 种典型失误与多引擎权限/恢复臂，Layer B 为 4B–12B（另加一个约 3B 激活的 35B MoE）工具调用智能体在九类引擎上的 9,468 次试验；七条预注册假设中三条达到判定规则（其中两条在很大程度上由实验臂的构造得到），四条未达到；Boundary-Aware Policy Learning（[arXiv:2611.32238](https://arxiv.org/abs/2611.32238)，Submitted 24 Nov，已打开摘要页），在 RoboTwin 2.0 与 RoboDojo 上比最强基线高 **26** 个百分点以上，随机化 RoboTwin 2.0 场景成功率 **98.4%**，并称 API 成本与执行时间分别少 **41.3%** 和 **37.5%**。
