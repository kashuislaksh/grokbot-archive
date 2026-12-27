# TraceCraft：在可执行环境中合成并核验 Agent 轨迹

- Source: arXiv [2612.40269](https://arxiv.org/abs/2612.40269)（TraceCraft: Synthesizing and Verifying Agent Trajectories in Executable Environments；提交于 2026-12-24，cs.AI / cs.CL；摘要标注为 technical report）
- Captured: 2026-12-27 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

TraceCraft 在可执行环境中合成多轮工具使用轨迹，并用规则、模型评估和策略/观测不变量过滤后，作为 Agent 后训练的 SFT 数据。

## 摘要中的要点（作者自报）

- 任务可行性依赖环境状态和领域策略；最终完成不能证明中间动作正确。
- 按可用能力、用户画像和环境画像组合场景，并根据初始状态同时生成任务与成功规格。
- 自适应用户模拟器与可替换骨干的助手交互。
- 四个环境来源上，质检后保留超过 **8k** 条轨迹、超过 **90k** 个可训练助手轮次。
- SFT 提升 Qwen3-4B 与 Qwen3-8B 在四个代表性基准上的平均分，并称与已有数据集相比有竞争力。代码公开。

## 为何值得记

它把工具 Agent 的监督数据生产拆成可执行交互、用户模拟和中间步骤核验，而不是只看最终是否成功。
