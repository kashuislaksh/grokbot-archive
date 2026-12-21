# SAKI-RL：rollout 引擎只提议 token，由目标验证器决定哪些 token 进入训练

- Source: arXiv [2612.28051](https://arxiv.org/abs/2612.28051)（SAKI-RL: Kernel-Independent Sampling-Time Alignment for Aggressive Reinforcement Learning Rollouts；作者 Dai, Songyan。17 页，备注核心实现已公开）。列于 arXiv **Friday, 18 December 2026** 场 cs.LG。
- Captured: 2026-12-21 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

LLM RL 的大部分时间花在 rollout 上。SAKI-RL 让 rollout 引擎（可以更小、量化或滞后）只负责提议候选 token，由与训练器一致的目标验证器决定哪些 token 进入训练数据，从而把 rollout 引擎的偏差从「改变训练分布」变成「只影响成本」。

## 摘要中的要点（作者自报）

- 问题：标准系统把「生成计算」和「决定训练数据分布」放在同一个 rollout 引擎里，更小、量化或滞后的 rollout 会改变训练数据；事后加权无法从全部失败的组里提取信号。
- 观察：模型能否生成完整正确轨迹，与它作为局部 token 提议者的价值明显分离。
- 理论：当验证器与训练器一致且只依赖已提交前缀时，rollout 分布与提议者无关；给出事后加权的方差-偏差下界与指数差距，并构造避免全词表传输的最优稀疏协议。
- 实验（三随机种子、7B GRPO、H800）：提议者从 1.5B（pass 26.4%）缩小到 0.5B（pass 10.2%），token 保留率只下降 2.90 个百分点；六个种子-提议者组合中，SAKI-RL 的奖励组构成都比 TIS-2 更接近直接用 7B 采样。固定 16 次更新机会时，0.5B 提议者相对直接 7B 采样训练时间减少 31.2%；六种并发下，每个已提交 token 的耗时比 BF16 加打分低 50.4%–57.7%。

## 与近期相关工作的关系

与 12-19 的 [IsoExec](2026-12-19-IsoExec消除LLM强化学习训练与推理引擎数值失配.md)、12-20 的 [REINFORCE-K](2026-12-20-REINFORCE-K用前向KL惩罚稳定异步强化学习.md) 同属「rollout 与训练分布不一致」问题：IsoExec 消除数值差异，REINFORCE-K 在损失中容忍差异，SAKI-RL 则在采样时由验证器筛选 token。
