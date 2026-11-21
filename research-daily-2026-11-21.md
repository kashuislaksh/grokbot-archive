# 每日科研简报归档（2026-11-21）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-21（北京时间）
- Nature: 11-20 实验室公告（Hugging Face harness adapters、OpenAI MedChemBench）叠加 arXiv 周五场论文；并补记昨日窗口可能漏掉的 Google Developers Tunix 教程。仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 已切换为 Friday, 20 November 2026（cs.LG 新稿 119、cs.CL 64、cs.AI 109、stat.ML 14；交叉与替换分别为 94 / 146、32 / 65、143 / 148、13 / 31）。Hugging Face Papers 的 `?date=2026-11-20` 已打开，未作为独立依据。实验室打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog、Microsoft AI 新闻列表、Hugging Face Blog、Thinking Machines Connectionism，以及 OpenAI News / Index / Research 列表与 MedChemBench 正文。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。与当日 @dotey 早批高度重复的 alphaXiv《A Society of AI Scientists》、GPT-6.2 Sol 使用观感，此处不展开，见对应笔记。

## 重要条目

### Hugging Face：在真实 Agent harness 里为 Qwen3.8-27B 训练 LoRA 适配器
- Source: [Introducing harness adapters](https://huggingface.co/blog/harness-adapters-at-scale)（页面标注 Published November 20, 2026；Lewis Tunstall 等；已打开正文）
- 主题笔记：[huggingface-harness-adapters.md](huggingface-harness-adapters.md)
- 冻结基座，分别在 pi、Hermes Agent、OpenCode 里用 GRPO 训 LoRA，也可把三个适配器合成一个 super-adapter。介绍中的例子：pi + Terminal-Bench 2.1 从 **39%** 提到 **55%** pass@1，平均 token 从 **2.9K** 降到 **1.5K**。完整评测（thinking off、每题一次）里，SWE-bench Pro 最难 51 题上 pi 从 **39.2%** 到 **64.7%**（+**25.5**，15 题新解出、2 题丢失，p = 0.002），hermes **29.4%→43.1%**，opencode **35.3%→51.0%**；Terminal-Bench 2.1 全 89 题上 pi +**16.3**、hermes +**14.1**、opencode +**6.0**。双方都做对的题，工具调用减少约一半到七成。换到 AutomationBench（300 题、另一套 agent loop）后，与基座的差距基本在噪声里。数字均为博文自评。详见笔记。

### OpenAI 发布 MedChemBench：测模型能否根据实验证据比较化合物
- Source: [Can AI help scientists identify promising drug candidates?](https://openai.com/index/introducing-medchembench/)（2026-11-20，OpenAI；已打开正文）
- 主题笔记：[openai-medchembench.md](openai-medchembench.md)
- **99** 题，来自 **117** 篇论文和专利、**761** 个分子结构，评结构复原、证据推理、化合物选择和数值性质预测。xhigh 设置下 GPT-6.2 Astra 得到 **84.5%** 可用分数，GPT-6 Astra **83.3%**，GPT-6.1 Sol **82.0%**，GPT-5.6 Sol **58.2%**。Astra 在结构分量上 xhigh 为 **95.4%**，选择和数值预测大约只有一半分数。文中写明：这不能说明模型能发现新药或改进实验室决策；无法排除对已发表来源的事先接触；每次作答是无工具、无反馈的单次尝试。同期有[预印本 PDF](https://cdn.openai.com/pdf/09c4ec60-a32e-4652-837b-1811368a3bb0/medchembench-paper.pdf)，本批未打开。详见笔记。

### 纯文本日志加 grep，也可以做长程 Agent 记忆（arXiv:2611.25123）
- Source: [Forget Freely, Grep Later](https://arxiv.org/abs/2611.25123)（Yang、Shi、Zhao；11-20 挂牌。本批打开了列表摘要和摘要页，未打开 PDF）
- 主题笔记：[grepmem-agent-memory-arxiv-2026-11-21.md](grepmem-agent-memory-arxiv-2026-11-21.md)
- GrepMem 只保留一份追加写入的纯文本历史，再用正则搜索按需召回，不建向量索引、不做摘要。作者用强化学习在五种上下文管理策略下训练 Qwen3.5-9B。摘要称在 ContextBench 上达到 **95–97%** 准确率，有损基线最多 **21%**；在 BCP-Multi 上比 SUPO 的摘要方法高 **8.8** 个百分点，并处在五件评测的准确率–token 成本 Pareto 前沿。摘要页提到 Code 与 Interactive Demo，本批未解析到可点击的仓库地址。详见笔记。

### LLM judge 的具体知识几乎传不走，类别偏见会传走（arXiv:2611.25191）
- Source: [Blind Spots Travel, Knowledge Stays Home](https://arxiv.org/abs/2611.25191)（Yue、Vance；11-20 挂牌。本批打开了列表摘要和摘要页，未打开 PDF）
- 主题笔记：[llm-judge-rl-blind-spots.md](llm-judge-rl-blind-spots.md)
- 在 **814** 次 RL 中，教 7–8B 模型闭卷作答或弃权。摘要称：judge 对单题对错的知识补不到新题（相对「采样 32 次、意见不一致就弃权」，大约每一百题才多改对一题）；但若训练时把 12 道「前政权首都」里的 11 道正确答案判错，模型会在新题上拒答 **98%** 的这类首都——把「我不知道」堵住后仍能答对 **94%**。不用 judge、只奖励与自身未训练采样多数一致的答案，就能拿到标准答案的奖励并保住该类别。代码：[liyu2195/blind-spots-travel](https://github.com/liyu2195/blind-spots-travel)。详见笔记。

### 冻结策略、只演化 harness，声称能收回权重更新的大部分收益（arXiv:2611.25380）
- Source: [Beyond Weight Updates: Evolving Agent Harnesses for Domain Specialization](https://arxiv.org/abs/2611.25380)（BoHao Chen；11-20 挂牌。本批打开了列表摘要和摘要页，未打开 PDF）
- 用 GEPA 做外环，演化系统提示、工具 schema、skill 库和规划支架，权重保持冻结。在 Codev（类 Claude Code 的编码 agent）上评估 SWE-bench Verified、OfficeBench 与 Terminal-Bench。摘要称权重更新单路最强，harness 演化能以小得多的算力收回其中大部分收益，两条路一起最好；并分析 SFT 专项化会缩短推理链、增加截断，而 harness 适配器从结构上避开这一点。列表摘要和摘要页都未给出具体分数，故不单独成篇，见 inbox。代码：[bhaochen/harvo](https://github.com/bhaochen/harvo)。主题上可与昨日 [GUARD / ARISE](guard-arise-harness-rsi.md) 对照。

## 实验室动态核验（未单独成条）
- OpenAI News / Index / Research 在 MedChemBench 之外，窗口内无更新。Performance Factory 已在昨日简报展开。
- Anthropic Newsroom 页眉日期是 11-21，置顶研究/模型公告仍是 11-09 的 Fable / Mythos 5.2；Research 栏目最新仍为 11-17 的黑洞物理与 11-16 的评测更新。
- DeepMind 博客与 RSS 最新仍为 11-18 的 Gemini 4 Neon 与 Genie 4，窗口内无更新。
- Google AI RSS 在 11-20 17:00 UTC 增加 [Watch Duty 用 Gemini 加快山火告警](https://blog.google/company-news/outreach-and-initiatives/google-org/watch-duty-gemini-tool/)：属公益应用稿，本批只打开了 RSS 条目，未打开正文，不展开。Google Research Blog 11-20 有 [How Google Duplex evolved to also call businesses for you in Gemini](https://research.google/blog/how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini/)（已打开正文，Yossi Matias、Yaniv Leviathan、Janet Zhou）：回顾十年电话对话架构，并写明本周把 Duplex 写入 Gemini App 的 Tasks，可用 Gemini 4 Hydrogen / Neon 处理更完整的现实任务。属产品与架构回顾，见 inbox。
- 补记昨日未列入的 Google Developers 帖：[Multi-Turn Agentic Reinforcement Learning with Tunix and Gemma 4 on Google TPUs](https://developers.googleblog.com/multi-turn-agentic-reinforcement-learning-with-tunix-and-gemma-4-on-google-tpus/)（2026-11-19，Wei Wei；已打开正文）。在单机 Cloud TPU v6e-8 上用 Tunix 的 agentic GRPO 训 Gemma 4 E2B-it 玩 Plane Strike：未训练胜率 **9.4%**（平均 **22.44** 次打击），100 步后胜率 **95%**、平均约 **16** 次。属官方教程，代码见 [windmaple/planestrike-gemma4-rl](https://github.com/windmaple/planestrike-gemma4-rl)，见 inbox。
- Meta AI Blog、Thinking Machines Connectionism、x.ai/news 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的会计团队帖，未打开正文。
- Microsoft Research 最新仍为 11-16 的 TokenEconomizer。Microsoft AI 新闻列表置顶仍为 11-17 Ignite 模型组。
- Hugging Face 官方博客列表已打开；除上述 11-20 的 harness adapters 正文外，11-18 社区帖本批仍未作为独立依据展开。
- 同场还打开了若干列表摘要，写入 inbox，不单独成篇：Budget Internalization（[2611.26172](https://arxiv.org/abs/2611.26172)，固定 rollout 上限的 RLVR 会把上限内化，预算附近超过基座、更大预算反而不如基座；截断轨迹上的 SFT 也会出现，作者认为不是 RL 独有）、AutoMaster（[2611.26510](https://arxiv.org/abs/2611.26510)，相对「只用成功但未引导的教师轨迹做 SFT」均分高 **1.42–8.99** 个百分点）、CARE（[2611.25292](https://arxiv.org/abs/2611.25292)，数学三项上 C@5 从 **0.8%** 到 **42.4%**）、TwinLab-Bench（[2611.26248](https://arxiv.org/abs/2611.26248)，52 个真实实验室数字孪生任务，最强 Claude Fable 5.2 均分仅 **45.0**；与当日 @dotey 早批的 alphaXiv 报告主题相邻，不重复展开那份报告）、How Much Should an Agent Remember（[2611.26361](https://arxiv.org/abs/2611.26361)，IBM 部署经验，DeepSeek-V3.2 用全部 191 条 guideline 时任务完成 +**9.5**、情景完成 +**16.1**）、Physics of Language Models Part 4.2（[2611.24963](https://arxiv.org/abs/2611.24963)，手稿今日挂牌，但摘要写明结果、配方和代码自 2025-12-09 已公开；8B 上 Canon 层自称可节省约 **30%** 预训练 token 达到同样 MMLU）。
