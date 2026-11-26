# 每日科研简报归档（2026-11-26）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-26（北京时间）
- Nature: 周三 arXiv 新场已公布（页面标注 Showing new listings for Wednesday, 25 November 2026）；实验室窗口主要是 11-25 的 DeepMind 质谱技能文与 Google Research 社交推理评测博文。仅记录实际打开过的来源
- Coverage: 本批打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Showing new listings for Wednesday, 25 November 2026；新稿分别为 144、74、102、9、7）。交叉与替换条目的准确计数已从列表页标题读出（cs.LG 交叉 89、替换 158；cs.CL 交叉 52、替换 67；cs.AI 交叉 198、替换 147；stat.ML 交叉 16、替换 20；cs.MA 交叉 11、替换 11），但取舍仍以各科新稿为主。实验室打开了 OpenAI News / Research 列表（无本窗口新稿），Anthropic Newsroom / Research，DeepMind 博客列表与 11-25 质谱技能正文，Google Research 博客列表与 11-25 社交推理正文及对应预印本摘要，Google Workspace Updates 的 11-24 MCP 公告，Meta AI Blog，Microsoft Research Blog，microsoft.ai/news，Hugging Face Blog 列表与 Allen Institute 的 11-25 访谈文，Thinking Machines 博客列表，以及 x.ai/news。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已写入 sources/2026-11-26.md：其中 Anthropic MCP Skills / Tasks / Elicitation 已单独成篇，本简报只一句带过，见 claude-mcp-skills-tasks-elicitation.md。

## 重要条目

### DeepMind：Mass Spec Skills for Google Antigravity
- Source: [From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity/)（2026-11-25；已打开正文）
- 主题笔记：[deepmind-mass-spec-skills-antigravity.md](deepmind-mass-spec-skills-antigravity.md)
- 把 SIRIUS、MAGMa、MetFrag 等社区工具接到 Antigravity。100 张公开库内有参考谱的 tandem 质谱上，无网络无技能时 Gemini 3.8 Flash 与 Gemini 4 Argon / Carbon 的精确匹配准确率都低于 **4%**；加上技能后约 **97%**，轻量模型追上前沿。只给上网、让模型临时写脚本时，前沿模型仍漏掉约四分之一到三分之一。这是库内识别与核验，不是对未知分子的端到端结构测定。详见笔记。

