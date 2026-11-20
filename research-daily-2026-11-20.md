# 每日科研简报归档（2026-11-20）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-20（北京时间）
- Nature: 11-19 OpenAI 工程博文，叠加 arXiv 周四场论文；并补记昨日窗口可能漏掉的 Google Labs 产品实验。仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 已切换为 Thursday, 19 November 2026（cs.LG 新稿 118、cs.CL 42、cs.AI 82、stat.ML 14；交叉与替换分别为 100 / 152、30 / 62、148 / 132、20 / 24）。Hugging Face Papers 的 `?date=2026-11-19` 已打开，未作为独立依据。实验室打开了 Anthropic Newsroom / Research、DeepMind RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog、Microsoft AI 新闻列表、Hugging Face Blog、Thinking Machines Connectionism，以及 OpenAI News / Index / Research 列表与两篇正文（Performance Factory、The Silent Consensus）。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。与当日 @dotey 早批高度重复的 Dario IPO 致辞、Claude Code 审查方法、Gemini 4 Neon 的 Artificial Analysis 对照，此处不展开，见对应笔记。

## 重要条目

### OpenAI 发布 Performance Factory：用 Codex 工作流自动修性能回退
- Source: [How OpenAI’s Performance Factory keeps ChatGPT fast](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)（2026-11-19，Okay Zed、Cyrus Forbes；已打开正文）
- 主题笔记：[openai-performance-factory.md](openai-performance-factory.md)
- 把性能工程做成云端 Agent 工厂：告警开任务，Codex 调查、提出修复，工程师审查合并后再核验是否回到基线。运行刚过三个月，Regression Workflow 跟踪超过 **1,700** 次调查、给出超过 **600** 次根因定位，约合每天 **17** 次自动调查。人工复核 **100** 条根因建议，评为准确的占 **70%**。文中强调写出可用修复比定位原因更难，当前瓶颈往往是等人审查。数字均为公司自评。详见笔记。

