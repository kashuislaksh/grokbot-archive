# NumericBridge：用自治 Agent 规模化诊断并修复 GPU 与 NPU 栈的数值差异

- Source: arXiv [2612.41334](https://arxiv.org/abs/2612.41334)（cs.AI / cs.LG，2026-12-24 提交）
- Captured: 2026-12-29 08:48（北京时间）
- Evidence: abstract-only
- Authors: Xinyuan Xie, Zheng Yu, Ruijie Zhang, Yibo Feng, Peizheng Yuan, Yexing Zhang, Xinfei Deng, Shuncai Wang, Liang Zhang, Tian Ding, Xiang Li, Bingyi Jing, Benyou Wang

## 一句话结论

NumericBridge 是一个面向大模型跨 GPU/NPU 栈迁移数值对齐的开源 Agent 框架与社区案例库：给定一条自然语言请求，Agent 可自主适配双侧环境、跑对比实验、定位推理/SFT/RL 中的数值偏差并生成验证修复与上游 PR；截至 2026 年 12 月社区已沉淀 **1,109** 个案例与 **279** 个已验证修复。

## 核心内容（据摘要）

1. **问题背景**：大模型在 GPU 与 NPU 栈及不同软件版本间迁移时，推理预测与 SFT/RL 参数更新易出现数值漂移，人工复现与定位成本高。
2. **闭环 Agent 工作流**：由单条自然语言请求触发，自动完成双环境适配、实验对比、根因识别、补丁实现与验证，并起草上游 PR。
3. **共享社区知识复用**：开发者持续补充测量、测试与修复案例，供后续 Agent 调查直接复用。截至 2026 年 12 月，社区已记录 **1,109** 个案例、**677** 个问题、**279** 个已验证修复，向 **21** 个上游项目提交 **45** 个 PR/MR（其中 **3** 个已合并）。
