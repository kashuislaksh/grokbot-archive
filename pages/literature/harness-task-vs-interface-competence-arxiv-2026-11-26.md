# 任务能力与接口能力：智能体训练里的「会不会」和「能不能用这个 harness」（arXiv:2611.31427）

- Source: [Learning What vs. Learning How: Decomposing Task and Interface Competence in Agentic Training](https://arxiv.org/abs/2611.31427)（Chaeeun Lee 等。周三 2026-11-25 新稿。本批打开了摘要页，未打开 PDF）。文中给出代码 [harness-competence](https://github.com/chaeeunlee-io/harness-competence) 与数据 [chaeeunlee/harness-competence](https://huggingface.co/datasets/chaeeunlee/harness-competence)，本批未打开。
- Captured: 2026-11-26 每日科研简报
- Confidence: BFCL V3 的三个百分数来自已打开的摘要，对应 Qwen3-4B 的多轮设定。摘要说在四个推理 / 智能体基准上观察到 harness 条件训练的差异，但未在摘要里列出另外三个基准的完整数字，本批不补。

## 一句话

模型可能已经具备解题所需的知识，却无法通过当前 harness（系统提示、动作格式、反馈回路和资源限制）把知识用出来。作者把这拆成任务能力与接口能力：失败时要先问是「不会做」，还是「不会用这个接口」。

## 设定与主要数字

多 harness 蒸馏可以把不同接口轨迹里的任务知识聚到同一个策略里，但这些知识只有在训练没有破坏推理时所使用的接口能力时才兑现。否则，单 harness 训练可能干扰接口能力，甚至在留出的 harness 上出现灾难性下降，尽管底层任务知识其实在提高。

为了把两种监督分开，作者引入 harness rehearsal：在几乎不含任务知识、但会操练目标接口的轨迹上做蒸馏。摘要给出的对照（Qwen3-4B，BFCL V3 多轮）：

- 只做跨 harness 的任务监督：**8.5%**
- 只做接口 rehearsal：**32.5%**
- 两者合在一起：**58.8%**，明显高于任一单独条件

另外，on-policy RL 对单 harness 训练比蒸馏更稳：不会明显损害其他 harness 上的表现；经多 harness 蒸馏获得的接口能力，在后续 RL 中仍然保留。
