# 每日科研简报归档（2026-11-03）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-03（北京时间）
- Nature: 论文 / 实验室公告 / 技术报告摘录；仅记录实际打开过的来源
- Note: arXiv 最新可检索批次仍停在约 2026-10-30（周末空窗后周一早晨）；MOT 无新于昨日 TQC 的重要条目。

## 重要条目

### Anthropic Residency（招生/转岗机会）
- Source: [Alignment 博客](https://alignment.anthropic.com/2026/anthropic-residency/)；[@AnthropicAI 帖](https://x.com/AnthropicAI/status/2117343929960112486)（2026-11-02 19:51 UTC ≈ 北京时间 11-03 03:51）
- 付费固定任期研究项目：6 周 / 3 个月 / 6 个月；面向定量学科教授、技术创始人、staff 级工程师；**不要求 ML 背景 / PhD / 论文**。
- 报酬：$350k–$500k/年等价（按任期折算）；截止 **2026-11-22**；期望 2027-01 发 offer。偏 SF，短任期可远程。
- 导师含 Ethan Perez、Evan Hubinger、Samuel Marks、Nicholas Carlini、Jascha Sohl-Dickstein 等；方向含 scalable oversight、interpretability、AI control、RL 环境管线等。
- 为何重要：对齐/安全方向的高补偿转岗通道，且明确欢迎非 ML 定量背景。
- @dotey 同题中文长帖归档：见 [anthropic-residency-2026.md](anthropic-residency-2026.md)（含待遇/导师/申请链）。

### OpenAI LifeVal：日常任务上的 agent 评测
- Source: [OpenAI LifeVal](https://openai.com/index/lifeval/)（2026-11-02）；二手汇总 [AIA Affairs](https://www.aiaffairs.com/technology/openai-lifeval-everyday-tasks-benchmark/)
- 基于 ATUS / Multinational Time Use + **3,995** 人代表性调研，覆盖照护、健康、教育、家务行政、理财、购物、政务等。
- 官方示例分数：幼儿园入学短名单 93.1%；洪灾志愿组织 98.0%；找房并加 deed 到 cart 100%；远程陪看比赛 96.3%；糖尿病餐食计划 90.4%。
- 二手报道称 OpenAI 评估上 GPT-6 Astra 平均奖励 **80.6%**，GPT-5.2 **49.3%**（官方页正文未见总表，以二手为准）。
- 为何重要：把「个人助手 / browser·computer·connectors」能力从学术榜拉到真实生活任务；与 GDPval 互补。

### CRoS：用打乱顺序的 CoT 做 RLVR 因果奖励
- Source: [arXiv 2610.42054](https://arxiv.org/abs/2610.42054)（2026-10-30，UNC / Mohit Bansal 组）
- 问题：现有 CoT 因果度量（截断 / 注入错误）会改动步骤内容，用作奖励会诱发「更短、更少信息、更少自修正」的坏行为。
- 方法：只打乱推理步骤顺序、保留内容（CRoS），与 outcome reward 一并做 GRPO。
- 数字（Gemma-3-4B，Reasoning Gym）：OOD 准确率 **46.8%** vs 最强基线 43.8% / outcome 41.8%；CoT-Pass@K 均值 43.4% vs 41.4%；hint 承认忠实度 **34.0%** vs 20.2%。
- 为何重要：直接打 RLVR「只看答案对不对」的盲点，且对因果奖励的副作用做了机制分析。

### CoHARL：策略权重与可执行 harness 种群共演化
- Source: [arXiv 2610.36469](https://arxiv.org/abs/2610.36469)（UNC / Huaxiu Yao 等）
- 种群 RL：共享策略从多个活跃 harness 的 rollout 学习；proposer 据轨迹改 harness 代码。
- 数字：SWE-rebench 平均 resolved **27.6%**（相对 harness-only +6.4pp、policy-only +7.3pp）；迁移到 SWE-bench Verified **59.8%**（无再适配）；Terminal-Bench 2.0 **36.8%**。
- 为何重要：与「只搜 harness」或「固定 harness 做 RL」对照，说明 agent 接口应与权重一起学。

### RoboArchitect：自动设计机器人 agent harness（不更新权重）
- Source: [arXiv 2610.42141](https://arxiv.org/abs/2610.42141)（Stanford；[项目页](https://roboarchitect-ai.github.io/)）
- coding model 观察 rollout → 诊断失败 → 迭代改 harness；策略冻结。
- 数字：未见场景成功率 9.7%→**43.3%**（4.5×）；未见任务 12.7%→**40.2%**（3.2×）；常超过同策略微调版；可涌现持久记忆（抓取深度等）。
- 为何重要：agent harness 自动化设计作为微调替代；与 CoHARL「共演化」形成对照。

### Geo-FSRL：少步 flow RL 的随机策略几何选择
- Source: [arXiv 2610.41949](https://arxiv.org/abs/2610.41949)（北航 / SenseTime）
- 在系数保持的各向同性高斯族中，选使给定速度输出更新诱导条件 KL 最小的策略；闭式解，几何因子 \(G\) 同时控制 Fisher 信息与 log-ratio 方差。
- 4-step 图/视频：相对 Flow-GRPO / Flow-CPS 更高最终 reward（如图像单奖励 HPSv3 **14.05** vs CPS 13.90 / GRPO 13.62）。
- 为何重要：把「策略几何 / Fisher」明确写进 few-step flow RL 设计准则。

## 信息几何 / 目标跟踪

### Amari–Kobayashi 猜想：布尔对的尖锐 Fisher 信息不等式
- Source: [arXiv 2610.39355](https://arxiv.org/abs/2610.39355)（Chen / Watanabe / Yu，2026-10-29）
- 两终端各将相关均匀二进制向量压成 1 bit；证明对任意块长与相关参数，保留 Fisher 信息由匹配的适当次数奇偶校验函数最大化——**解决 Amari–Kobayashi 猜想**。

### Sinkhorn 散度在 Hilbert 流形上的信息几何
- Source: [arXiv 2610.39850](https://arxiv.org/abs/2610.39850)（Paul Navas，2026-10-29）
-  debias 熵 OT（Sinkhorn）诱导度量；在正 Sobolev 密度的光滑层上做成弱 Riemann 度量，并把 Eguchi 散度→几何构造推到三阶；与 Fisher–Rao / Otto 同型，且被 Fisher–Rao 倍数界住。

### 目标跟踪
- 近 48h 无新于昨日已归档 [TQC 2610.38494](https://arxiv.org/abs/2610.38494) 的重要 MOT/PMBM 条目；周末 arXiv 空窗，今日无重要更新。

## 其它值得记的 X
- [@natolambert](https://x.com/natolambert/status/2117369681468399708)（2026-11-02）：开放模型经济演讲——开放模型方如何压低推理成本以免被闭源吞并；附录像与幻灯。
