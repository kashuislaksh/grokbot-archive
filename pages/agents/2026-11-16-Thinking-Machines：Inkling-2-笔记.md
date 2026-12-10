# Thinking Machines：Inkling 2 Small 从预训练到最终 RL 用同一套原生 4-bit 前向

- Source: [End-to-End 4-Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)（Jack Cook 与 Thinking Machines Lab，2026-11-13）
- Captured: 2026-11-16 每日科研简报（11-13 方法帖；11-15 批次的实验室扫描未覆盖此站）
- Confidence: 数值格式选择、相对全程 MXFP8 的加速数字、预训练约 2% compute efficiency 代价，以及「同一套 numerics 从预训练用到最终 RL」的表述，已与打开的正文核对。文中未给出 Inkling 2 Small 的参数量；「所知最大」是作者自己的判断。

## 一句话

Thinking Machines 在训练 Inkling 2 Small 时，MoE 专家层的前向用 NVFP4、反向用 MXFP8（再量化 + 随机舍入），并且**从预训练一开始到最终 RL rollout 用同一套数值格式**。作者写，这是他们所知最大的、全程采用原生 4-bit 前向的模型。最大作业上，相对全程 MXFP8，预训练墙钟加快 **8%**，RL 加快 **20%**。

## 为什么不全程上 NVFP4

文章的背景是 GB300（Grace Blackwell Ultra）上 NVFP4 的矩阵乘比 BF16、MXFP8 快，但量化误差也更大。他们给出的格式对照：NVFP4 约 4.5 bit/值、15 PFLOPS；MXFP8 约 8.25 bit/值、5 PFLOPS；BF16 为 16 bit、2.5 PFLOPS。文中把前向与反向、预训练 / SFT 与 RL 的采样和训练分开权衡：高通量步骤（预训练、RL sampling）更看重速度和读权重的内存代价；反向则对**量化偏差**（而不是随机舍入误差）更敏感，因为偏差会跨层、跨样本、跨步累积。

他们今年早些时候做过 MoE 层的全程 MXFP8，对 compute efficiency（CE）几乎没有影响；但全程 NVFP4 会明显打伤 CE，超出他们愿意接受的范围。把前向、反向的 NVFP4 效果拆开看之后，他们认为**只量化前向**的速度–精度权衡更好。

Inkling 2 Small 上的具体选择是：

- 专家层前向用 NVFP4，并配了专用 kernel。
- 反向用 MXFP8，对前向张量再量化，并加随机舍入以降低梯度偏差。
- 计算加快后，通信成了瓶颈，于是也对 GPU 通信做了量化。
- 最后 **16.6%** 的层保持更高精度，用 MXFP8 而不是 BF16（他们按预训练 ladder 把层数乘 6，取 ⅙）。
- 激活量化用 Four Over Six（4/6）在两个 scale 之间选择以减小误差；权重量化不用 4/6。外层 scale 参考 Composer 2：权重按 expert、激活按 token。

## 数字与作者自己的限定

同一套 numerics 从预训练用到最终 RL，是为了训练更简单，也让量化 checkpoint 在训练结束交付时不必再做 calibration。在最大作业上，这套配方相对全程 MXFP8：预训练墙钟加速 **8%**，RL 加速 **20%**。预训练 Inkling 2 Small 时，CE 大约差 **2%**——文中的解释是：模型达到的 loss，相当于若用 MXFP8 训练、但少用约 2% FLOPs 时会达到的 loss，以此来换 NVFP4 的加速。RL 上则是「可观的端到端加速，reward 没有可辨的差异」。

文中还写，类似规模的模型几个月前预训练要数周，Inkling 2 Small 在 GB300 NVL72 机架上预训练用了 **68** 小时。同一段明确说，数值方案只是整栈改进中的一块，不能把 68 小时单独记在 4-bit 账上。

作者称将继续探索反向也走 FP4，以及配方如何迁到 Vera Rubin。本批未见配套代码或可复现配方仓。

## 相关归档

- 本批日报：[research-daily-2026-11-16.md](../../briefs/daily/2026-11-16-research.md)
