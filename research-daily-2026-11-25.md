# 每日科研简报归档（2026-11-25）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-25（北京时间）
- Nature: 周二 arXiv 新场已公布（页面标注 Showing new listings for Tuesday, 24 November 2026）；实验室窗口主要是 OpenAI 11-24 的两篇科学稿。仅记录实际打开过的来源
- Coverage: 本批打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Showing new listings for Tuesday, 24 November 2026；新稿分别为 220、131、172、26、17）。交叉与替换条目的准确计数本批未从列表页可靠解析，故不写入。Hugging Face Papers 的 date=2026-11-24 已打开作为浏览，条目来源仍以 arXiv 新稿列表为准。实验室打开了 OpenAI News / Research 列表与两篇 11-24 正文（蛋白质设计、用 Astra 搜寻系外行星），Anthropic Newsroom / Research，DeepMind 博客列表，Google AI 栏目页与 RSS、Google Research Blog 列表，Meta AI Blog，Microsoft Research Blog，microsoft.ai/news，Hugging Face Blog 列表，Thinking Machines News，以及 x.ai/news。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。截至本批写入时，当日 @dotey 早批尚未形成 sources/2026-11-25.md，未见需要避开的高度重复条目；与昨日早批「Qwen3.5 自改权重」同属权重空间编程的周二新稿 *Don't Train It, Write It*（arXiv:2611.28483）只一句带过，见 language-models-rewrite-own-weights.md。

## 重要条目

### OpenAI：GPT-6 系列展现内在蛋白质设计能力
- Source: [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)（2026-11-24；已打开正文。文中提到预印本《GPT-6 as a Universal Foundation Model for Protein Biology: Beyond Specialized Models》，本批未打开单独预印本或 PDF）
- 主题笔记：[openai-gpt6-protein-design.md](openai-gpt6-protein-design.md)
- 模型用推理和通用代码设计蛋白质形状与序列，生成阶段不调用专用生物学模型。与 Onava 的实验室测试中，322 个基于 GPT-6.2 三维设计的 minibinder 有 **35** 个（**10.9%**）结合，五个靶点均有阳性；按已有结构重写序列、以及抗体结合环再设计也看到结合。候选筛选仍用 Boltz-2、OpenDDE、ESMFold2、SolubleMPNN 等专用模型。作者写明尚未证明可零样本、端到端独立生成全新 minibinder；完整结构预测仍明显落后（内部模型平均分 **0.38**，相对 ESMFold2 的 **0.93**）。结合不等于特异性或药用活性。详见笔记。

