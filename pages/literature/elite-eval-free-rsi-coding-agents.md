# ELITE：编程 Agent 自我改进不必在进化环里跑下游任务

- 论文：[Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)（[HTML](https://arxiv.org/html/2611.21056v1)），2026-11-16 提交，周二（11-17）挂牌；作者 Zhe Ren、Guowei Rong、Yimeng Chen、Nanbo Li、Piotr Piękos、Mateusz Ostaszewski、Dandan Guo、Jürgen Schmidhuber
- 本批打开了列表摘要与摘要页，未见代码仓链接，未打开 PDF。
- Captured: 2026-11-18 每日科研简报
- Confidence: 60.0%→85.6%、对照 86.7%/88.3%、墙钟 8.8×/3.2× 以及迁移平均分，已与摘要核对。分项配置与「observed wall-clock」的具体测量条件摘要只写 under the evaluated configurations。

## 一句话

作者把常见的自我改进循环称作 evaluate-and-select：用下游任务成绩决定哪条候选谱系继续进化，探索越宽，评测成本越高，还可能往固定评测分布上特化。他们提出 **Explore-then-Integrate（ELITE）**：每一代从同一父代并行实现多种改进，检查程序本身以识别互补、冗余和冲突的机制，再把兼容的子集重写成一个后代——进化环内**不用**下游任务结果或候选的解题轨迹，只用结构/运行有效性的确定性检查。在 SWE-bench Pro 上，初始 Agent 从 **60.0%** 升到 **85.6%**，对照 Darwin Godel Machine（DGM）**86.7%**、Huxley-Godel Machine（HGM）**88.3%**，但候选任务评测次数为零，观测墙钟时间分别降为约 **1/8.8** 和 **1/3.2**。

## 迁移与限定

在不再额外适应的跨基准迁移中，ELITE 在 SWE-bench Verified 上平均 **73.3%**，在 Polyglot 上平均 **69.3%**。摘要的结论是：在他们的设定里，编程 Agent 可以在进化环内不做下游候选任务评测的情况下自我改进。本批未打开 PDF，也未见开源实现。

## 相关归档

- 本批日报：[research-daily-2026-11-18.md](../../briefs/daily/2026-11-18-research.md)
