# 每日科研简报归档（2026-11-11）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-11（北京时间）
- Nature: 实验室公告 / 论文摘要摘录；仅记录实际打开过的来源（Google/DeepMind/OpenAI 公告、arXiv abs 与 /new 列表、Ai2 Greenhouse 职位页、X 帖）
- Note: 周二早间（北京），arXiv `/list/*/new` 显示 Tuesday, 10 November 2026 新挂牌（约 2611.09897–2611.12886）。周三 11 日挂牌要等当晚 20:00 ET 才发布，本批未纳入。

## 重要条目

### Google：Gemini 4 Carbon 对开发者、企业与 Ultra 用户开放
- Source: [可用性公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)（2026-11-10）；[10 月 28 日首次宣布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)；[模型卡](https://deepmind.google/models/model-cards/gemini-4-carbon/)；X [@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2120219371473617099)
- 定位：公司「最强」模型，面向网络安全与长程 agent 工作流（复杂知识工作、软件工程、科学推理）。相对近日发布的 Gemini 4 Argon，Carbon 用更多 token 做更充分探索、深度推理与延长验证闭环；Argon 仍被定位为多数工程/知识工作的首选。上下文最高约 **1M**（输入+输出合计）。
- 今日可用性公告中的工作流评测：称在 CursorBench 4.0、Perplexity WANDR、Zapier AutomationBench 上排名第 1，且每任务成本不到次优外部模型的一半；与 Artificial Analysis 推出 Multimodal Knowledge Agent（MKA）基准，Carbon 第 2、平均每任务成本不到第一名的 1/6。称在 Hebbia E2E Financial Agentic 上对齐所测最佳模型，并在 Balyasny General Financial Intelligence（23 个前沿配置）居首。
- 10 月 28 日宣布时的网络安全数字（无护栏评测）：SEC-bench Pro **88.2%**（找漏洞）、ExploitGym **54.8%**（利用验证）、CWE-bench **71.0%**（修补）；Artificial Analysis Intelligence Index v5.0 当时报 **59**、第 1。
- 安全（今日公告补充）：375 项 agentic honesty 通过率 **92%**（Argon **70%**）；Gray Swan IPI 攻击成功率 **0%**（10 月 28 日已报）；在以 ExploitBench / CyScenarioBench 为种子的自适应红队环境中拦截 **99%** 攻击轨迹，单次突破率 **0.8%**（Argon **3.1%**）。Fairwind 项目（网络安全卫士）两周前已向部分防御方开放。
- 产品：Google AI Studio / Gemini for business 付费 API 入门价 **$2 / $10** per M input/output，至 **2026-11-30**，之后 **$4 / $20**。Google AI Ultra 用户可在 Antigravity、Gemini 应用与 Search AI Mode 使用。Antigravity 预览 `/swarm`，把单条提示拆成可实时跟踪的协调 agent 组。科学家计划（原向约 **1 万**名科学家免费提供 Argon 六个月最高用量档）扩至 Carbon，滚动录取。
- 为何重要：把「长程 agent + 验证闭环」做成可购买的前沿档，并与 Argon 明确做了成本/深度分工；同时把网络安全防御能力放到 Fairwind 受控通道。

### Google DeepMind：Gemini Robotics 2.5（VLA）
- Source: [DeepMind 博客](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)（2026-11-10）；X [@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2120169787896525104)
- 「迄今最强」视觉-语言-动作模型。在 **200+** 项任务（夹菜、系蝴蝶结、移液等）上，相对既有基线成功率高约 **30%–100%**、完成速度快约 **20%–30%**。支持 Apptronik Apollo 2（五指、22 自由度 SharpaWave 手）与 Franka Duo 等本体。
- 与 Apptronik、Mercedes-Benz 在匈牙利 Kecskemét 与德国 Sindelfingen 在产线上做概念验证：Apollo 2 用 Gemini Robotics ER 跟踪流程、用 2.5 控制手/臂，从散装料箱分拣金属支架并按序装盘，成功率 **96%**。
- 安全：推理时推理引导绕开物理危险，障碍物旁安全完成任务提升 **33%**、人附近提升 **43%**。开源基准 ASIMOV-Jailbreak（数百条伪装不安全请求、数十个场景）；Gemini 4 Argon 越狱抵抗 **99.5%**（前代 Gemini Robotics ER 2 为 **82%**）。目前只向机器人合作伙伴开放，公告未给 API/定价。
- 为何重要：把 VLA 从实验室灵巧任务推到汽车产线的可量化试点，并放出机器人专用越狱基准。

### WorkflowArena：把「运行时编排可执行工作流」做成可测能力
- Source: [arXiv 2611.12856](https://arxiv.org/abs/2611.12856)（Jiang, Niu, Peng et al.）
- 观察：近期 harness 允许模型在运行时实例化 worker 并撰写协调它们的可执行工作流，现有基准要么只看端到端完成，要么在预先指定的结构下评协调。WorkflowArena：**145** 个长程任务、**8** 个专业域（软件工程、形式化数学、法律分析、3D 制作等），隐藏验证器评估集成交付物，并记录全部委派。
- **9** 个模型实验：没有单一配置在所有域都最好。高 effort 下，Claude 模型在 Claude Code 中较少调用工作流但 worker 组更大；GPT 模型在 Codex 中更频繁、以更小单位委派。固定执行模型时，由 Claude Opus 5.5 撰写的工作流能显著提升更弱执行器，说明工作流组织本身是任务表现的可测决定因素。
- 为何重要：把 multi-agent「怎么拆、怎么授权」从开发者预置结构推进到模型运行时编排，并与交付质量联合评估。

### Persona 泛化是可预测的（「在一条线上」）
- Source: [arXiv 2611.12864](https://arxiv.org/abs/2611.12864)（Mukherjee, Goel, Raghunathan, Springer）
- 微调在一个域改变人设后，会在其他域诱发行为变化（如 emergent misalignment 中的广泛不安全行为）。发现域内与域外人设率在多种微调超参下近似服从 **probit-线性**关系，且该关系在 Qwen 与 Llama 等不同家族、不同规模间大致共用。只改学习率、权重衰减、训练时长（不改可训练参数集合）主要沿同一条线移动，降低迁移往往是因为削弱了域内学习；改微调哪些层可以改变斜率——对不安全行为，只微调后面层斜率更浅，能保留较强域内学习并减少域外失配。
- 为何重要：把零散的 persona / emergent misalignment 观察收进可预测、可干预的定量框架，直接服务 SFT 安全。

### Agentic-OPD：从同一次 RL 跑的废弃 checkpoint 里找回丢掉的 agent 能力
- Source: [arXiv 2611.12799](https://arxiv.org/abs/2611.12799)（Bian, Gong, Luo et al.）
- 指出现在做 agentic 任务的 RL（文中为 GRPO）通常只留验证集最佳 checkpoint。同一跑里，该最佳点会做不了更早点过的题，各 checkpoint 能解题的并集远超任一单点。把这些已保存、零额外训练成本的 checkpoint 当作教师池。Agentic-OPD：以最佳验证点为学生、其余为冻结教师；HCN（Highest Coverage Next）按学生未解题的加权覆盖动态选教师，LAD（Locality-Aware Distillation）只在学生失败、且教师更好的问题上、对学生失败 rollout 做局部蒸馏。
- **5** 个 agent 任务域、**24** 个基准/子集：相对初始化最高提升 **7.4** 分。摘要称 4B 学生在 deep search 上超过 GPT-5.6 与 DeepSeek-V4.1（此为论文自述，未独立复核）。
- 为何重要：把「跑完 RL 再做能力回收」立成与改进 RL 算法正交的后处理阶段，贴合 on-policy distillation 在 agent 训练中的用法。

### On-policy distillation 能容忍多少训练–推理错配
- Source: [arXiv 2611.11450](https://arxiv.org/abs/2611.11450)（Yu, Wang, Jiang et al.）；代码 [benyucong/train-inference-mismatch-opd](https://github.com/benyucong/train-inference-mismatch-opd/)
- 量化推理与异步 rollout 会让 rollout 引擎与正在训练的学生不一致。本文将错配统一成 per-token KL（nats/token）。在 7B 学生上，标准 BF16 引擎错配约 **0.0008** nats/token；OPD 在超过该值 **200** 倍时仍基本保住训练质量，再大约高一倍则失败。同样引擎下，两种 RL 方法大约在 **12** 倍与 **60** 倍就失稳。模型相关的 FP8 配方（如保留首/末层或首层 KV 为 BF16）可保住质量，KV cache 容量至少约 **1.93×** BF16；FP8 加异步 rollout 达到与同步 BF16 同等训练质量的时间约为其 **1/1.62**。并给出无需为每个候选配置完整跑训练的准入检查。
- 为何重要：给「用便宜 rollout 做 OPD」画出可测量的错配预算，并解释为何 OPD 比 RL 更能扛量化/异步。

## 信息几何 / 目标跟踪

### 用最优传输与信息几何处理机制–AI 耦合动力系统的不确定性（Part I）
- Source: [arXiv 2611.10563](https://arxiv.org/abs/2611.10563)（Pengfei Song, Yanni Xiao, Shuangshuang Yin；西安交通大学）
- 把含 Universal Differential Equations 的机制–AI 耦合系统中的不确定性，写成概率密度流形上带黎曼度量的能量泛函极小化，并统一描述 Wasserstein 与 Fisher–Rao 等度量下的梯度流；用抽象伴随灵敏度分析给出数值方法。该表述把一批动力系统贝叶斯推断方法放到同一几何框架下。数值实验在固定计算预算下比较后验近似与预测不确定性（合成数据，以及 2020 年 Ontario 日报告病例上的有效再生数推断）。异质性演化例子中，流行选择对应 Fisher–Rao 反应项，性状输运/扩散对应 Wasserstein 项。引用 Amari 信息几何传统。
- 为何重要：今天新挂牌里最明确落在信息几何（Fisher–Rao）与最优传输交叉、并做到动力系统约束推断的一篇。

### 目标跟踪（MOT / PMBM / PHD 等）
- 在 Tuesday, 10 November 2026 的 cs.CV / eess.SP / cs.LG 等新提交列表中，未见多目标跟踪、随机有限集/PHD/PMBM 或视觉多目标跟踪方向的重要新方法挂牌。今日无重要更新。

### 招生/职位
- Ai2（Allen Institute）招 **2027** 夏季研究实习，西雅图现场、通常 **12** 周，国际申请者可申请、可办签证。报酬按在读学位年薪折算公布：本科 **$94,320**、硕士 **$106,110**、博士 **$140,000**（职位页标注）。
  - [AI for Science / Asta](https://job-boards.greenhouse.io/thealleninstitute/jobs/8293615)：面向博士生；主题含 agentic 规划/推理、自动科学发现、文献综合、长程人机协作、post-training 等。滚动受理，若要进入 2027 夏第一轮审稿，请于 **2026-12-10** 前提交。X 侧见 [@allen_ai](https://x.com/allen_ai/status/2120255056859824447) 转发。
  - [Open Ecosystem](https://job-boards.greenhouse.io/thealleninstitute/jobs/8319350)（Olmo / Molmo 等完全开放基础模型；博士/硕士/本科有研究背景均可）：2027 春夏截止 **2027-01-08 23:00** 太平洋时间。
  - [Robotics](https://job-boards.greenhouse.io/thealleninstitute/jobs/8293641)（博士生；世界模型、RL、仿真扩规模、机器人 agent 等）：同一截止 **2027-01-08 23:00** 太平洋时间。
- 近 48 小时未打开到信息几何或 MOT 方向的专门博士/博后招聘帖。

## 其它值得记的动态
- [OpenAI：Businesses in ChatGPT](https://openai.com/index/introducing-businesses-chatgpt)（2026-11-10）公测：企业可在 Business Hub 认领资料、更新信息并看聚合曝光（提及次数、网站点击等，不分享用户对话）。美国合格电商与在线服务可发布 Business Agent，用商家提供的商品/政策信息回答顾客；对话有明确标注、与用户原 ChatGPT 会话及模型独立回答分开。偏产品落地，但是 tool / agent 面向商家的一步。X：[@OpenAI](https://x.com/OpenAI/status/2120216592395174382)。
- [Jason Wei](https://x.com/_jasonwei/status/2120283338640621826)（2026-11-10）做了 2026 年前沿实验室评测使用频率的「benchmark benchmark」，称 HLE、SWE-Bench Pro、DeepSWE、Terminal-Bench 被普遍采用；未打开其配图细节，数字不展开。
