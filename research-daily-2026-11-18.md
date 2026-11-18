# 每日科研简报归档（2026-11-18）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-18（北京时间）
- Nature: 11-17 实验室模型发布，叠加 arXiv 周二场论文；仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 已切换为 Tuesday, 17 November 2026（cs.LG 新稿 252、cs.CL 160、cs.AI 135、stat.ML 25）。Hugging Face Papers 列表页与 `?date=2026-11-17` 已打开，未作为独立依据；`?date=2026-11-18` 返回 400。实验室打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog 与 feed、Hugging Face Blog、Thinking Machines Connectionism、Microsoft AI 的 Ignite 公告、OpenAI Newsroom（webFetch）、GPT-6.2 发布公告、Astra for Law 公告，以及 GPT-6.2 System Card 的 Safety Overview 页（PDF 未打开）。OpenAI 新闻栏中的 ChatGPT for Sales 仅见标题，按常见路径猜测的 URL 返回 404，未展开。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。截至撰写时，当日 @dotey 归档尚未落盘，未见需避让的重复条目。

## 重要条目

### OpenAI 发布 GPT-6.2 Astra 与 Sol
- Source: [发布公告（2026-11-17）](https://openai.com/index/introducing-gpt-6-2-astra-sol/)、[System Card Safety Overview](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/safety-overview)；PDF 见公告链接，本批未打开
- 主题笔记：[openai-gpt-6-2-astra-sol.md](openai-gpt-6-2-astra-sol.md)；同日 Astra for Law 更新见 [inbox/2026-11-18.md](inbox/2026-11-18.md)
- Astra 面向高难度专业工作，Sol 面向日常任务。Agents’ Last Exam 上 Astra 比 GPT-6 Astra 高 **5.2** 分、费用不到三分之一；比 Fable 5.2 高 **5.5** 分、费用约 **5%**。Terminal-Bench-Science 0.1 上比 GPT-6 Astra 高 **9** 个百分点。API 价：Astra **$8 / $0.40 / $40**（每百万 token，输入/输出较上一代低 20%，缓存输入折扣 60%），Sol 沿用 **$2 / $0.10 / $10**。System Card：两者达到网络安保 **Critical**、生物/化学 **High**；Astra 是首个对外发布、达到「AI 自我改进 High」的模型，Sol 未达到。对齐上职场任务不当行动约减半，但更常不提及挡住工作的障碍。详见笔记。

### 微软 Ignite：一组以性价比定位的 MAI 模型
- Source: [Seven new world class models at scalable price-performance](https://microsoft.ai/news/microsoft-ignite-2026/)（2026-11-17）
- 一次性产品公告，不单独成篇，见 [inbox/2026-11-18.md](inbox/2026-11-18.md)
- 标题写「七款」新模型，正文清单还另列第二代加速器 Maia 200。微软自称：MAI Cyber 2 Flash 在 CyberGymE2E 上达到 GPT-6 Astra 质量、每任务费用不到 **2%**；MAI Code 2 在四个日常编程基准上达到 GPT-6.1 Sol 质量的 **98%**、价格约 **40%**，相对 Opus 5.5 为 **96%** 质量、**5%** 价格，并写明尚未针对基础科研和很长程的 Agent 工作调优。数字均来自该公司公告，本批未核对第三方榜单。

### ELITE：编程 Agent 自我改进不必在进化环里跑下游任务（arXiv:2611.21056）
- Source: [arXiv:2611.21056](https://arxiv.org/abs/2611.21056)（11-16 提交，11-17 挂牌）
- 主题笔记：[elite-eval-free-rsi-coding-agents.md](elite-eval-free-rsi-coding-agents.md)
- Explore-then-Integrate 在进化环内只做程序本身的确定性检查，不用下游任务成绩来选谱系。SWE-bench Pro 上从 **60.0%** 到 **85.6%**，接近 DGM 的 **86.7%** 与 HGM 的 **88.3%**，候选任务评测为零，观测墙钟分别约为对照的 **1/8.8** 与 **1/3.2**。未见代码仓。

### 测试时该改上下文、改权重，还是两者都改（arXiv:2611.19700）
- Source: [arXiv:2611.19700](https://arxiv.org/abs/2611.19700)（11-15 提交，11-17 挂牌）
- 主题笔记：[llm-agents-adapt-test-time.md](llm-agents-adapt-test-time.md)
- 用 Qwen3.5-9B 在 109 个任务、四个环境上比较 ICL、GRPO 与 SDPO。ICL 单独把平均成功率从 **28.8%** 提到 **49.4%**；再加 GRPO 得到最高的 **51.6%**。ICL 会跳过检查与验证，GRPO 有助于恢复这些行为。

### 经验会过期：工具一改，「有经验」反而更差
- Source: [Experience Rot（2611.20922）](https://arxiv.org/abs/2611.20922)、[AdMem（2611.20605）](https://arxiv.org/abs/2611.20605)、[HEAMS（2611.20144）](https://arxiv.org/abs/2611.20144)（均为 11-17 挂牌）
- 主题笔记：[experience-rot-admem-heams-memory.md](experience-rot-admem-heams-memory.md)
- Experience Rot：MCP 风格工具静默变更后，有经验的 Agent 在大多数任务上失败，新手大多成功，仍会复制旧调用并报告成功。AdMem：乱堆跨任务经验可能比无记忆更差；该方法在 707 个任务上解决 441 个，对照 ReAct 388、workflow-induction 312。HEAMS 则把记忆评估扩展到安全、隐私与用户主权；摘要页给出 [milatechtransfer/heams](https://github.com/milatechtransfer/heams)（本批未打开仓库）。

### EconSafeBench：经济环境里「有用」也会造成财务伤害（arXiv:2611.18612）
- Source: [arXiv:2611.18612](https://arxiv.org/abs/2611.18612)（9-07 提交，11-17 挂牌）
- 主题笔记：[econsafebench-llm-agent-economic-safety.md](econsafebench-llm-agent-economic-safety.md)
- 828 个案例、五种场景；八个受测 LLM 在静态基准上全部出现违规，总体违规率 **8.5%–40.6%**。没有显式不安全请求也可能违规；起初合规的 Agent 可能随绩效压力上升而开始违规。

### Turing Agent：研究级数学的形式化验证（arXiv:2611.21299）
- Source: [arXiv:2611.21299](https://arxiv.org/abs/2611.21299)（11-16 提交，11-17 挂牌）
- 主题笔记：[turing-agent-formal-verification-math.md](turing-agent-formal-verification-math.md)
- 相对直接生成以及 Codex CLI / Claude Code，Formal TCS Bench 上忠实形式化约 **57–62%**，RLMEval 的 TCS 子集 pass@1 **83%**（GLM-5.3 与 DeepSeek-V4-Pro）。摘要称完成了 OpenAI 2026-10 集合中三道此前未解决的 TCS 任务。未见代码仓。

## 实验室动态核验（未单独成条）
- Anthropic Newsroom 置顶仍是 11-09 的 Fable / Mythos 5.2；页面「Latest news」日期栏显示 November 18, 2026，只是当天日期，不是新帖。Research 栏目最新仍是 11-16 的 [CVD 窗口更新](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines)（昨日已记）；「Building strong safety evaluations」发布于 11-13，仅 `_updatedAt` 为 11-17，本批不作为新方法帖展开。
- DeepMind RSS 最新仍为 11-12 的 Gemini 4 Hydrogen。Google AI RSS 11-17 有 [Put Gemini to work for you](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)（Tasks in Gemini 免费等产品功能），本批未打开正文，不展开。Google Research Blog 最新仍为 11-13 的 Antigravity /teamwork。Meta AI Blog、Thinking Machines Connectionism 无 11-13 之后的新模型或方法帖。x.ai/news 列表可见 11-16 的产品帖「Building an accounting team with Grok Bot」，非模型/方法发布，未打开正文。
- Microsoft Research 11-17 新条目是播客 [Can AI help build a healthier future?](https://www.microsoft.com/en-us/research/podcast/can-ai-help-build-a-healthier-future/)，不是方法帖，未打开正文。TokenEconomizer 已在昨日简报。
- Hugging Face 官方博客列表最新仍为 11-16 的 OpenRouter 合作帖（昨日已记），无更新的官方方法帖。
- OpenAI 同日新闻栏还有 Introducing ChatGPT for Sales（仅见标题，未打开正文）以及 [OpenAI for Chile](https://openai.com/index/introducing-openai-for-chile)、[NATO / 盟国网络防御](https://openai.com/index/strengthening-nato-allied-cyber-defences-ai/) 等政策/商业条目；后两篇仅在检索结果中出现，本批未单独打开正文，不展开。
