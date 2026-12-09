# 每日科研简报归档（2026-11-10）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-10（北京时间）
- Nature: 实验室公告 / 论文摘要摘录；仅记录实际打开过的来源（Anthropic/Meta/OpenAI 公告页、arXiv abs、X 帖）
- Note: 周一早间（北京），arXiv `/list/*/new` 已显示 Monday, 9 November 2026 新挂牌。

## 重要条目

### Anthropic：Claude Fable 5.2 / Mythos 5.2
- Source: [Anthropic 公告](https://www.anthropic.com/claude-fable-and-mythos-5-2)；X [@AnthropicAI](https://x.com/AnthropicAI/status/2119867707546071125)（2026-11-09）
- 同一底层模型：Fable 5.2 公开可用（强化 cyber/bio 防护），Mythos 5.2 走 Life Sciences / Cyber Verification。宣称相对 5.1 输出最高约 **30%** 更快；标价 **$8/$40** per M input/output（可选 fast mode **$16/$80**，速度最高约 **2.5×**）。表内高点包括 FrontierCode 2.0 **49.1%**（Xhigh）、FrontierSWE v2 **69.9%**、AutomationBench **51.4%**、Terminal-Bench-Science 0.1 **74.6%**（Mythos **75.3%**）、OSWorld 2.1 partial **89.3%**、RoboDojo Sim **64.9%**、HLE with tools **74.2%**、RLI High **41.3%**。叙述实验：约 **1000** 个 Fable 5.2 agent 在约 **30** 小时内形式化费马大定理证明（同设定 Opus 5.5 约 18 小时仅约 **26%**）；另称完成两项黑洞相关开放物理计算、AAV 衣壳结构预测等。安全侧称蒸馏防护相对此前降低 distill 数据收获 **90–99%**。
- 为何重要：名单内实验室的前沿「技术攻坚」档位更新，直接牵动 agentic coding / 科学 agent / cyber 评测与定价。

### Meta：Muse Ember（面向重复 agent 子任务的小高效模型）
- Source: [Meta Research Blog](https://research.meta.ai/blog/muse-ember)；X [@AIatMeta](https://x.com/AIatMeta/status/2119853591703998787)（2026-11-09）
- 「最小、最高效」多模态模型，定位 tool call / 编码子任务 / 路由 / 抽取 / 长文档；**1M** 上下文、最高 **512K** 输出；API `muse-ember-1.0`，**$0.10/$0.50** per M in/out（≤200K prompt；更长 prompt 另价）。自称相对 Haiku 5.5 最佳分约 **1/3** 成本；Artificial Analysis Index（max）**36** 与 Haiku 持平、高于 GPT-6 Luna **28**。Agent：AutomationBench-AA **37.8** vs Haiku **13.9** / Luna **20.2**；Agents' Last Exam **61.6**；Terminal-Bench 4.0 **40.9**；Coding Agent Index-AA **46**；OSWorld 2.1 partial **69.5**。称由 Muse Wonder Full 训练而得。
- 为何重要：把「编排用大模型 + 海量子 agent 用小模型」产品化；与 tool use / harness 成本结构直接相关。

### OpenAI：Control Room（研究侧推理工作负载急停）
- Source: [OpenAI Control Room](https://openai.com/index/control-room)；X [@OpenAI](https://x.com/OpenAI/status/2119913172039868579)（2026-11-09）
- 中央系统跟踪研究基础设施上的模型工作负载（含训练/评测中的 agentic sampling、数据处理），并在安全/安全事件时急停。决策后最长约 **35** 秒内阻断进一步模型输出（授权缓存导致）；引擎在每次推理前向 Control Room 校验 `job_id`。要求每个做 agentic inference 的研究负载关联已批准 safety case；与 misalignment monitor 集成；Control Room 自身故障时 **fail-closed**（拒绝对外推理）。已部署于研究侧；对外 serving 栈另有既有下线能力。
- 为何重要：把「前沿 RL / agentic 采样」的运行时急停做成独立于 workload 代码的推理层保障，是训练安全工程的可复用范式。

### EMERGE：分解式 Emergent Misalignment 基准
- Source: [arXiv 2611.08569](https://arxiv.org/abs/2611.08569)（Domingues, Akhtar, Yun, Chen, Fluri, Hedström）
- 指出现有 EM 评测对题集/裁判/阈值敏感，且易与能力下降混淆。EMERGE 跟踪八类失配行为相对基座的变化，在 OOD prompt 上对照良性对照，并记录能力/连贯性/拒答。覆盖 **8** 个开源权重模型与 **13** 个微调数据集；发现「总失配率相近」的模型可呈现截然不同的行为剖面。
- 为何重要：把 EM 从单一比率推进到可比较的行为剖面，服务 SFT/微调安全审计。

### 从 Agent Skills 学子 agent 精确授权
- Source: [arXiv 2611.08905](https://arxiv.org/abs/2611.08905)（Yu, Ding, Zhang, Tang）
- 观察 Skills 编码了步骤级工具与文件需求，可作授权监督信号；据此合成任务与轨迹并训练执行+授权。ClawArena-Team 上（Qwen3.5-35B-A3B）：工具权限精度 **+13.4pp**、工作区权限精度 **+24.1pp**、任务成功率 **+11.6pp**；Terminal-Bench 2.1 / SkillsBench 上与既有合成方法可比。
- 为何重要：把「子 agent 该拿什么权限」从结果监督推进到 Skills 程序性知识监督，贴合 tool use / 多 agent 编排。

### Decision Context：跨会话行为记忆（RULE 指令）
- Source: [arXiv 2611.08644](https://arxiv.org/abs/2611.08644)（Vahdat, Vaezipoor）
- 指出现有 agent 记忆偏事实而非程序性纠正。forge_dc 从人类纠正与自评工具失败捕获行为信号，编译为命令式 RULE，并在决策点注入。DC-Bench（**71** 场景、九维行为、真实执行轨迹）：合规率 **95%** vs 朴素检索 **55%**，每查询注入 token 约少 **10×**。
- 为何重要：Agent 记忆从「记事实」转向「在决策点注入可执行行为规则」。

### LLM agent 在低预算分子优化上到底学了什么
- Source: [arXiv 2611.08522](https://arxiv.org/abs/2611.08522)（Qin, Luo, Chen, Xu）
- PMO、50 oracle calls：GPT-4o mini agent 的 sum AUC 在隐藏任务名与策展参考分子后从 **14.44→4.85**；仅陈述 oracle 形式约 **5.39**；无 LLM 的确定性检索基线 **12.16**（约满配 agent 的 **84%**）。对接蛋白+AutoDock Vina 时，单编辑随机游走是强下界。主张两类廉价 sanity check：检索安全的 PMO prompt、对接类优化的随机游走地板。
- 为何重要：给「LLM agent 刷分子优化榜」泼冷水，强调可检索任务信息与宽松 oracle 景观的贡献。

### FPRT：按学生失败画像选可达轨迹做推理蒸馏
- Source: [arXiv 2611.09042](https://arxiv.org/abs/2611.09042)（Zhu, Wang, Shen）
- 批评学生过拟合教师输出分布；仅掺教师纠错轨迹仍难消分布错配。FPRT 用重复采样刻画每题错误率与错误一致性，按失败模式选择学生「实际可达」的训练信号。
- 为何重要：推理蒸馏/SFT 数据选择从「教师好不好」转向「学生能不能学」。

### QMAC：语义流形上的指令数据分布匹配筛选
- Source: [arXiv 2611.08495](https://arxiv.org/abs/2611.08495)（Sun, Yang, Chen et al.）
- 把指令数据选择写成多频带特征函数匹配 + 质量过滤；在 **4** 类数据、**8** 目标模型、**44** bench 上评测，称优于既有筛选基线，并在多种模型/预算组合上超过全量数据训练。
- 为何重要：SFT 数据筛选从多样性/重要性启发式推进到显式分布匹配。

## 信息几何 / 目标跟踪

### 信息几何（Fisher / 自然梯度）
- Source: [arXiv 2611.08997](https://arxiv.org/abs/2611.08997)（Marco Miani，DTU 博士论文摘要页）
- 提出协方差为 Fisher 信息矩阵零空间投影的退化高斯后验，兼顾校准与复杂度；并讨论 Amari 信息几何中参数扰动的正交子空间分解，以及非线性 Laplace 近似的错位问题。属理论/校准向长文，非新算法刷榜，但明确落在 Fisher / IG 传统。
- 近 48h 未见 Amari 学派核心新方法挂牌；今日以该 Fisher 零空间后验论文为相关更新。

### 目标跟踪（MOT / 跨相机）
- Source: [arXiv 2611.08976](https://arxiv.org/abs/2611.08976)（Nguyen et al.）
- 形式化 Referring Multi-Target Multi-Camera Tracking（Refer-MTMCT）；Refer-CityFlow：CityFlow 上 **96** 视频 / **40** 路边相机、**660+** 跨相机一致轨迹、**4362** 轨迹描述、**7699** 查询（含 **50** 人 **1699** 真实用户查询）。四相机 Scenario 02：单相机 referring tracker 对真实用户查询 HOTA 约 **14.95–18.28**，评估的跨视角直接迁移约 **0.05** HOTA；并给出 M3Track 参考框架。
- 为何重要：把语言指定目标从单相机 Refer-MOT 推到稀疏重叠的多相机身份一致轨迹，是 MOT 与语言 grounding 的交叉大事件。

### 招生/职位
- 近 48h 未打开到信息几何或 MOT 方向明确 PhD/博后招聘帖。今日无重要更新。

## 其它值得记的动态
- [Sergey Levine](https://x.com/svlevine/status/2119672075589726281)（2026-11-09）：CoRL 将讲 Flow Reversal Steering——把 VLM「提示」传给扩散式 VLA；另有 RLT（样本高效真机 RL 适配 VLA）与 OmniVLA 实时边缘+远端推理报告。
- Nathan Lambert 等周末帖多为开源中文模型份额 / 宏观评论，无新论文公告。
