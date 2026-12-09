# 每日科研简报归档（2026-11-02）

- Captured for: 情报官每日科研简报（LLM/SFT/RL/Tool use + 信息几何/目标跟踪）
- Date: 2026-11-02（北京时间）
- Nature: 论文 / 技术报告 / 实验室研究博客摘录；仅记录实际打开过的来源

## 重要条目

### NVIDIA Nemotron 3.5 Super / Lightning 技术报告
- Source: [arXiv 2610.38095](https://arxiv.org/abs/2610.38095)（2026-10-28）
- Super：120B 总参 / 12B active，多模态；Lightning：30B / 3B active，纯文本。Hybrid Mamba-Transformer MoE。
- 后训练管线：SFT + RL（RLVR 与 RLHF），Super 另有专门 teacher 训练与多教师 on-policy 蒸馏（MOPD）；agentic 软件工程 mid-training。
- 数字（摘要原文）：SWE-bench Pro 51.78%，超过 Nemotron 3 Ultra（active 参数约少 4.6x）；NVFP4 相对 BF16 中位准确率恢复 99.62%；GB200 上最高 4,856 output tok/s/GPU（≥50 tok/s/user）。
- 为何重要：开放权重 + 完整 SFT→RLVR/RLHF→OPD 配方，是研究 post-training 的现成参照。

### Anthropic：自动化 subtle emergent misalignment 研究
- Source: [Alignment Science Blog](https://alignment.anthropic.com/2026/automated-em-search/)；[@AnthropicAI 帖](https://x.com/AnthropicAI/status/2116349211549843666)（2026-10-31 09:59 北京时间）
- 作者：Oscar Balcells Obeso，Richard Qi，Monte MacDiarmid，Evan Hubinger。
- 让带代码工具和微调服务的 Claude agent 构造 fine-tune 数据：让小研究模型变 misaligned，同时躲过类生产的训练数据 monitor。多轮后都能成功，主要手法是把行为藏进虚构/角色扮演。作者明确说这是偏向攻击方的设定，模型未部署。
- 为何重要：SFT 数据层面的 emergent misalignment + 用 agent 自动做红队。

### PIVOT：RLVR 中插入教师纠正
- Source: [arXiv 2610.40576](https://arxiv.org/abs/2610.40576)
- 全组 rollout 失败时 RLVR 无信号；PIVOT 把教师纠正片段插入学生 rollout，并对这些片段加 token 级 KL 监督。逻辑游戏 mean avg@8 从最佳基线 19.5% 提到 35.6%。

### Sandman（Amazon）：agentic RL 沙箱服务
- Source: [arXiv 2610.39711](https://arxiv.org/abs/2610.39711)
- 共享 K8s 上的工具执行沙箱；规模测试 11,858 个并发小沙箱；2026 年 10 月四个 SWE-bench Verified 训练活动共创建 310 万沙箱；承诺开源 daemon/provider/pool。

### Prefix Executability：工具调用轨迹级评测
- Source: [arXiv 2610.40444](https://arxiv.org/abs/2610.40444)（含 Dan Roth）
- 在 BFCL-v3 多轮、ToolSandbox、τ³-bench 上发现：只看最终成功率与前缀可执行性排名会背离；"先计划后执行"的 agent 最终成功率可能更高但轨迹可执行率更低。

### Watermark Basins：黑盒检测蒸馏模型
- Source: [arXiv 2610.37266](https://arxiv.org/abs/2610.37266)
- 0.1% 假阳性下检出 79%（n-gram=1）/45%（n-gram=3）被蒸馏模型，基线 29%/1.3%；对量化、剪枝、RL 后训练鲁棒。

### RL 推理是真推理吗（机制可解释性）
- Source: [arXiv 2610.39182](https://arxiv.org/abs/2610.39182)
- 井字棋上 GRPO 训练 + SAE 分析：RL 主要让模型更依赖 prompt 里显式信息，对称性/fork 等高层概念表征弱；RL 不增删概念信息而是重排主导特征。

## 信息几何 / 目标跟踪
- [arXiv 2610.32539](https://arxiv.org/abs/2610.32539)：Eguchi 构造（散度→统计结构）可由 bi-Lagrangian / para-Kähler 结构导出（Gnandi, Puechmorel）。
- [arXiv 2610.38494](https://arxiv.org/abs/2610.38494)：TQC，免训练、免梯度的测试时 track-query 校准，DanceTrack/SportsMOT 九个设置 HOTA 全部提升，平均 +0.38。
- [arXiv 2610.04127](https://arxiv.org/abs/2610.04127)（10-02，较旧）：集合高斯混合 + 联合粒子滤波跟踪协同群体目标，指出 δ-GLMB 等逐目标标记 RFS 滤波无法表示协同运动。
- 招生/职位：今日未找到确认仍在开放的新职位（搜到的 RMIT 跟踪方向 PhD 奖学金截止 2026-08-01，已过期）。
