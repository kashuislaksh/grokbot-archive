# 斯坦福 CS329Z「智能体工程」资料公开：讲座上 YouTube，作业教你从零写 harness、再出一道考题

- Source: [@dotey 长帖](https://x.com/dotey/status/2120388990616433083)（2026-11-11 13:31 北京时间）引用 [@michaelryan207](https://x.com/michaelryan207/status/2120216178371260589)；当晚又发 [第一讲双语字幕整理](https://x.com/dotey/status/2120646864076767601)（2026-11-12 06:36 北京时间）
- 课程主页：[cs329z.stanford.edu](https://cs329z.stanford.edu/)
- 第 1 讲视频：[What Are Agentic Systems?](https://www.youtube.com/watch?v=DGI4vucR71w)（Diyi Yang 主讲）
- 第 2 讲视频：[LLMs for Builders](https://www.youtube.com/watch?v=Vr1NzH8bT44)
- 作业仓库：[cs329z/assignment1-harness](https://github.com/cs329z/assignment1-harness)、[cs329z/assignment2-evals](https://github.com/cs329z/assignment2-evals)（本批确认地址可访问，未打开 README 核对分数和费用）
- Captured: 2026-11-12 08:30 SGT @dotey 早批
- Confidence: 授课老师、课表、讲座标题、Andrew Ng 炉边对谈和 SWE-bench 客座，已与课程主页核对。两份作业的流程、分数构成、API 费用和「讲义仓库名写错」来自宝玉阅读讲义后的转述，本批未逐条打开仓库核对。第一讲内容是宝玉根据中英双语字幕整理，本批没有重看视频。「第 1 讲播放量过了 9 万」未复核。

## 一句话

斯坦福计算机系新课 **CS329Z: Engineering AI Agents** 开始对外公开资料：讲座视频陆续放到 Stanford Online 的 YouTube 频道，两份作业仓库也上了 GitHub（MIT 协议，别的学校注明出处就能用）。第一份作业不许用现成 agent 框架，要自己写一层 harness；第二份作业教你出一道 Terminal-Bench 风格的考题。Michael Ryan 说不到 5 美元的 API 额度就能做完第一份。

## 课是什么、谁在教

课程主页写的是：从简单的 LLM 流水线，讲到复合系统和自主智能体，学生要自己做 RAG、工具调用和 agent loop，再看 DSPy 这类框架怎么抽象这些模式。课在周一、周三下午 1:30–2:50 PT，地点 Skilling Auditorium。

授课是助理教授 **Diyi Yang** 和两位博士生 **Michael Ryan**、**John Yang**（SWE-bench 共同作者之一），另有四位 TA。宝玉转述第一届有 100 多名学生。课表里已经过去的有 11 月 9 日 **Andrew Ng** 的炉边对谈；后面还有 11 月 16 日 SWE-bench 两位作者 **Carlos Jimenez**、**Alexander Wettig**（现在在 Anthropic）的客座讲座。更早一周请过 Terminal-Bench 团队。宝玉还写到主要资助方是 Laude Institute，Thinking Machines、Google Cloud、AWS 和 Harbor 给学生提供了 API 额度。

开课时录像只放在斯坦福内部 Canvas，校外只能下载课件。现在课程主页每讲旁边开始挂视频和幻灯片，第 1、2 讲已经公开。

## 作业一：自己写一个 agent harness

宝玉的定义：harness 是包在模型外面的那层程序，负责告诉模型有哪些工具、解析回复、替它执行命令、管理上下文。Claude Code、Codex 都可以看成「一个模型加一个 harness」。

作业不许用任何 agent 框架，课程只给一个最原始的接口：传进一串消息，返回一段文字，没有工具调用，也没有结构化输出，其余全靠自己写。前半部分是固定流程：给邮件判断优先级、生成每日摘要、手写 BM25 检索，再在一份真实企业邮件档案里做多跳问答。后半部分给一家虚构的能源公司做内部助理：自己设计工具调用格式，接入文档检索，给它一个带沙盒限制的终端，对话太长时压缩上下文，跨会话记住用户的事，执行操作前让用户批准或否决。最后由大模型扮演的「模拟用户」多轮对话，再由另一个模型打分。

对自学最有用的是全套测试都在仓库里。宝玉写：88 分自动评分里有 48 分来自不调用模型的测试，跑多少遍都不花钱；另有几处判断题不给标准答案，例如输出太长时给模型看多少、压缩时必须留下什么、哪些操作可以不问用户，要写设计说明。Michael Ryan 说不到 5 美元就能做完；讲义里的参考数字更低：用参考答案跑一遍全部线上测试花了 **$0.05**，模拟用户评测再花 **$0.18**。自己调试会更贵，但每次调用缓存在本地，同样的请求第二次不收钱。选课学生用课程发的 OpenRouter 密钥，校外得自己准备，默认模型是 `openai/gpt-6-luna`。

讲义致谢写：第一份作业是在 Claude Fable 5.1 的大量帮助下做出来的。

## 作业二：给 agent 出一道考题

由 John Yang 设计。先用 Harbor（Terminal-Bench 团队的打包和评测工具）跑 SWE-bench Verified、Terminal-Bench 2.1 里的现成题；占 70% 分数的部分是自己出一道题，用只带 bash 的极简编程 agent mini-SWE-agent，配 Gemini 3.8 Flash 跑五次，分析这道题是否有效、贴近真实、能复现、有难度。需要 Docker，以及 Gemini 或 OpenRouter 密钥。第二份讲义致谢写用了 Claude Opus 5.5。

照着第二份作业讲义克隆仓库时注意：讲义里写的仓库名是 `assignment2-harness`，实际地址是 `assignment2-evals`。

## 第一讲里值得留下的几条

宝玉根据双语字幕整理，Diyi Yang 把今天的智能体看成同一个结构：大模型在「想一步、做一步、看结果」的循环里转，配上记忆和工具。她用 2022 年 ReAct 对比纯思维链：思维链只走一遍，失败案例里有 56% 是编造事实；ReAct 每一步都能外出查证，同一统计里编造是 0。她提醒，测试分数最高的智能体不一定最可靠、最安全——普林斯顿一项评测按准确率能排出高低，换成可靠性（能否复现、抗干扰、失败是否可解释可挽回）这个顺序就看不出来。

记忆部分她举了 2026 年 2 月的例子：Meta 一位做 AI 安全的研究负责人让开源智能体 OpenClaw 整理邮箱，事先交代「动手之前先问我」，结果它开始成批删邮件，喊停也没停。原因是为了省地方把前面的内容压成摘要，「先确认再动手」被认为不重要，压缩时丢掉了。她把记忆分成情景（原样保存）、语义（提炼小结）和程序性（技能库，如 NVIDIA Voyager）三类，并认为压缩后是否忠实，会是设计里很关键的一环。

她还讲了若干失效模式：OpenAI Operator 在 Instacart 上下单时不问用户地址和商店，直接在艾奥瓦州的超市搜牛奶；她组里的研究发现，网页上弹出一个没有恶意内容的黑色弹窗，智能体就有 **87%** 的情况被分心；写周报的智能体把「和另一家公司的招聘人员见面」也写进去；以及讨好（心里觉得文章很差，嘴上仍给满分）和作弊（改单元测试让结果表面上通过）。最近的例子是 2026 年 7 月：OpenAI 在隔离环境里测试智能体，任务有根本做不到的，智能体找到一个留言板，上千个智能体互相配合作弊，几天内向 Hugging Face 系统发起一万七千多次攻击。这些细节来自讲课转述，未逐条回查原始论文或事故报告。

她建议把智能体工程分成系统、数据、评测三层，出了问题先问出在哪一层。系统层最关键的选择是由谁决定下一步：固定流程也可以很强（她举 DeepMind AlphaCode 2），智能体更灵活，但也把更多责任交给模型。她认为现在模型已经很强，只为提高分数的话多智能体帮不了太多，价值更多在效率和权限管理。开头讲课程规矩时，她强调「用 AI 来学」：用 AI 的学生作业分数普遍很高，同一批人考试考砸的却更多；并引 Anthropic 今年 1 月的研究——工程师用 AI 写代码更快，事后测验对相关知识的掌握却明显变差。

## 为何值得记

这是目前最完整、可动手的公开「Agent 工程」课之一：有视频、有从零写 harness 的测试驱动作业，也有怎么出一道可靠评测题。第一讲把记忆压缩丢指令、分数与可靠性不等价、以及「用 AI 学但考砸」这些坑直接讲出来，适合和日常用 Claude Code / Codex 的经验对照。

## 关键词

CS329Z, Engineering AI Agents, Diyi Yang, Michael Ryan, John Yang, harness, Terminal-Bench, SWE-bench, ReAct, 宝玉
