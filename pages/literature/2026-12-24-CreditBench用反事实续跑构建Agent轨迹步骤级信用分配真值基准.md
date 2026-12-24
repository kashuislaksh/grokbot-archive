# CreditBench：用反事实续跑构建 Agent 轨迹步骤级信用分配真值基准

- Source: arXiv [2612.35807](https://arxiv.org/abs/2612.35807)（Counterfactual Ground Truth for Credit Assignment in Agent Trajectories；Michael Glass, Shankar Subramanian, Gaetano Rossiello, Kavitha Srinivas, Michael Katz；列于 arXiv **Wednesday, 23 December 2026** 场，cs.AI / cs.LG）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

作者通过在 Agent Harness 与 LLM 边界重放轨迹并分支续跑，为工具调用 Agent 构建了步骤级价值与优势的反事实真值基准 CreditBench，并揭示现有 LLM 裁判与人类步骤正确性标注在用作 RL 训练信号时的显著失真。

## 摘要中的要点（作者自报）

- **反事实真值构造**：在 Agent Harness 与语言模型的接口处重放已记录轨迹，在指定步骤后分叉并由同一策略实时续跑；用续跑经验成功率估计该步后的状态价值，用相邻两步价值差估计该动作的优势（advantage）。
- **CreditBench 规模**：覆盖数据分析、数据湖问答、电子表格操作 3 个基准，共 **980 条轨迹**、**2,589 个步骤**的价值、优势、成本标签及置信区间。
- **评测 12 种信用分配器（含 9 个 LLM 裁判）的发现**：
  - 告知最终任务结果时，最强 LLM 裁判在决定性步骤上的优势符号准确率仅 **77–79%**，仅 **39%** 的轨迹能找准决定成败的那一步；**没有任何裁判能恢复优势的数值幅度**。
  - **不告知最终结果时，绝大多数裁判的符号准确率跌至随机水平**。
  - 对比 AgentProcessBench 人类步骤正确性标注：人类标注对裁判的排序与「找罪魁祸首（attribution）」指标相近（Kendall **0.6**），却与训练信号所需的优势符号准确率几乎无关（Kendall **0.06**）。

## 为何值得记

直接戳破了 Agentic RL 中「用人类步骤标注挑 LLM 裁判当过程奖励模型（PRM）」的隐含假设——人类标注适合挑归因排错工具，却不是筛选 RL 训练信用信号的好代理。
