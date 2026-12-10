# Agent 基准往往在任务还没用完时就排不出名次

- 论文：[Agent Benchmarks Stop Ranking Before They Run Out of Tasks](https://arxiv.org/abs/2611.13541)（[HTML](https://arxiv.org/html/2611.13541v1)），arXiv 2026-11-10 提交，周三（11-11）挂牌；作者 Zihan Dong、Qishi Zhan、Minxuan Hu
- 打开全文后未见官方代码仓。工作是对已发布 run 的重打分，并在 Terminal-Bench 上做了对照复跑。

## 一句话
数据科学 / ML 工程类 agent 基准（MLE-bench、ALE-Bench、SWE-fficiency、AlgoTune 等）看起来「刷满了」，常常是计分方式的问题，不是题目用尽。把一次 run 压成通过/不通过这一位，既太粗，又被参考线封顶；加更难的及格线只是把能分辨的能力带挪走，分级计分才能拉开。

## 两个失败模式
1. **太粗**：SWE-bench Verified 上，前十名里相邻系统的差距小于测试本身的误差；把这些测试错误改掉之后的名次重排，并不比随机删掉每个 agent 六分之一的通过题更大。
2. **被参考线封顶**：ALE-Bench 的官方竞赛分能把前十分成三档；若按「是否超过中位人类」做通过/不通过，五个模型在 40 题里通过 39 题，前十变成一档——尽管近一半 run 已经超过那个中位人类。只给参考线以下的部分分仍然并成一档；把超过参考线的幅度算进去，才能恢复分档。

## 提高及格线不够
把 ALE-Bench 141 个已知或可估计发布日期的模型分成 2025 年底前 46 个与之后 95 个：中位人类线把后期前十并在一起；竞赛冠军线能把后期前十分成两档，但会让早期模型中 **89%** 在每道题上都得零。把及格线调到能分开早期模型，后期前十又并回一档。线性分还会被少数题主导：ALE-Bench 有一道题的竞赛分跨四个数量级，线性分的 **79%** 来自最高的 5% 题目（log-ratio 只有 11%）。

## 建议的计分
作者推导一种带日期锚点的 **clipped log-ratio**：把基准量 \(J\) 相对 baseline / reference 做成比值，参考线记 1，并在约 3 个 reference gap 处截断，避免某一题独占分数。成本单独作为一根轴，和完成质量一起看 Pareto；宣称领先时要给出「每一倍成本换多少倍质量」的交换率区间。在 Terminal-Bench 的对照复跑里，通过/不通过打成平手的模型，在测试丢掉的那个连续量上可以相差十倍以上。

## 局限（文内自述）
逐 agent 的 verifier 误差只能在 SWE-bench Verified 上讨论；滑动窗口结果主要靠 ALE-Bench（日期有部分重建）；Terminal-Bench 复跑对「打平模型」的总体分离偏临界（三次试验）。目标函数仍可能被刷，gate 必须保持严格。

## 为何值得记
以后看 SWE-bench / Terminal-Bench / ALE-Bench 的「第一」时，先问它用的是通过率和连续目标中的哪一个，成本有没有单独报。这是评测设计问题，不是再堆更难题集就能解决的。

## 关键词
agent benchmark, pass/fail, graded credit, clipped log-ratio, SWE-bench Verified, ALE-Bench, Terminal-Bench
