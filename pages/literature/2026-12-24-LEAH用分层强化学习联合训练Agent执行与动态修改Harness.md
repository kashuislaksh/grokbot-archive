# LEAH：用分层强化学习联合训练 LLM Agent 执行与动态修改 Harness

- Source: arXiv [2612.36154](https://arxiv.org/abs/2612.36154)（LEAH: Jointly Training LLM Agents to Act and Revise Their Harness；Jiangweizhi Peng, Adel Elmahdy, Jiaxiang Li, Ruida Zhou, George Cheng, Taha Kass-Hout, Cao Xiao, Mingyi Hong；列于 arXiv **Wednesday, 23 December 2026** 场，cs.LG / cs.AI）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

LEAH 用分层强化学习同时训练 LLM Agent 在任务执行期间动态修改自身 Harness 并在新 Harness 下采取环境动作，解决以往「固定其一优化另一」和静态全程引导的局限。

## 摘要中的要点（作者自报）

- **痛点**：现有方法通常要么固定 Harness 训练模型、要么固定模型优化 Harness，而且生成的 Harness 在整个任务中一成不变，无法随任务阶段动态适配。
- **核心机制**：将「何时/如何修改 Harness」纳入 Agent 执行期动作空间，并引入**分层强化学习（Hierarchical RL）**，使用两套独立优势估计：上层优势把后续多步执行表现归因给触发它们的 Harness 修改，下层优势在当前 Harness 上下文内评估具体环境动作。
- **实验结果**：在三个 Agent 基准上同时超越固定 Harness 训练与无分层信用分配的联合训练——ALFWorld 成功率 **96.43%**、AppWorld Test-Normal 目标完成分 **65.48**、MedAgentGym 成功率 **76.04%**。
- **协同适应现象**：分析显示联合分层训练促成模型与 Harness 双向协同适应——Harness 修改变得更有针对性和可执行性，模型也更擅长利用修改后的 Harness。

## 为何值得记

与本周前两日归档的 [DuetHarness（策略与 Harness 交替协同优化）](2026-12-22-DuetHarness策略与harness交替协同优化.md)、[RHE（准则解耦自进化 Harness）](2026-12-23-RHE用行为准则解耦自进化Agent-Harness的目标与实现.md) 形成连续脉络，把 Harness 优化从离线/外环进一步推进到**在线执行期 + 分层 RL 联合训练**。
