# 每日科研简报归档（2026-11-17）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-17（北京时间）
- Nature: 周一 arXiv 场论文与实验室公告；仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 已切换为 Monday, 16 November 2026（cs.LG 新稿 78、cs.CL 37、cs.AI 82、stat.ML 13）。Hugging Face Papers 的 11-16 / 11-17 日期页仍与列表页相同，未作为独立依据。实验室打开了 Anthropic Newsroom / Research 与 CVD 政策更新、DeepMind 博客与 RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog 与 feed、Hugging Face Blog、Thinking Machines Connectionism、OpenAI Newsroom / Science 及当日三篇科研/评估帖。OpenAI Release Notes 本批 curl 为 403，未打开。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。截至撰写时，当日 @dotey 归档尚未落盘，未见需避让的重复条目。

## 重要条目

### 微软 TokenEconomizer：不改模型，用仓库经验给编程 Agent 省 token
- Source: [MSR 博客（2026-11-16）](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)、[论文页（标注 October 2026）](https://www.microsoft.com/en-us/research/publication/tokeneconomizer-experience-driven-black-box-cost-control-for-coding-agents/)、[项目页](https://tokeneconomizer.github.io/)、[microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer)
- 主题笔记：[microsoft-tokeneconomizer-coding-agents.md](microsoft-tokeneconomizer-coding-agents.md)
- 外挂控制器从同一仓库的过往 session 学习，注入微技能、裁很少用的工具、并在失败循环里介入，不改 Agent 或模型。277 个 SWE-Bench 任务、五种组合上，平均费用降 **18.4–30.9%**，30 个仓库–组合全部更便宜；Pass@1 在五组中的四组上升。Web-Bench 降 **16.0–21.2%**。详见笔记。

### OpenAI 启动第一阶段嵌入式独立评估
- Source: [Our first phase of embedded assessments](https://openai.com/index/our-first-phase-of-embedded-assessments/)（2026-11-16）
- 主题笔记：[openai-embedded-assessments.md](openai-embedded-assessments.md)
- 与 Apollo Research、METR、Transluce、Goodfire 签约。评估方可按需要使用 checkpoint、源代码、训练与评测数据、监控系统和内部讨论。METR 将看迄今最大的 RL 训练 run；Transluce 先评估 post-training 对齐评测；Apollo 查隐蔽 subversion；Goodfire 做训练过程可解释性。属评估安排，不是新模型。

### OpenAI《Science at the Frontier》：1,819 名科学家的使用报告
- Source: [Science at the Frontier](https://openai.com/index/science-at-the-frontier/)（2026-11-16）、同日扩容 [Broadening access to AI for scientists](https://openai.com/index/expanding-chatgpt-for-academic-researchers/)
- 主题笔记：[openai-science-at-the-frontier.md](openai-science-at-the-frontier.md)；扩容本身见 [inbox/2026-11-17.md](inbox/2026-11-17.md)
- 经济研究团队分析夏季试点中 58 万余条科研消息，另调查 251 人。被访估计同等质量工作没有 AI 约需 **1.9 倍**时间；**98%** 预期本领域发现会加快；**68%** 用 ChatGPT 发展研究想法。活动类型由分类器标注，官方称未阅读底层消息。同日宣布项目总体目标扩至最多 20 万人，11-23 起按先到先得发放 5 万份 Plus 资助。

### 更多 Agent，还是更多样本与思考？（arXiv:2611.17610）
- Source: [arXiv:2611.17610](https://arxiv.org/abs/2611.17610)（11-13 提交，11-16 挂牌）
- 主题笔记：[more-agents-samples-thinking-multiagent.md](more-agents-samples-thinking-multiagent.md)
- 综合 9 项评估、516 种多 Agent 配置。对匹配样本数或资源预算的基线，多 Agent 准确率平均 **-0.042**，**74%** 的可比对照中持平或更差。作者认为共享同一证据时通信不增加信息；正收益需要分割证据、外部验证或跨模型误差多样性。摘要页给出 [pace](https://github.com/mahmoudsajjadi/pace) 工具仓。

### Soteria：先验证计划，再运行时强制（arXiv:2611.17880）
- Source: [arXiv:2611.17880](https://arxiv.org/abs/2611.17880)（11-13 提交，11-16 挂牌）
- 主题笔记：[soteria-verified-planning-llm-agents.md](soteria-verified-planning-llm-agents.md)
- 在调用工具前对结构化计划做形式化验证；执行时用该计划约束轨迹，并在不安全动作被拦截时提供引导。摘要称平均任务成功率是最强基线的 **1.7 倍**，且无策略违规。未见代码仓。

### CarryOn：长程上下文该留下什么（arXiv:2611.17808）
- Source: [arXiv:2611.17808](https://arxiv.org/abs/2611.17808)（11-13 提交，11-16 挂牌）；对照 [arXiv:2611.17338](https://arxiv.org/abs/2611.17338)（8-30 提交，11-16 挂牌）
- 主题笔记：[carryon-context-long-horizon-agents.md](carryon-context-long-horizon-agents.md)
- CarryOn 把紧凑执行状态与带源证据配对，管理上下文时不再额外调用 LLM。AppWorld、OfficeBench、Tau2 Telecom 与三种 Actor 上宏平均成功率 **75.7%**，比最强基线高 **6.7** 个百分点。同场的《When Should LLM Agents Forget?》则表明：解析器判过时就硬删，在解析不可靠时会把收益打成亏损，误删比误留更伤。

## 实验室动态核验（未单独成条）
- Anthropic Newsroom 置顶模型公告仍是 11-09 的 Fable / Mythos 5.2；Research 栏目 11-16 新帖是 [缩短 CVD 披露窗口](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines)：高危/严重从 90 天改为 30 天，其余 45 天，适用于 2027-01-01 及之后提交给厂商的报告。一次性政策更新，见 inbox。
- DeepMind RSS `lastBuildDate` 仍为 2026-11-12 的 Gemini 4 Hydrogen。Google AI RSS 最新是 11-16 的 Ask Maps 假期功能（产品帖，未打开正文，不展开）。Google Research Blog 最新仍是此前已记录的 Antigravity /teamwork。Meta AI Blog、x.ai/news、Thinking Machines 博客均无 11-13 之后的新模型或方法帖。
- Hugging Face 官方博客 11-16 发了 [与 OpenRouter 合作、语言模型推理改走其路由](https://huggingface.co/blog/openrouter)，属基础设施产品新闻，见 inbox。
- OpenAI 同日还有 [面向医疗团队的 computer-use agents](https://openai.com/index/advancing-computer-use-for-healthcare-teams/) 公告（已打开），以及新闻栏中的安全与商业条目；医疗向产品说明见 inbox，其余未作为科研条目展开。
- 同场还打开了 [GDP.xlsx（2611.17766）](https://arxiv.org/abs/2611.17766) 摘要：70 个专业工作簿任务，Gemini 4 Argon 严格 pass@1 为 **38.3%**，20 个配置的中位数 **19.3%**；以及 [Verification Transport（2611.18471）](https://arxiv.org/abs/2611.18471) 摘要，讨论 verifier 判断在轨迹被抽象后能否保住。均写入 inbox，不单独成篇。
