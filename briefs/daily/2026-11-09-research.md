# 每日科研简报归档（2026-11-09）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-09（北京时间）
- Nature: 论文 / 实验室公告摘录；仅记录实际打开过的来源（arXiv 摘要/HTML、X 帖）
- Note: 周一早间（北京），arXiv `/list/*/new` 仍显示 Friday, 6 November 2026（周末无新挂牌；美东周日晚约 8 点前周一清单通常未出）。本条补周五清单中昨日未展开的 OPD/SFT–RL/Agent 工作，以及周末仍在扩散的 X 动态。

## 重要条目

### Salesforce：Strong-to-Weak OPD 相对 GRPO 的 FLOPs 效率（self-GRPO / 多教师）
- Source: [arXiv 2611.08453](https://arxiv.org/abs/2611.08453)（Liu, Li, Pang et al.；Salesforce AI Research / UIUC）
- 在匹配训练 FLOPs 下系统比较 reverse-KL on-policy distillation（OPD）与 GRPO。外部 post-trained 教师时，OPD 在多数设定上不如 GRPO 的 accuracy/FLOP，且常出现回答长度膨胀。教师改为学生自身的 GRPO checkpoint（self-GRPO）后，数学上 OPD 可用约 **50×** 更少的蒸馏 FLOPs 追回该 checkpoint 精度（默认 8-rollout 约 6×）。跨域时：先训各域 GRPO 专家，再用 multi-teacher OPD 合并；蒸馏阶段仅占专家训练 FLOPs 的 **5.2%**（2 域）/ **8.0%**（4 域）；合计后相对 joint GRPO 在 2 域 mix 上总 FLOPs 少约 **42%**。作者还对 406 篇 OPD 预印本做了审计：宣称相对 GRPO「更便宜」且用 FLOPs 度量的为 0。
- 为何重要：直接回应近两周 OPD 热潮与 Targeted Guidance / AttnSR 同一条线——稠密 token 监督何时真比 outcome RL 省算力；并给 DeepSeek-V4 / Kimi K3 等「多教师 OPD」工程配方提供了匹配算力的实证。

### LoRA 在 SFT 与 RL 下的谱与子空间动力学
- Source: [arXiv 2611.08414](https://arxiv.org/abs/2611.08414)（Liu, Wang, Dong, Lei）
- 在数学推理任务上跟踪 LoRA 更新的奇异谱与子空间：RL 在各种学习率下谱更集中，SFT 在中等学习率下谱扩展；小学习率时 RL 的奇异子空间旋转远快于 SFT。逐项插值后，定位到 **group-mean baseline subtraction**（GRPO 类优势基线）是两种反差的来源。据此分别改 SFT（压平全更新谱）与 RL（压平当前 LoRA span 外部分以促旋转），多数设定优于对照。
- 为何重要：把「同一 LoRA、同一优化器、为何 SFT/RL 行为不同」落到可测的几何量，并给出分阶段改更新的处方。

### Princeton：Scientist World（把论文变成可执行 AI-Scientist 环境）
- Source: [arXiv 2611.08478](https://arxiv.org/abs/2611.08478) / [HTML](https://arxiv.org/html/2611.08478v1)（Lu, Konan, Liu；Princeton）；站点 [ai-scientist.world](https://ai-scientist.world)
- 无人环路把论文建成可执行环境（复现→任务设计→打包→独立验证）。首批 **1000** 个已验证环境；约 6400 小时研究轨迹。评测：improve 模式约 **84%**、innovate 模式约 **74%** 的尝试超过论文复现基线。用轨迹 SFT+GRPO 把 Qwen3-8B 想法质量（固定前沿执行器）从中位 FNI 41→84→106，达到前沿 cohort 锚点。
- 为何重要：把「AI-Scientist」从固定手工 bench 推到可随文献扩张、以真实实验为奖励的世界模型；与 agentic RL / 研究 agent 评测直接相关。

### Terminal-Bench：把 agentic bench 当软件做持续校验（Chris Ré 等）
- Source: [arXiv 2611.08417](https://arxiv.org/abs/2611.08417)（Buchanan, Zhou, Linderman, Ré）
- 提出 benchmark maintenance debt：模型进步后合法解被旧 verifier 拒、基础设施变更使任务假设失效。给出社区报告 + 产物 + agent traces + 自动 oracle + 人工门控修复的持续校验流程，并应用到 Terminal-Bench 2.0。
- 为何重要：名单相关 Christopher Ré；与周末 Terminal-Bench / harness 对比讨论同一评测债问题。

### CoRD：用耦合 rollout 补 OPD 的教师态盲区
- Source: [arXiv 2611.07959](https://arxiv.org/abs/2611.07959)（Chen, Li, Rao et al.）
- 标准 OPD 只在学生自己的轨迹上监督，教师会到而学生不到的状态很少被对齐。CoRD 用 speculative decoding 的最大耦合，在学生–教师几何插值分布上采样，尽量少干预。Qwen3/Qwen3.5（0.6B–4B）六套学生：相对 OPD，五套公开数学 bench 上 pass@1 高 **0.9–2.0**、pass@8 高 **1.2–3.4**（等步数与数据）；冻结教师态上 4B 学生 16 步达到的 gap closure，OPD 80 步仍达不到。
- 为何重要：周五 OPD 波次中机制清晰的一条；同日还有 SD-OPD（2611.07722，数学 avg@16 相对 OPD +7.76–10.37pp）与 O²PD（2611.07731）等。

### Agent-R²：真实来源合成生产力 agent 数据
- Source: [arXiv 2611.08219](https://arxiv.org/abs/2611.08219)（Pan, Wang, Yan et al.）
- 从职业种子、语料工作流证据与真实网页文件合成；10k 候选→**4k** 带多格式附件与可交付物级 rubric 的任务。SFT + rubric RL 训 Agent-R²-4B：GDPval **51.0% vs 48.0%**、OfficeQA **14.8% vs 13.8%**，超过 Qwen3-235B-A22B-Thinking-2507；并报告缓解「未充分 grounding 就交表面可交付物」的捷径行为。
- 为何重要：tool use / 长程生产力 agent 的数据瓶颈与「真实文件环境」合成路径。

## 信息几何 / 目标跟踪

### 信息几何（Fisher / 自然梯度 / 最优传输）
- 近 48h 无更新于周五之后的核心新挂牌；仍以 FedFiOT（2611.06783）与 ISAC 有限字母干扰 Fisher 信息（2611.07577）等为最近相关。今日无重要更新。

### 目标跟踪（MOT / PMBM / PHD）
- 近 48h 未见新的核心 MOT/PMBM/PHD 重要投稿（最近相关仍为 11-03 的 TAQ-MOTR 2611.05205）。今日无重要更新。

### 招生/职位
- 近 48h 未打开到信息几何或 MOT 方向明确 PhD/博后招聘帖。

## 其它值得记的动态
- [Nous Research](https://x.com/NousResearch/status/2119501958981857543)（2026-11-08）：Hermes Agent 上线官方 Security 插件（@mark_s）：先画攻击面与信任输入，再并行子 agent 查候选并对照代码核验。另发帖称「可随时改模型/代码且不告知」像在流沙上建设。
- [Richard Sutton](https://x.com/RichardSSutton/status/2119142310894334262)（2026-11-07）：「Brute force computation is not enough for intelligence… The science of AI is far from finished.」；[Denny Zhou](https://x.com/denny_zhou/status/2119300509849047059) 以「The Bitter Lesson 2.0」引用。
- [@karpathy](https://x.com/karpathy/status/2119569027937063405) 等周末帖多为 TristanTube / 信息流噪声讨论，无新论文公告。