### AutoPILOT：实时游戏里，harness 如何把模型输出变成持续动作（arXiv:2611.28202）
- Source: [AutoPILOT: A Visual Agent Harness for Real-Time Gameplay](https://arxiv.org/abs/2611.28202)（周二新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[autopilot-afk-bench-arxiv-2026-11-25.md](autopilot-afk-bench-arxiv-2026-11-25.md)
- 一次模型调用可发出原子动作、开环宏，或写出继续看着画面玩的闭环控制器。作者同时发布 AFK-Bench（120 个浏览器游戏，可实时或暂停时钟）。GPT-6.1 Sol、相同预算下，实时成功率 AutoPILOT **68.6%**、VISTA **38.3%**；GameWorld 上 AutoPILOT 实时仍 **80.0%**，VISTA 从暂停时的 **84.1%** 降到 **42.9%**。摘要称约用五分之一 API 费用达到 VISTA 的最终成功率。

### 语言模型 harness 可以成为组合泛化器（arXiv:2611.28298）
- Source: [Language Model Harnesses can be Compositional Generalizers](https://arxiv.org/abs/2611.28298)（Alex L. Zhang、Souradip Chakraborty、Omar Khattab；周二新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[lm-harnesses-compositional-generalizers-arxiv-2026-11-25.md](lm-harnesses-compositional-generalizers-arxiv-2026-11-25.md)
- 训练把上下文外置的神经符号 harness（如 RLM），使每次语言模型观察局部在分布内。只在短任务上训练可泛化到 **2–64×** 更长的任务；用合成替代环境训练出的 RLM-27B，在同一 harness 内使 Qwen3.8-27B 在 CTC-Bench、ExpertLongBench 等套件上平均提高 **26.9%**，推理大约少用 **2×** token。文中给出代码仓库，本批未打开。

### 工具失败时，智能体常常默默编造（arXiv:2611.28341）
- Source: [When Tools Fail, Agents Fabricate](https://arxiv.org/abs/2611.28341)（CMU；周二新稿，NeurIPS 2026 workshop；已打开摘要页，未打开 PDF）
- 主题笔记：[when-tools-fail-agents-fabricate-arxiv-2026-11-25.md](when-tools-fail-agents-fabricate-arxiv-2026-11-25.md)
- 在真实文件系统 / SQLite / HTTP / 受限 shell 上做故障注入。恢复正确率约 **19–68%**，**6–26%** 的故障运行以自信编造收场；返回部分数据时编造最高约 **38%**。机制是第一次接触故障数据时的沉默摄入。verification-first Monitor 被称可改善，摘要未给出具体百分点。

## 实验室动态核验（未单独成条）
- OpenAI News / Research 11-24 新增蛋白质设计文（已展开）以及 [Searching for distant planets with Astra](https://openai.com/index/searching-for-distant-planets-with-astra/)（已打开正文）：OpenAI 工程师 Kevin Bond 用 Codex 检索约 10 万颗开普勒恒星的公开光变曲线，程序标出 200 多个信号（含 10 个已知行星），其中 KIC 5689121（约每 13.8 天一沉，若为行星直径约 2.4 倍地球）和 KIC 6691030（约每 4.8 天，小于海王星）由 SETI Institute 的 Vishal Gajjar 独立复核到同样信号；Ethan Byrd 用 Astra 分析约 1900 万颗恒星，初筛 49 个候选，最强的一个已交给 TESS 团队等待进一步分析，另有两个待提交。博文写明确认可能需要数月到数年，这些还不是已确认行星。属科学应用报道，见 [inbox/2026-11-25.md](inbox/2026-11-25.md)。Shirudo、Perplexity and Intelligence、MedChemBench 等为既有条目。
- Anthropic Newsroom 置顶仍为 11-09 的 Claude Fable / Mythos 5.2；页面出现「November 25, 2026」字样，但未见对应的新稿条目。Research 栏目最新仍为 11-23 的《Working with AI》，已在昨日展开。
- DeepMind 博客列表置顶仍为 Gemini 4 Neon、昨日已展开的量子算法文、Genie 4 等，无本窗口新方法帖。
- Google AI RSS 与栏目页、Google Research Blog 列表最新仍为 11-23 的文件切片与 DeepCrossAttention，已在昨日写入。
- Meta AI Blog、Microsoft Research（仍为 11-16 TokenEconomizer）、microsoft.ai/news（仍为 11-23 Rocket）、Thinking Machines News（最新仍为 11-20 Inkling 2 Mini）、x.ai/news 无本窗口新模型或方法帖。
- Hugging Face 官方博客 11-24 置顶为 *Microduck Obstacle Avoidance: A Sim2Real Workflow with Isaac Lab and Newton*，属机器人避障 / 仿真到真实，不在本简报范围，未打开正文。
- 周二新稿中与昨日 @dotey 早批「Qwen3.5 自改权重」（arXiv:2611.21885）相邻的还有 *Don't Train It, Write It*（[arXiv:2611.28483](https://arxiv.org/abs/2611.28483)，已打开摘要页）：是智能体往另一个模型的权重里写入新能力，不是同一篇，不展开。另有 *Don't Sleep, Keep Watch*（[arXiv:2611.28947](https://arxiv.org/abs/2611.28947)）：用 0.8B 的 System-1 监视器做主动感知，摘要称在 OSWorld-Verified 上把非推理时间减少 **33%**、浪费时间占比从 **16.3%** 降到 **7.7%**，成功率相当；*Tool-to-Self*（[arXiv:2611.28564](https://arxiv.org/abs/2611.28564)）把视觉工具当作可逐渐撤掉的训练脚手架；*Measuring and Teaching Language Model Agents to Act on Delayed Consequences*（[arXiv:2611.28158](https://arxiv.org/abs/2611.28158)）发布 90 天批发模拟器 SMB Bench，16 个前沿模型里只有 3 个超过固定采购规则；*CUA-SEE*（[arXiv:2611.30962](https://arxiv.org/abs/2611.30962)）讨论计算机使用智能体的自演化评测环境，并对 OSWorld 核心应用做了「现有任务覆盖软件功能分类不到 20%」的审计。以上均见 inbox，不单独成篇。
