# SMAT：自管理 Agent 团队以平等组织权实现群体智能

- Source: arXiv [2612.34628](https://arxiv.org/abs/2612.34628)（Self-Managing Agent Teams Achieve Collective Intelligence；Xinglang Zhang, Hang Li, Donglin Bai, Yiqiu Guo, Xueting Han, Jing Bai；Submitted 2026-12-21，列于 arXiv **Tuesday, 22 December 2026** 场；HF Daily Papers #1，176 upvotes）
- Captured: 2026-12-23 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

SMAT 取消固定角色与单一中心编排器，让团队内每个 Agent 拥有平等的组织权（扩缩容、暂停/恢复与共享上下文维护），在长程工程与求解器构建任务上以更低成本显著超越编排式和固定规模多智能体团队。

## 摘要中的要点（作者自报）

- **问题定义**：现有多智能体系统虽把执行交给团队，但把“如何组织工作”留给单一心智（预先写死角色/规模/信息流的设计者，或统一发号施令的中心编排器）。长程任务中，最优组织形态随进展动态变化，单点编排会成为瓶颈。
- **核心机制（SMAT）**：每个成员都拥有同等权力塑造团队——决定何时引入新成员、暂停、恢复或退出；每个成员也可维护和更新共享上下文。
- **基准表现**：在 ProgramBench、SWE-sweep 与 Terminal-Bench 4.1 上，SMAT 在不增加成本的前提下超越独立运行、中心编排团队及固定规模去中心化团队；在 ProgramBench 上以 **低 43% 的成本** 领先 32-agent 团队 **8.9 分**。
- **极限压力测试**：从零构建 SMT 求解器任务中，SMAT 在 **3 小时** 内动态调度至多 **147 个活跃 Agent**，得分超过 **SMT-COMP 2026 全部五个赛道冠军**。

## 为何值得记

把“团队组织”本身去中心化并纳入 Agent 动作空间，是从固定工作流/中心编排走向自适应多智能体协作的代表性工作。
