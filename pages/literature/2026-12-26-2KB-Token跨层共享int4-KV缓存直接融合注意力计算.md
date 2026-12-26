# The 2KB Token：跨层共享 int4 KV 缓存与免解包融合 Triton 注意力

- Source: arXiv [2612.40502](https://arxiv.org/abs/2612.40502)（The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache；Lucian Bicsi；提交于 2026-12-24，列于 arXiv **Friday, 25 December 2026** 场，cs.LG / cs.CL / cs.DC；12 页）
- Captured: 2026-12-26 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

将单 token 全层 KV 压缩 **64–72×** 进共享 **2 KB int4** 编码，通过融合 Triton kernel 直接在其上算注意力而**永不解包回 bf16**；冻结主干单卡数小时自蒸馏即可在单张 24 GB L4 上并发跑 **64 条 32k 序列**（吞吐最高 **5.25×**）。

## 摘要中的要点（作者自报）

- **内存瓶颈**：bf16 下 Qwen3-4B 单 token KV 占 **147 KB**，24 GB 显卡仅跑 4 条并发 32k 序列即 OOM（Llama-3.1-8B 仅 2 条）。
- **核心机制**：
  - 将 token 的所有层 K/V 联合压缩为单一共享 **2 KB int4** code（压缩比 **64–72×**）；
  - 每层只读取该 code 的深度局部循环切片（depth-local cyclic slice），在无近似前提下把单层访存流量压至 bf16 的 **1/2.67**；
  - 融合 Triton kernel 直接在压缩编码上做注意力计算，全程不重建 bf16 K/V。
- **低成本适配**：冻结全部模型权重，仅在单卡上离线用自蒸馏 KL healing 训练轻量线性编解码器，数小时即可完成。
- **质量与性能（Qwen3-4B & Llama-3.1-8B-Instruct）**：
  - 8 任务 LongBench 保持精确 bf16 得分的 **98.8–99.3%**，32k RULER 大海捞针与 bf16 持平；叠加 SnapKV 可达 **1 KB/token（144×）** 且零掉点；
  - 单张 **24 GB L4** 上，同 batch 解码快于 FlashDecoding bf16（比逐层重建 K/V 快 **7.9–9.0×**），并发 batch 放大 **21–32×**（最高 **64 条 32k 并发、超 2M 缓存 token**），峰值吞吐提升 **2.0–5.25×**。

## 为何值得记

不改主干权重、不走先解包再算注意力的老路，直接把跨层 KV 压缩做进融合算子，对边缘/单卡高并发长上下文与多 Agent 推理极有工程参考价值。
