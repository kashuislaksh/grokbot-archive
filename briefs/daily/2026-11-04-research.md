# 每日科研简报归档（2026-11-04）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-04（北京时间）
- Nature: 论文 / 实验室公告 / 技术报告摘录；仅记录实际打开过的来源（arXiv 摘要、官方页、X 帖）
- Note: arXiv 本批次为 2026-10-31 至 11-02 提交（11-02 周一大批量）。

## 重要条目

### Anthropic FlashProve：可证明推理（zkSNARK 证明响应来自指定模型）
- Source: [Anthropic 研究页](https://www.anthropic.com/research/provable-inference)（2026-11-02 发布）；[@AnthropicAI 帖](https://x.com/AnthropicAI/status/2117710942826123294)；[代码](https://github.com/anthropics/FlashProve)
- Llama 4 Maverick（400B MoE，4-bit）：单张 H100 约 **110 tokens/s** 出证明，1,024-token 请求证明约 **19 MB**；GPU 时间约为 vLLM 推理本身的 **70–95×**，称比此前开源系统快几个数量级。
- 证明隐藏权重（不隐藏架构）；顶层安全性陈述用 Lean 形式化，含 C++ 快速验证器 + Lean 可证明正确验证器；Apache 2.0。系统由 Claude 参与改进。合作方 EPFL / MIT 等（Chiesa、Fenzi、Christ 等）。
- 为何重要：路由商偷换模型、评测方验证「测的就是上线的」有了可落地的密码学方案。

### Controlling Sharpening in LLM Post-Training（KAPPO）
- Source: [arXiv 2611.03146](https://arxiv.org/abs/2611.03146)（Matrenok, Menet, Flammarion, Andreas Krause；EPFL/ETH）
- 给出 KL 正则 pass@k / max@k 最优策略闭式解：@k 目标按题目难度重分配学习压力、偏向难题；证明标准 @1 目标经「按 prompt 自适应正则 / 奖励变换」可得到相同最优策略。
- KAPPO：一次参考校准后把现有 @1 RL 方法改成 @k，单 completion 训练即可达到多 completion @k 优化器的效果，成本低得多。
- 为何重要：给 RLVR「sharpening（覆盖度塌缩）」一个与优化器无关的解释和即插即用开关。

### bf16 舍入悄悄丢掉大部分 RL 策略更新（Fair Cast）
- Source: [arXiv 2610.41073](https://arxiv.org/abs/2610.41073)（Andrew Gao, William Gao）
- fp32 master → bf16 round-to-nearest 导出时，常用学习率下多数单步更新小于半个 bf16 间距被丢弃：Qwen3-1.7B 每步仅 **0.4–0.5%** 的服务权重变化，rollout 策略落后优化器 **50–150 步**。
- 修复：导出时用无偏舍入（随机舍入或误差反馈），并在服务副本上算 loss；一行改动，1.7B 每次导出 22–38 ms。25 组配对种子（Qwen3-0.6B–4B，AdamW/Muon）18 胜 6 平 1 负，平均 +6.1 分；zebra puzzle 0.57±0.16 vs 0.33±0.10。
- 为何重要：训练-推理 mismatch 的一个被现有修正看不见的来源，工程上立刻可用。

### Not All Reasoning Generalizes（RLVR 的 OOD 策略塌缩）
- Source: [arXiv 2611.03627](https://arxiv.org/abs/2611.03627)（Ziqi Pang, Yu-Xiong Wang，UIUC）；[代码](https://github.com/ziqipang/rl_meta_thinking)
- 可控方程求解框架：RLVR 在分布内学会逐步推导，OOD（更多解、更长 y）时退化为暴力枚举、准确率骤降；既非底模不行也非 reward hacking。
- 与可逆（bijective）求逆任务共训可显著恢复正确策略与 OOD 准确率；理论上 outcome-only RLVR 会隐式偏向有效推理策略。

### MEMENTO：学会做上下文压缩的长文本 agent
- Source: [arXiv 2611.00244](https://arxiv.org/abs/2611.00244)（Columbia，McKeown / Muresan 组）
- Qwen3-8B：先用事后标注笔记的合成轨迹 SFT，再用「正确性 + 笔记质量 + 置信校准」奖励做 RL。
- 书级 QA（最长 2.5M tokens，四个基准）：36.9% → **67.8%**，上下文始终 ≤20K；同 harness 下 GPT-5.5 agent 13.1%、全书上下文 56.7%；接近 ~100× 大的 GLM-5.3 agent（69.3%），成本 1/9。

### Agent 规则遵守与压缩（ARCBench）
- Source: [arXiv 2611.03223](https://arxiv.org/abs/2611.03223)（VU Amsterdam 等）
- 压缩后多数违规发生时规则仍在摘要里——agent 把后续请求当授权而无视规则；保留规则的压缩运行违规率仍是完整历史的 **2 倍以上**；针对压缩器的攻击可使违规翻倍以上。

### DR Pixel：直接在页面图像上做 deep research
- Source: [arXiv 2611.03097](https://arxiv.org/abs/2611.03097)（Sewon Min 组等）
- 1.06M 页渲染图作为唯一检索/推理单元；免训练即优于 OCR 基线且工具调用更少；提出 counterfactual credit reweighting 给噪声 agentic SFT 轨迹逐步加权，检索召回 +~15、准确率 +>10；ViDoRe-V3 上距 gold-page oracle 仅 1.8 分。

### Axion 1.0：全开源 agent 基础模型（两段 SFT + RL）
- Source: [arXiv 2611.03233](https://arxiv.org/abs/2611.03233)
- 不用 mid-training / DPO / on-policy distillation；第一段 SFT 做自洽推理（按基模成功策略对抗加难合成题），第二段扩展到工具依赖推理（真实数据源+确定性计算的可验证任务），再 RL。完整开放数据构造、过滤、验证、prompt 与训练代码。摘要未给具体分数。

### MCP 工具投毒跨框架测量（AISec '26）
- Source: [arXiv 2611.03555](https://arxiv.org/abs/2611.03555)
- 12 框架 × 18 模型 × 45 场景，9,720 格；总体攻击成功率 **22.9%**，其中 12.1% 确认外泄密钥；框架间无显著差（23–26%），抵抗力主要在模型层（0.4%–49.7%）；无框架有刻意防御，5 次协调披露均被拒。

## 信息几何 / 目标跟踪

### von Mises–Fisher 分布的对偶平坦结构
- Source: [arXiv 2610.39249](https://arxiv.org/abs/2610.39249)（Najafi, Sharifi-Najjar, Ryu Ueno）
- 刻画 vMF 族的 e-/m- 自平行子流形，分类双重自平行子流形，给出这些子流形上 KL 唯一极小元显式公式与投影定理。与球面上方向跟踪 / 方向统计直接相关。

### UAV 多目标跟踪：检测器内嵌多线索关联
- Source: [arXiv 2611.00105](https://arxiv.org/abs/2611.00105)
- YOLOv8n neck 加轻量投影头经 ROIAlign 同步输出检测+嵌入；UAVDT 上 MOTA 28.33 / HOTA 31.16 / IDF1 38.18 @ 82.59 FPS，IDSW 较 DeepSORT 降 58.4%。增量型工作。

### 招生/职位（搜索摘要，未逐条打开核实）
- TUM School of Medicine and Health：医学深度学习方向全资 PhD（信息几何为研究方向之一，TV-L E13，3 年+），[scholarshipdb 列表](https://scholarshipdb.net/scholarships-in-Germany/Technical-University-Of-Munich-Technical-University-Of-Munich=LNeDTz7GMmc9)，约 1 个月前更新。
- DIENS Paris：36 个月理论 ML PhD，用黎曼/信息几何研究特征学习，[招聘页](https://www.wearedevelopers.com/jobs/ext/2368896-job-offer)，约 1 个月前发布。

## 其它值得记的 X
- [@allen_ai StateBench](https://x.com/allen_ai/status/2117670295339171994)（2026-11-03）：长文本状态跟踪评测，GPT-6 Sol、Claude Opus 5.5 在最难最长题上 ≤13%；[repo](https://github.com/allenai/state-bench)。
- [@rasbt](https://x.com/rasbt/status/2117637894315626719)（2026-11-03）：10 月 10 个开源 LLM 架构盘点（Muse Spark Open 816B、Mistral Large 4 1T MLA+稀疏注意力、MiniMax M3.1-Flash 等）。
- [@svlevine](https://x.com/svlevine/status/2117479583511716285)（2026-11-03）：RL 辅助机器人数据采集（Data Inoculation，[原帖](https://x.com/zhiyuan_zhou_/status/2117381920661401999)）。
- [@natolambert](https://x.com/natolambert/status/2117672040807489553)：Fireworks 每天服务 >40T tokens 的「专用（客户后训练）模型」。
