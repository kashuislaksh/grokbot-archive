# Memory Self-Play（MemSP）：仅从原始多轮对话自演化训练记忆 Agent

- Source: arXiv [2612.43997](https://arxiv.org/abs/2612.43997)（cs.CL / cs.AI / cs.LG，2026-12-27 提交，2026-12-29 挂牌）
- Captured: 2026-12-30 08:48（北京时间）
- Evidence: abstract-only
- Authors: Ahmed Bahloul, Sikuan Yan, Yilun Liu, Zhengxi Lu, Yuqicheng Zhu, Boliang Liu, Yujun Wang, Zefeng Wang, Yanchen Liu, Volker Tresp, Yunpu Ma

## 一句话结论

针对记忆 Agent 训练高度依赖人工标注或更强教师模型生成 QA 对、难以规模化的问题，Memory Self-Play（MemSP）让单个语言模型在原始多轮对话上同时扮演**写入者、出题者与解题者**三个角色并通过 RL 联合博弈演化，无需外部监督即可显著提升跨模型规模与家族的长期记忆能力并迁移至未见基准。

## 核心方法（据摘要）

1. **三角色自博弈架构**：同一语言模型分饰三角——
   - **Writer**：在固定 token 预算内管理长期记忆；
   - **Proposer**：阅读原始多会话对话并围绕其提出问题；
   - **Solver**：仅依据 Writer 维护的记忆回答 Proposer 的问题。
2. **联合强化学习**：三个角色以彼此效果作为奖励信号联合做 RL 训练，使记忆整理策略、出题难度与记忆检索答题能力协同演化，持续推进模型自身能力前沿。

## 结果与局限（据摘要）

- 作者称 MemSP 在不同模型尺寸与家族上均显著提升记忆 Agent 表现，并能泛化到训练未见的记忆评测基准。
- 摘要未披露具体基准名称、量化提升幅度与自博弈防退化（reward hacking）细节，复现与评估需查全文。
