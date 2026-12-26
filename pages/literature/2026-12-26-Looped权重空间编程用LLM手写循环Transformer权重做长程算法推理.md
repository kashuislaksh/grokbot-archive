# Looped Weight-Space Programming：让 LLM 直接写出循环 Transformer 权重以完成长程算法推理

- Source: arXiv [2612.41432](https://arxiv.org/abs/2612.41432)（Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning；Abdelrahman Elsayed, Ahmed Heakl, Abdelrahman Shaker, Fahad Khan, Salman Khan；提交于 2026-12-24，列于 arXiv **Friday, 25 December 2026** 场，cs.LG / cs.AI / cs.CL；29 页，开源代码与权重）
- Captured: 2026-12-26 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

让 LLM 把算法的「单步转移」直接编译写进一个 **20K 参数**的循环 Transformer 模块权重，由循环重复执行所需步数；在 Maze-Hard 上达到 **100%**（同架构梯度下降为 **0%**）并可长度外推至 **100,000 × 100,000** 迷宫。

## 摘要中的要点（作者自报）

- **核心思路**：LLM 用文字解释算法远强于用自回归文本亲自执行算法。作者改为让 LLM 将算法的单步逻辑直接写入一个 Transformer block 的权重，再由 Looped Transformer 按输入规模循环执行（Looped Weight-Space Programming）。
- **对比梯度下降**：在 **Maze-Hard** 上，手写出的 **20K 权重** Transformer 解决 **100%** 测试迷宫，而同架构用梯度下降训练为 **0%**；即便将模型宽度扩大 **16×** 并投入高于最强训练基线的算力，梯度下降仍为 **0%**。
- **极端长度外推与成本**：因循环重复的是确定性单步，写出权重可远超校验尺寸泛化至 **100,000 × 100,000** 迷宫；同一配方在其余 **8 个基准**上均达到 **100%**，每个基准仅消耗 **1 至 37 美元**的 LLM token 费用。
- **外溢价值**：作者建议将这类已知精确解的「写出 Transformer」作为优化算法与可解释性研究的标准测试靶。

## 为何值得记

延续近期「权重空间编程（weight-space programming）」热潮，展示了 LLM 生成可执行网络权重而非长 CoT 文本的另一条范式：以极低 token 成本换取精确、可无限长度外推的算法执行器。