### Google Research：可验证的用户转述社交推理评测（Fuse）
- Source: [Verifiable Social Reasoning for LLM Assistants](https://research.google/blog/verifiable-social-reasoning-for-llm-assistants/)（2026-11-25 博客；已打开正文）；预印本 [arXiv:2609.17496](https://arxiv.org/abs/2609.17496)（已打开摘要页，编号为 2026-09，不是本窗口新稿）
- 主题笔记：[google-verifiable-social-reasoning.md](google-verifiable-social-reasoning.md)
- 用多智能体模拟构造隐藏动机的可验证标签，助手只能听用户的主观转述。开源框架与 **2.1 万** 条样本；摘要称另有 **2.4 万** 条人工标注检验模拟忠实度。对 **12** 个 LLM：直接看客观过程比只听转述更准；模型会跟着用户的主观框架走；多轮对话不一定提高准确率。博客与摘要均未给出具体百分点。

### RLVB：懒惰智能体会在自己仍不确定时交卷（arXiv:2611.32884）
- Source: [Lazy Agents Answer Against Their Own Beliefs](https://arxiv.org/abs/2611.32884)（周三新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[rlvb-lazy-agents-arxiv-2026-11-26.md](rlvb-lazy-agents-arxiv-2026-11-26.md)
- 结果奖励无法教会「何时提交」。RLVB 用模拟器可计算的后验，在证据不足时奖励继续搜集。三个视觉语言模型、三个基准平均提升 **17.1%**；同样用结果奖励时 GRPO / PPO 平均低于基座。有足够证据才作答的比例从 **8% / 0.4% / 36%** 升到 **51% / 12% / 74%**。

### 任务能力 vs 接口能力（arXiv:2611.31427）
- Source: [Learning What vs. Learning How: Decomposing Task and Interface Competence in Agentic Training](https://arxiv.org/abs/2611.31427)（周三新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[harness-task-vs-interface-competence-arxiv-2026-11-26.md](harness-task-vs-interface-competence-arxiv-2026-11-26.md)
- 智能体失败可能是不会做题，也可能是不会用当前 harness。Qwen3-4B 在 BFCL V3 多轮上：只做跨 harness 任务监督 **8.5%**，只做接口 rehearsal **32.5%**，合在一起 **58.8%**。单 harness 蒸馏可能破坏留出接口上的表现；on-policy RL 对其他 harness 更稳。

### ShellBench：日常任务上，模型差还是 harness 差？（arXiv:2611.32946）
- Source: [ShellBench: What Matters More for AI Agents, Models, or Harness for Everyday Tasks](https://arxiv.org/abs/2611.32946)（周三新稿；已打开摘要页，未打开 PDF）
- 主题笔记：[shellbench-models-vs-harness-arxiv-2026-11-26.md](shellbench-models-vs-harness-arxiv-2026-11-26.md)
- 100 个日常任务，12 模型 × 5 套 harness × 3 个推理档，共 **53,100** 次 rollout。模型选择的影响大于 harness，但前三名只差 **1.1** 个百分点：GPT-6 Astra **62.5%**，GPT-6.1 Sol **61.4%**（约六分之一 token 成本）。五个 harness 的 pass@1 介于 Claude Code 的 **42.9** 与 OpenClaw 的 **45.2** 之间。

## 实验室动态核验（未单独成条）
- OpenAI News / Research 列表无本窗口新稿；蛋白质设计与 Astra 寻行星已在昨日展开。
- Anthropic Newsroom 置顶仍为 11-09 的 Claude Fable / Mythos 5.2；页面出现「November 26, 2026」字样，但未见对应的新稿条目。Research 栏目无本窗口新方法帖。MCP 两周年的 Skills / Tasks / Elicitation 已在当日 @dotey 早批展开，见 [claude-mcp-skills-tasks-elicitation.md](claude-mcp-skills-tasks-elicitation.md)。
- DeepMind 博客新增 11-25 质谱技能文（已展开）；量子算法文、Gemini 4 Neon、Genie 4 等为既有条目。
- Google Research 博客新增 11-25 社交推理文（已展开）。11-23 的残差连接等为既有条目。
- Google Workspace Updates 11-24 宣布 Workspace MCP 服务器与官方 CLI 正式可用，并写明 2027-02-01 起智能体须经 MCP 访问 Workspace 数据、不可直接调用 REST API。属产品与治理公告，见 [inbox/2026-11-26.md](inbox/2026-11-26.md)。
- Meta AI Blog、Microsoft Research（仍为 11-16 TokenEconomizer）、microsoft.ai/news（仍为 11-23 Rocket）、Thinking Machines 博客（最新仍为 11-13 的 End-to-End 4-Bit Training）、x.ai/news 无本窗口新模型或方法帖。
- Hugging Face 官方/社区博客 11-25 置顶包括 Allen Institute 的 *[Where scientists draw the line on AI agents](https://huggingface.co/blog/allenai/where-scientists-draw-the-line-on-ai-agents)*（已打开正文）：访谈 17 位科学家，归纳科学信任的五个维度（验证、隐私、客观、问责、透明），属定性访谈，见 inbox，不单独成篇。
- 周三新稿中与近日「自改权重 / 权重空间编程」相邻的还有 *A Bias in Disguise*（[arXiv:2611.33133](https://arxiv.org/abs/2611.33133)，已打开摘要页）：为 GPT-6 Astra 改 Qwen3.5-0.8B 权重的演示补了梯度基线，二者可叠加；以及 *Can a Frontier LLM Repair a Quantized Network by Tool-Free Weight-Space Programming?*（[arXiv:2611.33031](https://arxiv.org/abs/2611.33031)，已打开列表条目，未打开摘要页以外的PDF）。不展开，见 [language-models-rewrite-own-weights.md](language-models-rewrite-own-weights.md)。另有 Delegent（[arXiv:2611.33098](https://arxiv.org/abs/2611.33098)）：前沿模型主导、把跑腿交给本地 SLM，摘要称 27B FP8 使长程编码前沿成本降 **67%**、智能体搜索降 **59%**，2B 也可使编码成本降 **66%**；SecondChance（[arXiv:2611.31586](https://arxiv.org/abs/2611.31586)）：用智能体自己犯下的自然错误做恢复评测，最好模型在无帮助时只完成 **16%** 的恢复，有修复指引也只有 **27%**；RECAP（[arXiv:2611.31258](https://arxiv.org/abs/2611.31258)）：按「压缩后行为应接近原历史」做 RL 上下文压缩，Qwen3.5-4B 在 BrowseComp-plus / SWE-bench Verified 上绝对提升 **4.6 / 4.3** 个百分点。以上均见 inbox，不单独成篇。