### 同一场 arXiv：从三个角度削减 Agent 推理费用
- Source: [AnyS1（2611.23751）](https://arxiv.org/abs/2611.23751)、[Timeout Cascades（2611.24324）](https://arxiv.org/abs/2611.24324)、[Semantic Context Handoff（2611.24357）](https://arxiv.org/abs/2611.24357)（均为 11-19 挂牌）
- 主题笔记：[agent-inference-cost-arxiv-2026-11-20.md](agent-inference-cost-arxiv-2026-11-20.md)
- 本批打开了列表摘要，未打开 PDF。23751：从 1,000+ 公开 skill 挖掘可枚举决策，训练一个共享的 4B System-1；摘要称在未见基准上保持任务可靠性，相对未编译 System-2，episode 费用降 **75–91%**、调用时间降 **63–92%**。24324：先小模型再按需升级，自称总 GPU 小时最多降 **33%**，在 SWE-bench Verified 全部任务上降 **16.4%**，且不牺牲准确率，并接近 oracle 路由器。24357：把语义状态与可回填证据分开；在 150 题 SWE-bench 研究中 Pass@1 从 **80.0%** 升至 **86.9%**，完整对照里比最强基线少用 **43%** token、墙钟时间少 **41%**。详见笔记。

### 在模型里训练可核验的旁观者（arXiv:2611.23365）
- Source: [Training Language Models for Introspective Oversight](https://arxiv.org/abs/2611.23365)（11-19 挂牌）
- 主题笔记：[introspective-oversight.md](introspective-oversight.md)
- 增加一个可单独按准确性训练的第三人称旁观角色，回答关于助手的问题，并用助手实际行为核验。基于 Qwen3.6-27B 的旁观者在五个留出 oversight 评测上平均 AUROC **0.907**，高于诚实训练（**0.864**）、文本监控（**0.828**）和 activation oracles（**0.796**）。摘要还称，训练旁观者会让各种基线监控方法用在该助手上时平均提升。本批打开了列表摘要，未打开 PDF。

### 不改权重的 harness / 记忆自我改进：GUARD 与 ARISE
- Source: [GUARD（2611.23476）](https://arxiv.org/abs/2611.23476)、[ARISE（2611.23588）](https://arxiv.org/abs/2611.23588)（均为 11-19 挂牌）
- 主题笔记：[guard-arise-harness-rsi.md](guard-arise-harness-rsi.md)
- 主题上接昨日自我改进一组，但是新一天挂牌。23476：用执行前自检和定向 regret 更新 harness，Soft-HURT 门只在收益大于回退时晋升编辑；摘要称持续提升且减少部署 token，但未给具体分数。23588：从失败中演化记忆，规则只在留出准确率上升时接受。用 Claude Opus 4.6 做归因的 ARISE-Teacher 在 SOP-Bench / $\tau^2$-bench 相对基线分别 +**10.9** / +**5.8** 个百分点。详见笔记。

### 黑盒教师也可以做 on-policy distillation（arXiv:2611.23673）
- Source: [Communicative On-Policy Distillation](https://arxiv.org/abs/2611.23673)（11-19 挂牌）
- 常规 OPD 需要教师 logits，黑盒模型没有。COPD 让学生在执行中自行决定何时用自然语言向教师请教，成功交互留作特权参考，再对学生无顾问的新 rollout 做 on-policy 自蒸馏，并与任务奖励 RL 一起训练。摘要称在 CAMG-II 上获得最强黑盒 OPD 基线 **2.46 倍** 的增益，且学到的能力可迁移到 Terminal-Bench 2.1 与 SWE-Bench Pro V2（这两处摘要未给具体分数）。同场还有对 OPD 目标的理论分析（[2611.23397](https://arxiv.org/abs/2611.23397)）：序列级目标有「未来一致」偏置，正向 KL 的优化地形更稳定。二者见 inbox，不单独成篇。本批打开了列表摘要，未打开 PDF。

### 扣住特定训练数据只能推迟能力，而且补回所需数据会随通才进步而变少（arXiv:2611.24844）
- Source: [General progress substitutes for specific training data in language models](https://arxiv.org/abs/2611.24844)（11-19 挂牌）
- 在国际象棋、Othello、分子串、括号语言和网页文本上，作者扣住单个技能的训练信号。更大模型上被扣住技能的延迟可由更小模型预测；从未被明确训练「应对将军」的象棋模型，对合法应将的排序已接近见过该数据的模型。随后再用被扣数据训练时，获得该技能只需从零开始所需数据的一小部分，且这一比例随模型在其余数据上的进步而下降。从 7B 模型的训练文本中扣住一门编程语言，也出现同样模式。摘要由此认为数据过滤可以推迟能力，但补回所需数据会随通才进步而减少。本批打开了列表摘要，未打开 PDF；见 inbox，不单独成篇。

## 实验室动态核验（未单独成条）
- OpenAI News / Index 在 Performance Factory 之外，11-18 还有 [The Silent Consensus](https://openai.com/index/the-silent-consensus/)（已打开正文）：Dean Ball 由哈佛讲座改写的制度前景随笔，文首写明只代表作者个人观点、不代表 OpenAI。属政策评论，见 inbox。Research 栏目最新仍为 11-18 的 jagged frontier 与芯片设计，已在昨日简报展开。
- Anthropic Research 最新仍为 11-17 的黑洞物理与 11-16 的评测更新。Newsroom 的 web 抓取偏目录、日期条目不完整；当日 @dotey 早批已打开并归档 Dario 在 IPO 窗口的致辞，以及 10-15 的 Claude Code 审查博文，此处不重复。
- DeepMind RSS 最新仍为 11-18 的 Gemini 4 Neon 与 Genie 4，窗口内无更新。Google AI RSS 在 11-19 13:00 UTC 增加 [与 Blue Origin 合作 Project Suncatcher 首次重型发射](https://blog.google/innovation-and-ai/models-and-research/google-research/blue-origin-project-suncatcher-partnership/)（已打开正文，作者 Travis Beals）：目标 **2029 年第一季度**，用 New Glenn 把「约等于一个机架容量」的卫星送入太阳同步轨道。属基础设施进展，见 inbox。Google Research Blog 最新仍为 11-13 的 Antigravity /teamwork。
- 补记昨日 Google AI RSS 未列入的 Labs 帖：[Introducing Stitch Loop](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop/)（2026-11-18，Justin Toupin；已打开正文）。长驻产品 Agent，连接代码仓与线上指标，默认带安全、延迟、无障碍循环，安全循环搭配 Gemini 4 Carbon 与 CodeMender；在隔离沙箱写代码并开 PR，合并前须人工批准。全球等待名单开放，符合条件的 Google AI Ultra 用户优先。属产品实验，见 inbox。
- Meta AI Blog、Thinking Machines Connectionism、x.ai/news 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的会计团队帖，未打开正文。
- Microsoft Research 最新仍为 11-16 的 TokenEconomizer；其 feed 本次 HTTP 500，故以博文列表为准。Microsoft AI 新闻列表置顶仍为 11-17 Ignite 模型组。
- Hugging Face 官方博客列表已打开；置顶社区帖仍多为 11-18（如 DaisyRose-27B），本批未打开其正文，不展开。
- 同场还打开了 GRAFT（2611.23509，摘要称六项推理/编程设定上平均测试准确率 82.0%、比最强基线高 9.8 个百分点）、TRACE-MAS（2611.23362，根因定位准确率自称提高 60.2%）、Depth Before Breadth（2611.24697，Qwen2.5-1.5B/7B 在 ALFWorld 为 90.1%/96.1%、WebShop 为 80.2%/82.6%）、Piccolo（2611.24651，决策模型家族，Piccolo-27B 在 Decision Index Vision Full 自称 75.59）、Clover-35B-A3B-Preview（2611.24636，扩散 MoE，摘要自称 SWE-bench Verified 73.6、Terminal-Bench 2.1 为 51.7）等列表摘要，写入 inbox，不单独成篇。
