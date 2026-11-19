# 每日科研简报归档（2026-11-19）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-19（北京时间）
- Nature: 11-18 实验室模型/测量更新，叠加 arXiv 周三场论文；仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 已切换为 Wednesday, 18 November 2026（cs.LG 新稿 107、cs.CL 60、cs.AI 109、stat.ML 5；交叉与替换分别为 104 / 147、42 / 60、150 / 142、13 / 24）。Hugging Face Papers 的 `?date=2026-11-18` 已打开，未作为独立依据。实验室打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog 与 feed、Hugging Face Blog、Thinking Machines Connectionism、Microsoft AI 新闻列表、OpenAI 四篇 11-18 正文（科研加速报告、芯片设计、前沿风险管理、Codex sandbox；Newsroom 入口本次 HTTP 403，未作为列表依据）、Gemini 4 Neon 与 Genie 4 公告，以及 Microsoft Command Line 的 Agent Controls 公告。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。与当日 @dotey 早批高度重复的 Anthropic IPO、Jason Wei 加入 Mercor、GPT-6.2 提前测试解释，此处不展开，见对应笔记。

## 重要条目

### Google DeepMind 发布 Gemini 4 Neon
- Source: [Introducing Gemini 4 Neon](https://deepmind.google/blog/introducing-gemini-4-neon/)（2026-11-18，Koray Kavukcuoglu）；同文亦见于 [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)（已打开，内容一致）。文末指向的 model card 本批未打开。
- 主题笔记：[gemini-4-neon.md](gemini-4-neon.md)
- 定位为介于 Carbon（最难长程）与 Hydrogen（日常快速）之间、兼顾深度与效率的生产向模型。官方报价每百万 token 输入 **$3** / 缓存输入 **$0.15**（官方称 95% 折扣）/ 输出 **$15**，上下文 **100 万** token。官方给出的第三方或自报数字包括：Artificial Analysis Intelligence Index 在 xhigh 思考档 **61 分、总榜第 3**；Vals Index **第 2（70.9%）**，并称 Legal Research Bench 与 Tax Agent Bench 第 1；Agent Arena Index **1336 分、全球第 2**（4200+ 真实 Agent 会话），steerability 第 2；AutomationBench **56.3%**、Vending-Bench 2 **$16,843**（均自称第 1）；Terminal-Bench Science **70.5%**、RiemannBench **84.0%**、HLE-Diamond **71.3%**（自称科学/数学最好）；Coding Agent Index **58.6（第 1）**，Terminal-Bench 4.1 **65.2%**，FrontierCode 2.0 默认 high **46.2%**；SWE-sweep 在 mini-SWE harness **12.8%**、在 Antigravity **39.0%**。默认 high 档自称每任务费用比 Carbon 低 **32%**。数字均来自该公司公告，本批未核对第三方榜单原文。详见笔记。

### OpenAI《Research acceleration: The jagged frontier》
- Source: [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/)（2026-11-18）
- 主题笔记：[openai-research-acceleration-jagged-frontier.md](openai-research-acceleration-jagged-frontier.md)
- 内部测量更新：3 月至 10 月，估计需人类 2–4 小时的任务、无人干预成功率从 **23%** 升至 **46%**，4–8 小时任务从 **13%** 升至 **35%**；分项并不均匀（监控训练 run **79%**，启动训练 **35%**，写推理/服务栈代码 **25%**）。按 API 标价，10 月研究员日用量中位数 **$2,400**（较 9 月 **$1,500** 升 62%），90 分位 **$23,000**（较 **$11,000** 升 105%）。Agent workdays 从每人每天 **0.5** 增至 **5.7**（11 倍）。安全与对齐的记录工作周 1–9 月增加 **77%**，为各方向中绝对增量最大。数字均为 OpenAI 自评，详见笔记。

### 自我改进还差在「认出改进」，不只是提出改进（arXiv 周三场）
- Source: [Do LLM Agents Still Need to Be Told How to Self-Improve?（2611.23219）](https://arxiv.org/abs/2611.23219)、[Harnesses That Improve Themselves（2611.22299）](https://arxiv.org/abs/2611.22299)、[The Resolution Hypothesis（2611.23068）](https://arxiv.org/abs/2611.23068)、[Values Shape What Self-Improving Coding Agents Build（2611.23067）](https://arxiv.org/abs/2611.23067)（均为 11-18 挂牌）
- 主题笔记：[self-improving-agents-arxiv-2026-11-19.md](self-improving-agents-arxiv-2026-11-19.md)
- 本批打开了列表摘要，未打开 PDF。23219：在只给原语、算力预算和总目标、不规定改进环的游戏设定里，足够强的冻结 LLM 会自己组织学习程序，文本产物还能迁移到外部基准。22299（Google）：把可改的 harness 拆成四块，配合诊断–补丁–验证–部署；摘要称在 SWE-bench Lite 上，带门控的模块化进化优于提示反思和整包重写，且 token 花费更低，但未给出具体分数。23068：七种进化方法、六个模型、超过 **1000 万** 次 LLM 调用；作者认为瓶颈往往是评估噪声让选择不再优于随机，方法之间常见几个百分点的差距小于同方法两次独立运行之差。23067：把 Schwartz 高阶价值观写进持久指令，会改变编码 Agent 做出的算法形态；开放性提高留出集表现，保守性低于无价值观对照。详见笔记。

### 有前缀缓存时，加减上下文不一定更便宜（arXiv:2611.22238）
- Source: [Context Has a Price](https://arxiv.org/abs/2611.22238)（11-18 挂牌）
- 主题笔记：[context-has-a-price-prefix-caching.md](context-has-a-price-prefix-caching.md)
- 在 SWE-bench Verified、SWE-bench 与 Loc-Bench 上超过 **2 万** 次开源模型运行，把未缓存输入、缓存输入和输出 token 分开记账。主实验里，检索到的代码让读/搜命令减少 **18–34%**，但在缓存输入为未缓存价十分之一时，费用上升 **33–42%**，且没有可测的解题率提升。删除旧观察在无缓存折扣时可省 **19–36%**，有十分之一折扣时反而贵 **38–116%**。更短的提示也不保证更便宜，因为 Agent 可能改用更多步。

### Ambient SFT：用高温分布匹配做数据更省的微调（arXiv:2611.23229）
- Source: [Ambient LLMs: Data-Efficient Supervised Fine-tuning via Temperature Matching](https://arxiv.org/abs/2611.23229)（11-18 挂牌）
- 主题笔记：[ambient-sft-temperature-matching.md](ambient-sft-temperature-matching.md)
- 冻结的预训练模型当噪声教师，要求微调后模型在高温下的条件分布与预训练模型对齐。温度 (T\to\infty) 退回普通 SFT，(T=1) 相当于知识蒸馏。摘要称在领域适应、指令微调与推理上优于标准 SFT，平均相对提升最高约 **21%**。未见代码仓。本批打开了列表摘要，未打开 PDF。

### 语言模型可以不靠梯度改写自己的权重（arXiv:2611.21885）
- Source: [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885)（11-18 挂牌）
- 主题笔记：[language-models-rewrite-own-weights.md](language-models-rewrite-own-weights.md)
- 摘要称 27B 模型只凭推理、不使用梯度，在自己的权重上提交编辑：在预先固定的 490 道未见题上准确率提高 **6.6** 个百分点；前八轮只在自测支持时提交，准确率只升不降。损坏副本在文本数学上定位并改写矩阵后，六个未见图像基准从 **7%** 升到 **70%**（相当于未损坏模型的 **83%**）。同一家族里 2B 做不出编辑，4B 与 9B 会改坏自己。本批只打开了列表摘要，未打开 PDF 或复现材料，数字均来自摘要，未独立核对。

## 实验室动态核验（未单独成条）
- Anthropic Newsroom 11-18 新帖是 [IPO 定价 $83](https://www.anthropic.com/news/anthropic-prices-initial-public-offering)，已由当日 @dotey 早批写入 [anthropic-ipo-s1-filing.md](anthropic-ipo-s1-filing.md)。Research 栏目最新仍为 11-17 的黑洞物理与 11-16 的 CVD 窗口更新。页面「Latest news」日期栏显示 November 19, 2026，只是当天日期。Cyber Verification Program 条目的 `_updatedAt` 为 11-18，但卡片发布日期仍为 Oct 6, 2026，本批不作为新方法帖展开。
- DeepMind RSS 11-18 还有 [Genie 4 is now available](https://deepmind.google/blog/genie-4-is-now-available/)（已打开正文）：面向合格 Google AI Ultra 用户的 Project Genie 更新，含 Genie 4（可中途改提示、首次带实时原生音频）、Genie 3 会话延长至 3 分钟（原 60 秒）、Project Genie agent 与社区画廊。属世界模型产品发布，见 inbox。文中提到的 Genie 4 research overview 本批未打开。
- Google AI RSS 在 Neon / Genie 之外，窗口内没有新的模型或方法帖；最新其他条目仍是 11-17 的 AlphaGenome 科普转载。Google Research Blog 最新仍为 11-13 的 Antigravity /teamwork。Meta AI Blog、Thinking Machines Connectionism 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的「Building an accounting team with Grok Bot」，未打开正文。
- Microsoft Research 最新仍为 11-17 健康主题播客与 11-16 的 TokenEconomizer（前两日已记）。Microsoft AI 新闻列表置顶仍为 11-17 Ignite 模型组。同日打开了 [Agent controls](https://commandline.microsoft.com/introducing-agent-controls-an-enterprise-control-plane-for-agent-behavior/)（2026-11-18）：Azure 托管的 Agent 运行时策略服务，基于开源 ACS 与 Agent Hooks，可用分类器、LLM judge 与 Rego 规则；属企业治理产品，见 inbox。
- Hugging Face 官方博客列表已打开；页面上 11-18 还有若干社区帖（如 DaisyRose-27B、预测微调时间等），本批未打开正文，不展开。
- OpenAI 同日还打开了 [Advancing chip design with OpenAI models](https://openai.com/index/advancing-chip-design-with-our-models/)（与 AMD 合作，自称相对已充分优化的旗舰 GPU IP 基线最多 **14%** PPA 提升，部分改动已进入最近一次流片）和 [Managing frontier AI risk](https://openai.com/index/managing-frontier-ai-risk/)（安全案例、必要时暂停内部训练或扣住如 GPT-6.1 Astra 的发布）。二者见 inbox，不单独成篇。检索还出现 Le Figaro 合作、Codex sandbox 之外的产品/状态页，Figaro 合作属出版商业协议，未作为科研条目展开。
- 同场还打开了 JET（2611.22539）、SkillBuffBench（2611.22017，评测仍在进行、摘要尚未给结果）等列表摘要，写入 inbox，不单独成篇。
