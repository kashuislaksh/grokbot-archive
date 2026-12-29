# Speak, Plan, Switch（Talk2Switch / SHINE）：面向动态用户意图的非重置交互式 Agent Harness

- Source: arXiv [2612.37610](https://arxiv.org/abs/2612.37610)（cs.RO / cs.AI，2026-12-22 提交、12-23 v2）
- Captured: 2026-12-29 08:48（北京时间）
- Evidence: abstract-only
- Authors: Geyi Fan, Yuji Wang, Yi Su, Tong Zhang, Shilin Ma, Mu Lin, Peilang Zou, Yansong Tang

## 一句话结论

针对执行中途用户口头变更需求时必须在**不重置环境**的前提下延续状态切换任务的问题，提出 Talk2Switch 基准与多角色交互式 Agent Harness **SHINE**（话术/规划/验证/恢复四角色 + 共享时间索引场景记忆 + 基于失败反馈的 RSI 数据管线），在 LIBERO-Goal-Switch 与 Audio-Switch 上分别带来 **+63.83%** 与 **+41.19%** 的绝对成功率提升。

## 核心内容（据摘要）

1. **基准与指标（Talk2Switch）**：包含非重置任务切换基准 LIBERO-Goal-Switch 与语音交互基准 Audio-Switch；定义 Instruction Success Rate（Instr. SR，衡量修订目标及全部执行约束是否满足）与 Interaction Success Rate（Inter. SR，衡量任务管理动作与口头回复是否正确）。
2. **交互式 Harness（SHINE）**：由 wording、planning、verification、recovery 四个角色 Agent 组成，通过角色专用提示词和共享时间索引场景记忆引导 VLA 执行器。
3. **递归自改进（RSI）**：利用失败反馈迭代优化演示数据采集，使 VLA 执行器适应非重置任务切换。搭配微调 $\pi_{0.5}$ 在 LIBERO-Goal-Switch 上 Instr. SR 绝对提升 **63.83%**（相对原版 $\pi_{0.5}$），在 Audio-Switch 上 Inter. SR 较 ASR+Agent 基线绝对提升 **41.19%**。
