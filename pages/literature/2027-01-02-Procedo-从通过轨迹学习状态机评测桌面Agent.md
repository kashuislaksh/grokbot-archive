# Procedo: Learning Process References from Passing Runs to Evaluate Computer-Use Agents

- Source: arXiv [2612.50281](https://arxiv.org/abs/2612.50281)（cs.LG / cs.AI / cs.SE，2026-12-31 提交，2027-01-01 挂牌）
- Captured: 2027-01-02 08:50（北京时间）
- Evidence: abstract-only
- Authors: Reshabh K Sharma, Gaurav Mittal, Yu Hu

## 一句话结论

针对 Computer-Use / Web Agent 评测只看最终成败、在长步数预算下大量 Agent 打平的痛点，**Procedo** 仅需每个任务 **≥3 条通过轨迹**即可无手工检查点地自动学习参考状态机与必经里程碑，从过程经济性、路径贴合度与失败推进度三个维度打分；在 **OSWorld-Verified**（15 个 Agent、15 与 50 步预算）上成功拉开最终通过率打平的 Agent 差距。

## 核心设计（据摘要）

1. **无手工检查点的参考状态机**：从 ≥3 条通过轨迹自动归纳参考状态机与每条成功路径必经的里程碑，避免高昂的人工写断言成本。
2. **三类过程指标**：衡量成功轨迹的「到达经济性」、与参考路径的贴合度，以及失败轨迹沿里程碑推进的距离。
3. **验证效果**：在 OSWorld-Verified 15 个 Agent 轨迹上（即便排除被测 Agent 自身轨迹构建参考），过程指标仍能有效区分基准得分打平的 Agent；在合并集外的轨迹上，其通过判定与官方检查器的一致性追平最强末帧截图与序列基线（作者已开源代码）。
