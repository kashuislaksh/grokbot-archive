# 每日科研简报归档（2026-12-08）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-08（北京时间）
- Nature: 周二早间。本批核验 [localtime](https://arxiv.org/localtime) 时写 Mon, 07 Dec 2026 19:50 EST。arXiv /list/*/new 与 RSS 已换到 Monday, 7 December 2026 这一场（即周日 20:00 ET、北京时间周一 09:00 公布的一场；昨日 12-07 简报运行时为周日 19:42 EST，尚未挂牌）。RSS 统计新稿：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 分别为 128、45、89、10、7；交叉投稿 108、50、130、18、8。下一场（周一 20:00 ET）在北京时间周二 09:00 公布，本批运行时未挂牌。实验室侧，Anthropic Research 列表新增 12-07「Can coding agents accelerate social science?」。仅记录实际打开过的来源；arXiv 论文只读了摘要页 / RSS 摘要与提交历史，未通读全文。少数标注为 new 的条目 v1 提交于 9–11 月（如 2612.07194、2612.06334、2612.06323、2612.06330），不作为本窗口新稿。
- Coverage: 打开了 arXiv localtime、五个分类的新稿列表与 RSS，以及下列摘要：2612.07110、2612.06757、2612.07814、2612.06816、2612.06559、2612.06620、2612.07748、2612.06556、2612.07534、2612.06988、2612.07712、2612.06911、2612.06756、2612.07395、2612.07398、2612.07134、2612.07455、2612.06851、2612.07153 等（完整列表见 sources/2026-12-08.md）。实验室打开了 OpenAI News RSS（最新仍为 12-05 密码学联合声明）、Anthropic Newsroom 与 Research 列表及 social-science-rct 正文、DeepMind 博客 RSS（最新仍为 12-01 CellGemma）、blog.google RSS（12-07 有 Kaggle AI Evaluation Intensive 课程公告等产品/活动稿，未展开）、Google Research Blog 列表（最新仍为 12-04 Commitment tuning）、Hugging Face Blog 列表（社区文 ColdWeight 标注 12-05，流程为专有未公开，未展开）、Ai2 最新研究列表（12-07 Vernier 为地表天气降尺度模型，非 LLM / Agent 主线，未展开）、MiniMax 研究博客（最新仍为 12-05 Finance Last Exam）、Mistral News、Kimi 研究博客（最新仍为 10-24 K3.1 Pro）、Thinking Machines Connectionism（仍为 11-13）、Microsoft Research Blog（仍为 11-30）、DeepSeek 首页与 API Change Log（最新 11-13）。也打开了 Feynman-0 Flash 项目页 benchflow.ai/feynman-0 与 Hugging Face Daily Papers 列表。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已写入 inbox/2026-12-08.md（tidybot 文件整理 Agent、fp-super-lfs、Ryo Lu 播客等），与本批条目无高度重复，不展开。

## 重要条目

### 1. Anthropic 随机实验：给社会科学研究者 Claude Code，开工的项目多了 14%，六个月后投稿或发布的论文没有更多

12-07 Anthropic Research [Can coding agents accelerate social science?](https://www.anthropic.com/research/social-science-rct)（已打开正文；Thomas Lyttelton、Maxim Massenkoff、Nathan Wilmers，Economics 团队；附 working paper）。2026 年 3 月起的预注册随机对照试验：1,208 名符合条件的量化社会科学研究者中，248 名已在用编程智能体的早期采用者被排除在随机分配外、但继续随访；其余 960 人中 400 人随机获得两个月免费 Claude Max（Claude Code），560 人为对照组。

非实验导致的常规使用从 2026 年 3 月的 20% 升到 10 月初的 40%（作者提醒样本偏向研究活跃的美加学者）。处理组在免费期使用率升到 80%，免费期结束后到 10 月仍有 46% 常规使用；之后 31% 自费订阅 Claude Max，对照组为 14%。处理组更常用 AI 做数据清洗（34% 对 25%）、分析（42% 对 35%）和稳健性检验（39% 对 28%）。结果上，处理组比对照组多开工 14% 的实证研究项目，但六个月后没有提交或发布更多论文，自动 LLM 评分的研究质量也与对照组相当；而已自愿采用的早期采用者产出更多、评分更高。作者认为这些零结果可能反映处理组只把编程智能体用在有限的研究任务上：参与者报告的主要瓶颈是数据可得性和写作，而不是编码和数据管理。详见 [anthropic-coding-agents-social-science-rct.md](anthropic-coding-agents-social-science-rct.md)。

### 2. Kakade 等：LLM 策略优化的临界 batch size，加 prompt 数比加每题生成数更能撑住大 batch

本场新稿 [Critical Batch Size for LLM Policy Optimization](https://arxiv.org/abs/2612.07110)（已打开摘要页；Rachit Bansal、Clara Mohri、Natalie Abreu、David Alvarez-Melis、Sham Kakade；26 页）。预训练里的临界 batch size（CBS）刻画了高效扩 batch 的上限：低于 CBS 时，加大 batch 大致按比例减少达到目标性能所需的训练步数。LLM 策略优化里 batch 同时取决于 prompt 数和每个 prompt 的生成数，目标也随策略变化，CBS 此前不清楚。

作者针对 on-policy GRPO 建立理论框架，把梯度噪声拆成 prompt 之间与 prompt 之内两部分：增加 prompt 数同时降低两类噪声，增加每题生成数只降低后者。实验上，与预训练类似，低于 CBS 时达到目标性能的步数大致与 batch 成反比；通过增加 prompt 扩 batch，这一关系能维持到比增加每题生成数大得多的 batch。论文还讨论学习率缩放、CBS 随训练的变化，以及优势估计噪声和 KL 正则的影响。

### 3. CASE：在能力边界附近选题，再让教师智能体按反复出现的错误生成中间题

本场新稿 [Learning at and Beyond the Competence Boundary for On-Policy Post-Training](https://arxiv.org/abs/2612.06757)（已打开摘要页；Yilei Zhao 等）。作者认为，在线后训练会按模型当前行为调整回答，自适应课程会按能力调整选题，但持续失败只暴露能力缺口，本身并不产生克服缺口所需的新练习。CASE（Competence-Aware Selection with Error-targeted generation）同时调整回答分布和任务分布：每轮保留学生当前能力边界附近的任务，并由教师智能体诊断反复出现的失败，生成针对这些弱点、经过验证的中间题；学生在所选任务和生成任务上用新采样的回答、以可执行奖励做 GRPO。在 Qwen-3.5-9B 上跨代码、数学和金融评测，选题与生成两部分带来互补增益，域外基准上平均 pass@1 比基座提高 7.69 个百分点。

### 4. Feynman-0 Flash：只在物理研究任务上做智能体 RL，五个基准都高于 GLM-5.3-Flash

本场新稿 [Feynman-0 Flash: First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814)（已打开摘要页；Xiangyi Li 等 13 位作者）与项目页 [benchflow.ai/feynman-0](https://benchflow.ai/feynman-0)（已打开）。作者从 GLM-5.3-Flash 出发，在物理学家编写的物理研究任务上做智能体 RL，奖励只来自程序化测试。只在物理上训练，它在所跑的五个基准上都高于 GLM-5.3-Flash，其中包括编程类的 Terminal-Bench 4.0。项目页列出 pass@1：FrontierPhysics 1.5% → 7.1%，Terminal-Bench-Science 4.8% → 10.0%，Terminal-Bench 4.0 35.8% → 37.9%；其中 GLM-5.3-Flash 在前两项的分数来自 Artificial Analysis（FrontierPhysics 重标定到 56 题），Terminal-Bench 4.0 来自官方 Claude Code 排行榜条目。摘要写，在全部试验里，它解出而 GLM-5.3-Flash 未解出的 6 个任务中有 5 个不在物理范围内；案例分析指向对照任务标准检查输出、长时间持续推进等通用研究行为。项目页称权重为 14.6 GB 的 adapter，叠在 GLM-5.3-Flash 的 328 GB FP8 权重上，需要 8 张 80 GB GPU，目前在 Hugging Face 申请访问，称之后对所有人开放。详见 [feynman-0-flash-science-rl.md](feynman-0-flash-science-rl.md)。

### 5. 步数上限排行榜可能选错编程智能体：同一批运行，两种打分给出相反的赢家

本场新稿 [Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent](https://arxiv.org/abs/2612.06816)（已打开摘要页；Amit Singh Bhatti、Vishal Vaddina；AAAI-27 Agentic Software Engineering Workshop）。编程智能体排行榜常在步数上限下比较模型，并从一次较长运行里读出更短上限的分数；SWE-bench 排行榜的图只把在该步数内提交了通过答案的任务算作解决（completion-only）。但步数用完的智能体仍留下代码，这些代码往往已能通过隐藏测试；作者改按停下时的代码打分（stopped-state）。

预注册测试把 GPT-5.4-mini 与 MiniMax-M3 在 150 个留出的 SWE-bench Verified 任务上、两种 harness 下真实停在 30 步，同一批运行两种打分：completion-only 下 GPT-5.4-mini 领先 22 和 32 分，按留下的代码打分则 MiniMax-M3 领先 13 和 20 分，四个 95% 区间都不含 0。事后分析去掉 MiniMax-M3 读取了外部代码副本的 93 个任务后，翻转仍在。五个模型的长运行里，completion-only 在 10 步处低估所有模型，terminus-2 上低估 16–52 分。作者的 CURVE 系统逐步给仓库拍快照或回放日志，一次长运行即可得到各个更小上限的 stopped-state 分数；在四个模型–harness 单元中有三个与真实 30 步运行一致，额外容器时间约为智能体运行的三分之一。

### 6. Nacra：把大规模智能体评测与 RL rollout 的调度、审计和轨迹存储做成开源控制平面

本场新稿 [Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments](https://arxiv.org/abs/2612.06559)（已打开摘要页；Yuan Gao 等）。作者认为模型服务（vLLM、SGLang）和分布式 RL（verl、OpenRLHF、AReaL、slime）的开源基础设施已较成熟，但大规模执行交互式智能体环境这一层仍然各自拼凑：跨异构算力和沙箱调度试验、区分基础设施故障与模型失败、任务版本管理、防凭证泄漏、把原始轨迹变成可查询训练数据。Nacra 是 Apache 2.0 开源的轻量控制平面，把这一层与 GPU 推理和训练解耦；单个确定性控制平面服务以只追加、哈希链事件日志保存全部运行状态，同时服务人类操作者（CLI/HTTP）和 AI 编程智能体（MCP），权限由服务端统一执行并设人类专属审批。放置、合格判定和 reward-hacking 审计规则交给用户编写的 CEL 策略和经 MCP 连接的 LLM 裁判；基础设施故障、被作废的 exploit 和过期运行不会带数值奖励；任务修改按子树粒度只使受影响的证据失效；去除秘密后的 rollout 以可寻址去重的压缩归档存储，并建可重建的 Parquet/DuckDB 目录。摘要报告：单控制平面进程持续 344 次试验/分钟，2,144 次调用的授权审计零不匹配，rollout 存储缩小 5.6 倍（逐 token logprobs 缩小 16.4 倍），新用户首次通过试验 15.4 秒，内置 Harbor、OpenEnv 和 NeMo Gym 适配器。

### 7. 安全工具调用：只在“无论缺失事实如何都有合法收尾”时才允许开始写调用

本场新稿 [Safe Tool Calls under Hidden Facts and Uncertain Intent](https://arxiv.org/abs/2612.06620)（已打开摘要页；Jipeng Li、Yanning Shen；62 页）。工具调用助手常常在还不知道决定调用是否被策略允许的事实、或用户想要哪种效果之前，就开始写调用。作者指出，安全条件是存在一个无论缺失事实取何值都合法的收尾；“每个事实取值各有合法收尾”不够，因为助手必须在得知取值前写出一个收尾。他们证明逐 token 执行这一检验的解码器在任何书写顺序下都不会开始一个无法安全完成的调用；对独立事实上一组 CNF 规则写成的策略，该检验是线性时间的，而较弱的检验是 coNP 完全的。规划器保留既安全又推进请求的动作，只有当合理的几种理解对应不同下一步时才向用户追问。预注册研究在 588 个留出任务、掩码扩散模型 LLaDA-8B 上：受策略约束的解码器没有尝试任何被禁止的调用；把解码限制在规划器动作内完成了 85.7% 的任务，拒绝采样为 45.1%；只在理解分歧时追问，完成的歧义请求与“只要有多种合理理解就问”一样多，但问题数从 174 降到 81。在另外五个模型和 745 段人工客服对话上的复现显示：小模型需要约束，而到 32B 参数时不受约束的模型也不再尝试被禁止的调用，但知道何时追问仍有帮助。

### 8. DWC：在线策略蒸馏不必等整条 rollout 结束，也不必算全词表 KL

本场新稿 [Distillation Without Completion: Decoupling On-Policy Distillation from Full Vocabularies and Full Rollouts](https://arxiv.org/abs/2612.07748)（已打开摘要页；Yuyang Zhang、Yuxin Li；代码 [dwe-lab/DWC](https://github.com/dwe-lab/DWC)）。标准在线策略蒸馏（OPD）在每个 token 上计算全词表 KL，并沿用 RL 的回合循环，等所有 rollout 结束才更新。作者认为这两点都不是 OPD 固有的：教师监督只需一小组采样候选，因果的教师反馈只依赖当前前缀。DWC 在词表侧只在学生采样的候选子集上算受限前向 KL，省去教师和学生的稠密输出投影；在 rollout 侧提前提交定长窗口，用随机边界停止裁掉长尾，并复用重算的前缀获得额外监督；跨多个更新窗口时用滞后同步和同步边界终止，避免跨版本重建 KV cache。单张 H100 上，DWC 相对 Full OPD 把受监督 token 吞吐提高 29.1%（3,634 对 2,814 obs/GPU-s），数学推理蒸馏快 1.61 倍（3.32 对 5.36 小时），六个基准宏平均准确率从 53.41% 升到 55.02%。

## 同场其他相关新稿（未单独成条）

- [What Does Cross-Source On-Policy Distillation Transfer?](https://arxiv.org/abs/2612.06556)：在 Qwen3 与 Gemma 3 上比较数学、代码、聊天三类 prompt 做 OPD。各来源都能提高跨域基准和一些共有行为，但在无关数字提及、格式遵循、回答长度等行为上方向不同；域内 prompt 主要在学生起点远低于教师时占优。Qwen3 中不同来源的参数更新近乎正交。
- [VISTA](https://arxiv.org/abs/2612.07534)：多教师 OPD，保留路由专家为主要监督，用重要性采样估计教师池修正；Qwen2.5 上达到精确教师池平均恢复的 97.3%，每条 rollout 1.50 次教师评估（精确池为 3 次）。
- [Action-Contrast DPO](https://arxiv.org/abs/2612.06988)：工具集成推理中，在同一状态下对“直接回答”与竞争动作做局部偏好优化，不需教师生成轨迹；六个数据集上优于匹配的模仿与路由基线，并减少过度拒答。
- [ReActOPSD](https://arxiv.org/abs/2612.07712)：指出错误推理会同时偏置学生动作和教师判断（reasoning-induced action lock-in），用“重新考虑”标记连接交互中的动作恢复与训练中的定向教师提示；Qwen2.5-1.5B 在 ALFWorld 达 90.71%，比 GRPO+OPSD 高 20.71 个百分点。
- [Harness Sensitivity Audit](https://arxiv.org/abs/2612.06911)：每次只改一个 harness 设置（19 项、7 类），同时看成功率与路由、依据、核验、恢复四类行为；SOP-Bench 上 11 个模型。排在真实工具后的 30 个相似工具最多使成功率降 9 个百分点（混排时 24 个百分点）；一条简短的重查规则可找回瞬时为空结果所损失成功的 57–70%。与 12-05 简报的 HarnessTax 同属 harness 影响评测的主题。
- [CoEvo-RSI](https://arxiv.org/abs/2612.06756)：模型与 harness 的长程递归共同进化，按对方最近一次更新的实测效果和历史干预结果加权的失败归因给任务打分；40 轮、四个基准上持续提升。
- [MiniMax Sparse Attention 2](https://arxiv.org/abs/2612.07395)：MSA2 已部署在 MiniMax-M4 的每一层注意力，KV cache 相对 M3 缩小 4 倍；M4 中对 MSA2 的介绍已见 [minimax-m4.md](minimax-m4.md)，本批不重复展开。
