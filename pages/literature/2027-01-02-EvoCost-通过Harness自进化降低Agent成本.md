# EvoCost: Cost-Effective Agents via Harness Self-Evolution

- Source: arXiv [2612.50163](https://arxiv.org/abs/2612.50163)（cs.LG / cs.AI，2026-12-31 提交，2027-01-01 挂牌）
- Captured: 2027-01-02 08:50（北京时间）
- Evidence: abstract-only
- Authors: Meihao Fan, Yuxin Zhang, Ju Fan, Shaolei Zhang, Jie Song, Peng Li, Tieying Zhang, Jianjun Chen, Wu Xiang 等

## 一句话结论

区别于只压缩历史上下文或提前止停的省钱方案，**EvoCost** 从长轨迹执行依赖中自动挖掘可跳过、合并、批处理或重定向的冗余交互，并将其沉淀为经过验证的可复用 **Harness 自进化改写**；在 4 个基准 × 3 个底座的全部 **12 组**实验上平均降低推理成本 **22.7%**，同时在 **10/12** 组上保持或提升任务表现。

## 核心设计（据摘要）

1. **省钱机会发现**：重建 Agent 执行轨迹的依赖图，结合任务结果识别可安全跳过（skip）、折叠（collapse）、批处理（batch）或重定向（redirect）的多余交互步骤。
2. **验证化 Harness 进化**：将上述机会转化为可复用的 Harness 编辑，并按分阶段任务表现门控筛选，仅保留在达标前提下确实降低推理成本的更新。
3. **实验结果**：跨 4 个基准与 3 个模型底座的全部 12 个设置均实现降本（均值 **-22.7%**），且 10 个设置性能持平或上升。
