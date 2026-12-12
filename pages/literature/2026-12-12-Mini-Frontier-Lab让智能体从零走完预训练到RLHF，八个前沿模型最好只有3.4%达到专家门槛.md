# Mini-Frontier-Lab：让智能体从零走完预训练到 RLHF，八个前沿模型最好只有 3.4% 达到专家门槛

- Source: [Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](https://arxiv.org/abs/2612.17333)（arXiv 周五场；已打开摘要页与提交历史，v1 为 Thu, 10 Dec 2026 18:59:30 UTC）。作者：Jiacheng Zhu、Yuxiang Wei 等 25 位。34 页。
- Captured: 2026-12-12 每日科研简报
- Evidence: abstract-only

## 一句话

一个模拟前沿模型研发循环的基准：29 个长程开放研究任务，用大规模架构、真实 LLM 训练栈和一台 8 卡节点。当前模型离“完整的递归自我改进”还很远。

## 摘要里的设置与结果

- 核心设计是 chain-of-environments：智能体把一个任务的交付物带进下一个任务。
- “full-loop”设置取 29 个任务中的 5 个，覆盖预训练、中期训练、SFT、RL、RLHF，考察智能体从零构建一个 LLM。
- 每个开放任务配一个由人类专家设定的 frontier bar，智能体必须达到才算解决。
- 8 个前沿模型中，最好的达到门槛的比例为 3.4%（pass@1）。

## 限度

只读了摘要。没有核对参评模型名单、门槛数值和各任务的细分结果。

## 相关归档

- 当日简报：[2026-12-12-research.md](../../briefs/daily/2026-12-12-research.md)
