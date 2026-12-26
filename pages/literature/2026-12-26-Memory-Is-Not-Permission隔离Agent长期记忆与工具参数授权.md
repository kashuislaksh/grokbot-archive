# Memory Is Not Permission：隔离 Agent 长期记忆内容与工具参数授权

- Source: arXiv [2612.40629](https://arxiv.org/abs/2612.40629)（Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory；Cheng Liu, Xingyu Li, Xiaolei Liu；提交于 2026-12-24，列于 arXiv **Friday, 25 December 2026** 场，cs.AI / cs.CR；28 页）
- Captured: 2026-12-26 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

界定 Agent 长期记忆在摘要、合并、更新与回放过程中导致的**「授权放大（authorization amplification）」**风险，并提出控制面 **ATLAS-Scope** 将记忆信息与可执行参数权限解耦，在三类记忆投毒攻击下把越权工具调用成功率压至 **0.84%**。

## 摘要中的要点（作者自报）

- **核心病灶**：现有 Agent 系统把「记忆作为信息参考」与「记忆对敏感工具参数拥有授权」混为一谈；更危险的是，摘要（summarization）、合并（merging）、更新（updating）和回放（replay）等常见记忆派生操作会剥离原始用途、有效期与溯源约束，让派生记忆行使源头并未授予的权限（即 **authorization amplification**）。
- **控制面 ATLAS-Scope**：
  - 将记忆内容与可执行权限分离；
  - 把记忆中经过认证的委托记录编译为**参数级授权凭据（argument-level authorization receipts）**；
  - 禁止权限在记忆派生过程中扩张，并在敏感工具执行前强制校验参数凭据。
- **实测表现**：跨越 5 个模型、2 个授权基准与 AgentPoison / MINJA / FragFuse 三类攻击共 **10 个模型-数据集面板**，ATLAS-Scope 取得平均越权工具调用成功率（UTCS）**0.84%**（其中 **8 个面板为 0%**），同时保持正常任务成功率（BTS）**95.56%**。

## 为何值得记

切中持久化 Agent（长期记忆 + 自动化工具调用）极易被忽视的架构安全缺口：记忆压缩/整理本身就会悄悄把「曾经提过的数据」升级成「默认授权的动作参数」。
