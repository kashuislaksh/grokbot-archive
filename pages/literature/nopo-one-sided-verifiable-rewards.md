# NOPO：只有「能证伪、不能证成」时，只对可靠负例做更新

- 论文：[Negative-Only Policy Optimization for One-Sided Verifiable Rewards](https://arxiv.org/abs/2611.17287)（[PDF](https://arxiv.org/pdf/2611.17287)；本批 arXiv HTML 为 404，改打开 PDF），arXiv 2026-11-12 提交，周五（11-13）挂牌；作者 Jiacheng Xu、Shuo He、Fuxiang Zhang、Chaojie Wang、Bo An
- 未见官方代码仓。

## 一句话
许多现实 verifier 只能可靠地否定错误答案，通过检查的样本只是「尚未被证伪」，里面可以有大量假阳性。标准 RLVR 若把这些假阳性当正例强化，会奖励能通过部分检查的捷径。NOPO 把 verifier 阳性当作未标注，只压制可信的阴性。

## 概念
- **one-sided verifiability (OSV)**：阴性是可靠反例；阳性只是非证伪候选。
- 三类检查：公开单元测试、约束检查、LLM 自评。论文用 qpos 表示「verifier 判阳且确实正确」的比例。训练前，Qwen3-4B 上 LiveCodeBench / CodeContests 的公开测试 qpos 只有 **24.0% / 20.7%**，TACO 为 **64.5%**，ZebraLogic 约束检查 **73.0%**，OlympiadBench 的 LLM 自评 **46.3%**；qneg（verifier 判阴且确实错误）在公开测试上为 **100%**。
- **NOPO**：参考策略相对的阴性压制损失，再加上按组内「未被证伪」比例缩放的适配器。

## 主要结果
主表（与 Table 1 相同的 pass@16 口径）平均分：Qwen3-4B 上 NOPO **52.86**，高于 w-Reinforce **50.69**、GRPO **48.93**、基座 **46.85**；Qwen3-8B 上 NOPO **52.13**，高于 w-Reinforce **48.84**、GRPO **48.27**、基座 **44.94**。分项覆盖 TACO、CodeContests、LiveCodeBench、ZebraLogic、OlympiadBench。作者写这些优势在推理期 scaling 和跨基准迁移上仍然存在。文中也说明负例学习的固有限制：它只说不该去哪里，不指定概率质量该移向何处。

## 为何值得记
公开单测、格式约束、模型自检都不是完备奖励；在 RLVR 里把「通过检查」直接当正例，可能是在训练 hack。只有可靠负例时，先考虑只做阴性更新。
