# 每日科研简报归档（2026-11-07）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-07（北京时间）
- Nature: 论文 / 实验室公告摘录；仅记录实际打开过的来源（arXiv 摘要、官方博客、X 帖）
- Note: arXiv 本批次仍以 2026-11-05 提交为主；实验室侧以 2026-11-06 公告为主。

## 重要条目

### Anthropic：Agent Memory 组件与「做梦」整理
- 完整笔记（含宝玉中文长帖全文 + 原文补充）：`anthropic-agent-memory-dreaming.md`
- Source: [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)（2026-11-06）；[X](https://x.com/AnthropicAI/status/2118814753154064501)
- 把 agent 记忆拆成：会话内写 notes、离线 dreaming（对照 transcript 纠错、建 wiki 表征、把笔记上浮到每会话注入层）。引用 Letta/Berkeley sleep-time compute。
- 评测摘录：Stainless 语料 ~35 万文件 / ~420M token，dreaming 从 2→128 session，25 题 criteria 从 13%→48%；wiki+search 约 61% vs 仅 search 53%，约省 2 万 token/题。并购文档问答题上 wiki 87% vs 仅 search 73%。Pokémon：错误地标笔记经 dreaming 纠正后可继续进洞；未纠正则反复掉崖。
- 为何重要：名单内 Anthropic；把「长程 agent 记忆」从产品叙事落到可复现组件与评测。

### OpenAI：BioBasicsBench（湿实验日常分析）
- Source: [OpenAI 公告](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/)（2026-11-06）；[X](https://x.com/OpenAI/status/2118782708767965238)
- 与 Ligo 合作；100 题原始湿实验证据（胶图/菌落/显微/测序等），专家 rubric。xhigh：GPT-6 Astra 均分 **66.7%** vs GPT-5.6 Sol **43.8%**（18,500 次结果汇总）。
- 为何重要：把 agent 科学能力评测从「论文精选图」拉回日常排错与证据不足识别；接续 LifeVal / 安全 agent 线。

### DeepMind：AI agent 加速密码分析（RSA-1024 遗留系统）
- Source: [DeepMind X](https://x.com/GoogleDeepMind/status/2118755418675765656)；[Pushmeet 长文](https://x.com/pushmeet/status/2118752095859794390)（含技术 PDF 链接）
- 人机协作 agent 在遗留 **1024-bit RSA** 上挖出两类弱点；文中强调现代 **2048+** 仍安全。签名填充：攻击者控制约一半及以上签名块时，填充不再提供额外保护；低控制量下新算法相对旧法约 **1600×**（1024-bit 理论估计）。批量分解：额外每个 1024-bit 密钥平均代价相对旧 batch 法约 **30×** 降低；沙盒复现某已解基准密钥相对原结果约 **3.5×** 少 CPU。
- 为何重要：名单内 DeepMind；agent 用于「硬度假设」压力测试的清晰案例（非即时通杀现代加密）。

### Strong-to-Weak OPD vs GRPO 算力效率（Salesforce 等）
- Source: [arXiv 2611.08453](https://arxiv.org/abs/2611.08453)（Liu, Li, Pang, …, Joty, Yavuz）
- 外置 post-trained teacher 时，vanilla reverse-KL OPD 在 matched FLOP 下通常输给 GRPO，且易拉长回复。教师=学生自身 GRPO checkpoint 时，数学上恢复同精度约只需 GRPO 同目标 **1/50** 的蒸馏 FLOP；跨域 multi-teacher OPD 蒸馏阶段约占专家训练 FLOP 的 5.2%（2 域）/8.0%（4 域），合计较 joint GRPO 少 **42%** 总 FLOP（2 域）。
- 为何重要：直接量化「稠密 on-policy 蒸馏 vs GRPO」何时省算力，接续近几日 ORSD / Targeted Guidance 线。

### Scientist World：论文→可运行 AI-Scientist 环境
- Source: [arXiv 2611.08478](https://arxiv.org/abs/2611.08478)（Lu, Konan, Zhuang Liu）
- 首批 **1000** 个已验证环境；前沿 AI-Scientist 在评测中 **74%** 次超过原作者基线；**6400** 小时研究轨迹；小模型 ideation **+158%** 可对齐前沿。
- 为何重要：把「AI 做科研」从单任务 agent 推到可扩展的论文环境世界。

### SwarmEvolve：潜空间 agent 群进化搜索
- Source: [arXiv 2611.08483](https://arxiv.org/abs/2611.08483)（Jiang, Karniadakis）
- 每轮上百低成本 agent 在 latent 推理、传 KV cache、以隐状态距离做 novelty；21 题上均分最高，达其他 SOTA 框架 60 分钟最佳分的中位时间约 **3–8 分钟**；Qwen3-8B 在若干题上改进 AlphaEvolve（前沿 LLM）首解。
- 为何重要：latent 通信 swarm 对科学程序搜索的成本—速度曲线。

### Agent-R²：真实来源合成生产力 agent 数据
- Source: [arXiv 2611.08219](https://arxiv.org/abs/2611.08219)
- 10k→4k 真实多格式附件+deliverable rubric；SFT + rubric RL 得 Agent-R²-4B：GDPval **51.0%** vs Qwen3-235B-A22B-Thinking-2507 **48.0%**；OfficeQA **14.8%** vs **13.8%**。
- 为何重要：小模型 + 真实工作流数据在生产力 agent 上打大 thinking 模型。

### Criteria Exposure：具身自改进是否在过拟合 verifier
- Source: [arXiv 2611.08318](https://arxiv.org/abs/2611.08318)（含北大相关作者；项目页 dagroup-pku）
- 暴露基准成功准则（CE）时分数升得快，但准则微调（指令不变）优势消失，且技能迁移差；提出 instruction-faithful criteria。
- 为何重要：对「coding agent 刷机器人仿真榜」的方法学警告。

### Meta：Muse Wonder 专项能力下放到 Muse / Meta AI
- Source: [Meta 博客](https://research.meta.ai/blog/specialized-models-for-muse-and-metaai)（2026-11-06）；[X](https://x.com/AIatMeta/status/2118768974779634084)
- Active Memory：关键目标信息遗忘约 **2.4×** 下降；Active Memory eval 90% vs 76%。Active Focus：意外约束下完成日常任务约 **67%** 提升。Personal Superintelligence Index 47% vs 38%。
- 为何重要：名单内 Meta FAIR 产品线；记忆/焦点与 Anthropic dreaming 同周对照。

## 信息几何 / 目标跟踪

### FedFiOT：Fisher 加权最优传输做联邦模型合并
- Source: [arXiv 2611.06783](https://arxiv.org/abs/2611.06783)
- 用 Fisher 信息量度参数重要性，引导神经元对齐与聚合；交替最小化共享 Fisher-weighted 目标；one-shot / few-round FL 实验优于对比基线。
- 为何重要：信息几何（Fisher）+ OT 进入联邦合并，贴近 Amari/自然梯度相关工具箱。

### ISAC 下有限字母干扰的精确 Fisher 信息
- Source: [arXiv 2611.07577](https://arxiv.org/abs/2611.07577)（Han, Meng, Liu, Masouros）
- 平坦衰落下有限字母干扰的精确 FI = 无干扰 FI × (1−γ·MMSE_C(γ))；高斯干扰最差；有限字母干扰的 CRB 损失在中等 INR 达峰、高 INR 消失。
- 为何重要：传感/跟踪相关 FI 分析，非 MOT 本体但属 eess.SP 目标参数估计几何。

### 目标跟踪（MOT / PMBM / PHD）
- 近 48h cs.CV 检索未见新的核心 MOT/PMBM/PHD 重要投稿（最近相关仍为 11-03 的 TAQ-MOTR，已在 11-05 简报）。今日无重要更新。

### 招生/职位
- 近 48h 未打开到信息几何或 MOT 方向明确 PhD/博后招聘帖。

## 其它值得记的动态
- [@svlevine](https://x.com/svlevine/status/2118749843019665665) 转发 ADA（sim→实验分布对齐，理论基础近 inverse RL；[arXiv 2510.02259](https://arxiv.org/abs/2510.02259)）。
- [@allen_ai](https://x.com/allen_ai/status/2118708454378402266) ToyBlocks 开源桌面机器人仿真（[GitHub](https://github.com/allenai/ToyBlocks)）；Molmo2+ManiFlow 真机拼词 15/30 vs 仿真 111/200。
- Anthropic Science 客座文：[Teaching AI to build scientific models](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)（SBI / 模型族分布 / 解释性）。
- OpenAI×FMF：[jailbreak 网络威胁评级框架](https://www.frontiermodelforum.org/updates/introducing-the-fmf-jailbreak-rating-framework-for-frontier-cyber-threats/)（[X](https://x.com/OpenAI/status/2118795218099253606)）。
