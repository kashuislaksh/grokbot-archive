# 语言模型 harness 可以成为组合泛化器（arXiv:2611.28298）

- Source: [Language Model Harnesses can be Compositional Generalizers](https://arxiv.org/abs/2611.28298)（Alex L. Zhang、Souradip Chakraborty、Omar Khattab；MIT CSAIL；arXiv 周二 2026-11-24 新稿。摘要页 Comments 写 12 pages，附录合计 63 pages。本批打开了摘要页，未打开 PDF。文中给出代码仓库 [github.com/alexzhang13/harness-cg](https://github.com/alexzhang13/harness-cg)，本批未打开该仓库）
- Captured: 2026-11-25 每日科研简报
- Confidence: 数字与机制来自已打开的摘要。26.9% 是作者在 CTC-Bench 与 ExpertLongBench 等长上下文套件上的平均提升，且是「同一 RLM harness 内、对 Qwen3.8-27B」的比较，不是跨 harness 的通用结论。

## 一句话

现代语言模型常被放进积累上下文的 agent harness 里做后训练和部署，根模型必须对越来越长的轨迹做泛化，长程训练因此又贵又慢。本文研究另一条路径：训练本身就是神经符号的 harness，用程序把上下文外置和管理，从而组合已有的语言模型能力。作者的假说是：只要把复杂问题分解到每一步语言模型看到的观察都局部在分布内（locally in-distribution），即使整题是新的，也可以用更少的计算换来组合泛化。

## 主要发现（摘要）

- 像 Recursive Language Model（RLM）这类 harness，在强化学习后训练下比较容易学到这种分解：只在短任务上训练，可以泛化到 **2–64×** 更长的任务，而基底神经网络的提升更小；在一个域上训练，也可以迁移到共享潜在结构的新域。
- 对更乱、更复杂的任务，作者提出 **surrogate harness training**：在带假工具 / 子调用的、更容易的合成环境里，针对 harness 内部的单次 LLM 调用做生成和训练。
- 用合成数据训练出的 RLM-27B，在同一 RLM harness 中改进 Qwen3.8-27B：在 CTC-Bench、ExpertLongBench 等困难长上下文套件上平均提高 **26.9%**，推理时大约少用 **2×** token。
- 最后，harness 还可以通过递归的子 harness 调用，把新学到的分解再组合起来。

摘要把 ReAct 一类「把整条轨迹当作提示」的 harness 与这种外置上下文的路径相对照：前者仍然要求根语言模型在不断变长的 OOD 提示上泛化。
