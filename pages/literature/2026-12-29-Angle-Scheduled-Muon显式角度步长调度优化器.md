# Angle-Scheduled Muon（ASM）：用显式角度步长调度替代 Muon 的隐式步长衰减

- Source: arXiv [2612.34357](https://arxiv.org/abs/2612.34357)（cs.LG，2026-12-21 提交，ICLR 2027 录用）
- Captured: 2026-12-29 08:48（北京时间）
- Evidence: abstract-only
- Authors: Chengxiang Huang, Haopeng Zhang, Rui Dai, Kaikui Liu, Xiangxiang Chu, Piotr Koniusz

## 一句话结论

指出 Muon 优化器在恒定学习率下因权重范数增长而产生「隐式角度步长衰减」，提出即插即用改进 **Angle-Scheduled Muon（ASM）**：保持正交化方向不变，将更新长度显式设为当前权重范数的预定比例，仅增范数计算即可在语言建模与图像分类上稳定优于 Muon 及近期变体。

## 核心观察与方法（据摘要）

1. **隐式步长衰减**：Muon 正交化动量使每次矩阵更新的绝对范数由学习率与矩阵形状固定，但训练期间权重范数持续增大，导致「更新范数 / 权重范数」（即角度步长）按权重增长速率被动衰减，脱离学习率调度控制。
2. **显式角度调度（ASM）**：保留 Muon 的正交化更新方向，将每步更新长度设为当前权重范数的预设比例，使所有权重矩阵遵循统一的角度步长计划。
3. **开销与效果**：属于 Muon 的即插即用修改，只增加范数计算，不增加额外正交化或梯度计算；在语言建模与图像分类任务上以有限开销稳定优于 Muon 及近期 Muon 变体。
