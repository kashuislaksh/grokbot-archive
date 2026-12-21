# FOLIA：无需额外 rollout，修正 Agentic RL 早期轮次的信用分配失败

- Source: arXiv [2612.28717](https://arxiv.org/abs/2612.28717)（Mitigating Early-Turn Credit Failure in Agentic RL via Rollout-Free Reattribution；Liu, Xuyuan; Seonwoo, Yeon; Cui, Limeng; Cao, Tianyu 等。备注 To appear in ICLR 2027）。列于 arXiv **Friday, 18 December 2026** 场 cs.LG。
- Captured: 2026-12-21 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

长程工具调用 Agent 的 RL 通常只有终止奖励，需要把结果归因到每一轮动作；论文指出现有无 critic 方法在早期轮次给出的信用不可靠，并提出即插即用的 FOLIA，不做额外 rollout 来重新分配早期轮次的信用。

## 摘要中的要点（作者自报）

- 早期轮次失败的原因：蒙特卡洛估计被采样噪声主导；用最终结果做代理的方法则受早期动作与最终结果关联弱的影响。结果是塑造后续轨迹的关键早期动作得到的学习信号偏弱。
- FOLIA：通过对观测到的环境响应做反事实消融来度量每个动作的局部影响，再用终止结果的事后分数把局部影响锚定到最终结果，最后用置信门融合两种信号，在各轮次间重新分配信用。
- 在多种长程 Agent 任务上，FOLIA 持续改进现有 RL 算法，额外计算开销可忽略。
