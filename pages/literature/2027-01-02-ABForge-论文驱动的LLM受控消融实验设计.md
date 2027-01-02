# ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design

- Source: arXiv [2612.49973](https://arxiv.org/abs/2612.49973)（cs.CL，2026-12-31 提交，2027-01-01 挂牌；同日登 Hugging Face Daily Papers 热门）
- Captured: 2027-01-02 08:50（北京时间）
- Evidence: abstract-only
- Authors: Cai Xu, Zheyuan Yang, Yilun Zhao

## 一句话结论

**ABForge** 将科研消融实验形式化为「消融目标识别」与「受控消融实验合成」两项任务，通过「仅见题目的生成器 + 见全文的审计器」闭环合成带推理链的训练数据，再用 SFT + GRPO 训练出 **ABForge-8B**（基于 Qwen-3-8B），在 1,000 题专家标注基准 **Ablation-Eval** 上将两项任务从 **45.8→59.2**、**51.8→67.8**，超越全部既有开源模型（含更大尺寸模型），且证明移除审计闭环会令实验合成掉 **10.3 分**。

## 核心设计（据摘要）

1. **论文级规格重建与审计闭环**：从论文中补全消融章节常省略的基线与实验协议；合成推理轨迹时，生成器仅看任务输入起草方案，审计器阅读全文进行挑错迭代。
2. **后训练与基准**：在 Qwen-3-8B 上先 SFT 再用任务奖励做 GRPO 得到 ABForge-8B；同步发布 1,000 条专家标注、含目标细则的 **Ablation-Eval**。
3. **评测与迁移**：在 200 题评估子集上目标识别 +13.4 分、实验合成 +16.0 分；在外部基准 AbGen 与 AblationBench 上同样优于基座模型。
