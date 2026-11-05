# 每日科研简报归档（2026-11-05）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-05（北京时间）
- Nature: 论文 / 实验室公告摘录；仅记录实际打开过的来源（arXiv 摘要/HTML、X 帖）
- Note: arXiv 本批次主要为 2026-11-03 提交（周三大批量）。

## 重要条目

### Targeted Guidance：用文本反馈稳住 agentic RL（Cursor Research × Berkeley）
- Source: [arXiv 2611.05266](https://arxiv.org/abs/2611.05266)（Kevin Frans, Alexander M. Rush, Sergey Levine, Pieter Abbeel, Ashvin Nair；Cursor Research / UC Berkeley）
- 问题：朴素 on-policy RL 对「基座策略支撑外」的准则（新工具格式、多风格约束）学不动，因为只有标量奖励、没有「怎么改」的方向。
- 方法：targeted guidance = 失败 turn 上注入文本反馈，对「同权重 + 反馈上下文」的专家做 on-policy self-distillation（反向 KL），并与 per-criteria GRPO 奖励并用；蒸馏只作用失败 turn，且建议覆盖 thinking token。
- 实验：Qwen3-Coder-30B 多轮 coding agent；多风格准则上 TG 全面优于 GRPO/OPSD/Online SFT/LaTRO/Verifree，同时 coding pass-rate 与 baseline GRPO 持平（约 0.33）。
- 为何重要：名单内 Levine/Abbeel + Cursor Research，直接针对 tool-calling agent 的探索瓶颈与 OPSD 稳定性。

### You don't need long context（NVIDIA）
- Source: [arXiv 2611.05306](https://arxiv.org/abs/2611.05306)（Peter Belcak, Saurav Muralidharan, …, Pavlo Molchanov）
- 256K vs 16K 上下文下，开源前沿模型每生成 token 成本可差 **3.6–7×**。
- 频繁压缩（EoCC）在 SWE-bench / Terminal-Bench / FRAMES / τ² / BFCL 等长程任务上，相对全历史基线大多 ±2–5 ppt，估算成本节省约 2–9×；长输入任务用选择性读取 + 压缩甚至可大幅涨分。
- Single-Action Compaction：每上下文只做一步动作，Opus 4.5 在 SWE-Verified 70.2%（基线 70.0）、TB 51.8%（基线 47.2）；提出 Semantic State Space Models（SSSM）。
- 为何重要：系统性挑战「必须长上下文」叙事，对 agent harness / 成本结构冲击大。

### PEARL：事后抑制错对齐行为且抗再激活（Princeton / UIUC / Thinking Machines）
- Source: [arXiv 2611.05358](https://arxiv.org/abs/2611.05358)（Luxi He, Pengcheng Jiang, Jifan Zhang, Jiawei Han, Danqi Chen）；[代码](https://github.com/pat-jj/pearl)
- 两类 model organisms：窄触发（提示植入错误选项作弊）与宽触发（不安全代码 → 涌现式错对齐）。
- PEARL：GRPO 变体，用缓存的 organism 轨迹前缀作对抗起始状态再采样续写；三维评估：即时抑制 / 再训练耐久 / 能力保持。
- GPT-OSS-20B 宽触发：PEARL 错对齐率约 1%，Type-1 再激活至 18k insecure 样例仍约 1.7%；窄触发 exploit 率约 2.0%。
- 为何重要：把「浅层对齐」问题操作化成可测的事后抑制协议，名单相关 Danqi Chen / Thinking Machines。

### PCD 几何理论与 AEGIS 损失（NTU / CUHK）
- Source: [arXiv 2611.05003](https://arxiv.org/abs/2611.05003)（Hang Chen, Jiaying Zhu, Wenya Wang）；[代码](https://github.com/Zodiark-ch/SFT-Conflict)
- 用 superposition 特征干涉 + 输出 Laguerre–Voronoi 几何自底向上解释 SFT 普遍能力退化（PCD），统一六类缓解范式并指出极限。
- 证明 one-hot 交叉熵 alone 无法独立解决 PCD；提出 AEGIS：在竞争 token 方向上约束激活 margin 漂移。
- 3 族模型 × 14 SFT 任务，目标任务与普遍能力同时优于各范式代表方法，算力约标准 SFT 的 **1.3×**。
- 为何重要：把「alignment tax / catastrophic forgetting」接到可操作的激活几何与损失设计。

### MoeResQ：MoE 上端到端 FP4 RL 要对齐训练–推理对称纠正（Huawei）
- Source: [arXiv 2611.04376](https://arxiv.org/abs/2611.04376)
- 稠密模型上有效的 RolloutResQ（只纠正 rollout）在 MoE 上无效甚至更差；根因是 router 离散选专家放大训练–推理不对称。
- MoeResQ：训练与推理两侧对称 residual correction；Qwen3-30B-A3B + GRPO，AMC23 相对 BF16 差距从 −19.9 收至 −0.65（experts-only 约 −0.49）。
- 为何重要：把「训练–推理 mismatch」从稠密扩展到 MoE 路由，与昨日 Fair Cast（bf16 舍入）形成连续工程线。

### Direct Nash Optimization 独立复现（DNO-Prct）
- Source: [arXiv 2611.05373](https://arxiv.org/abs/2611.05373)
- Llama 3.1 8B Instruct：AlpacaEval 2.0 LC win rate vs GPT-4o 从 31.7% → 45.3%（三轮）；同族开源 annotator 保留 GPT-4o annotator 增益的 62%/82%。
- 注释：实验跑于 2024 年当时可用模型/API。

## 信息几何 / 目标跟踪

### TAQ-MOTR：跟踪感知的检测 query 形成（端到端 MOT）
- Source: [arXiv 2611.05205](https://arxiv.org/abs/2611.05205)（2026-11-03）
- Tracking-by-propagation 里检测 query 应发现未跟踪目标并为困难轨迹提供当前帧证据；指出现有方法多沿用单帧检测 query 形成方式之不足，提出 tracking-aware 检测 query 形成。

### 信息几何相关（同日提交，摘要级）
- [Variational Learning with Lie Group Exponential Families](https://arxiv.org/abs/2611.04513)：用李群指数族做变分学习，处理参数约束与低方差梯度。
- [A Bayesian-Geometric Reading of Classical Model-Based Optimal Design](https://arxiv.org/abs/2611.04450)：把 D/T/A 等最优设计准则读成先验–后验期望差异的渐近首项（经 FIM / BvM）。
- 招生/职位：近 48h 未打开到新的信息几何或 MOT 方向 PhD/博后明确招聘帖；若有需求可下周专项搜 scholarshipdb / 实验室页。

## 其它值得记的 X / 实验室动态
- [@natolambert](https://x.com/natolambert/status/2118137858112499779)（2026-11-05）：「Post-training and post-post-training are really different arts」。
- [@OpenAI](https://x.com/OpenAI/status/2118119451401048497)：自治漏洞发现/利用/修补流水线，单次运行验证并生成 948 个 Linux 本地提权漏洞补丁，API 花费约 $1.21M（约 $1,279/漏洞）；属安全工程发布，非学术论文。
