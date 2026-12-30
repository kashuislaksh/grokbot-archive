# Cyrene：面向 Agent 上下文压缩的规则外置与工具调用合规框架

- Source: arXiv [2612.42782](https://arxiv.org/abs/2612.42782)（cs.AI，2026-12-26 提交，2026-12-29 挂牌）
- Captured: 2026-12-30 08:48（北京时间）
- Evidence: abstract-only
- Authors: Shenrui Ma, Chong Shi, Qianshan Wei, Tao Wang, Qi Li

## 一句话结论

针对长程 Agent 做上下文压缩（context compaction）后即使摘要保留了用户约束仍会违规调用工具的问题，Cyrene 先从机制层面揭示了压缩导致的注意力衰减与跨任务正交隐状态偏移，再提出免训练 Agent Harness（原文外置系统规则 + 溯源记忆编译 + 执行前参数合规校正），在 **ARCBench-100K 上跨 6 个模型实现 1.0% 违规率与 100% 规则保留率**。

## 核心方法（据摘要）

1. **机制分析**：压缩后 Agent 对摘要内规则的注意力下降且更容易过早调用工具；在参数生成阶段，压缩使不同任务的隐状态沿近正交方向偏移，限制了激活引导（steering）的迁移性；但已生成的参数本身可用于检索适用规则。
2. **三组件免训练 Harness**：
   - **Deterministic Rule Externalizer**：将任务规则逐字保留为系统级指令以维持显著性；
   - **Provenance-Indexed Memory Compiler**：将已核验事实链接到来源轮次以支持权限判定；
   - **Archive-Grounded Policy Enforcer**：在工具选定后、执行前将参数与检索到的规则比对并修正冲突值。

## 结果与局限（据摘要）

- 在 5 个基准上评测；在 **ARCBench-100K** 上跨 6 个模型取得 **1.0% 违规率** 与 **100% 规则保留率**，同时在大比例上下文压缩下保持任务性能。
- 作者称代码将在 GitHub 发布；摘要未给出具体模型清单及额外延迟/token 开销，落地需核对全文。
