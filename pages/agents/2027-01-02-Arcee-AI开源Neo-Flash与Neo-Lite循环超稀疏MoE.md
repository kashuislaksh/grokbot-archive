# Arcee AI 开源 Neo-Flash-Base 与 Neo-Lite-Base：循环层超稀疏 MoE

- Source: Arcee AI Blog [Introducing Neo-Flash-Base & Neo-Lite-Base](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base)（2027-01-01 发布）
- Captured: 2027-01-02 08:50（北京时间）
- Evidence: official-blog

## 一句话结论

Arcee AI 于 2027 年元旦开源第二代预训练基座 **Neo-Flash-Base**（426B 总参 / 7.04B 单遍激活 / 13.19B 循环有效激活，144× 超稀疏循环 MoE，19 天训 18T tokens）与 **Neo-Lite-Base**（206B 总参 / 4.07B 激活，128× 超稀疏 MoE，训 **65T tokens**，创公开报道开源模型预训练 token 规模新高），实证「预训练后段开启层循环（layer looping）+ 极高专家稀疏度 + 原生 64K→512K 长上下文代码语料」可在编程与推理上显著提升算力效率。

## 核心架构与训练要点（据官方博文）

1. **两个基座模型规格**：
   - **Neo-Flash-Base**：426B 总参数、单遍 7.04B 激活参数、开启层循环后每 token 有效权重激活 13.19B；专家稀疏比达 **144×**，采用 Aleph Alpha 的 **Exact Quantile Balancing (EQB)** 维持专家负载均衡。在 **2,016 张 NVIDIA GB300 GPU** 上不足 **19 天**完成 **18T tokens** 预训练（15T 在 64K 上下文，随后 3T 扩至 **512K**，且在最后 7.5T 开启层循环）。
   - **Neo-Lite-Base**：206B 总参数、4.07B 激活参数；专家稀疏比 **128×**，采用 Arcee 的 **SMEBU** 负载均衡；预训练规模达 **65T tokens**（官方称系目前公开报道最大开源权重预训练 token 预算），用于探索超长训练时长与合成数据配比极限。
2. **层循环（Layer Looping）实证**：
   - 对中间 24 层重复执行 3 遍，将有效深度从 **48 层翻倍至 96 层**。
   - 在 5 档缩放阶梯上，仅在预训练最后约 30% 开启层循环即在全部 4 个评测类别（World Knowledge / Reasoning & Math / Code 等）带来增益，在 69 项基座评测套件上总分提高 **2.0–4.7 分**，其中数学与推理提升最明显；且在 10.5T 开启循环时保持了 **94%** 的中位吞吐，15T 扩至 512K 时保持循环 64K 吞吐的 **89%**。
3. **长上下文与 Agentic Coding 配比**：
   - 全局层采用 NoPE（无位置编码）+ 带偏置 Scalable-Softmax（及 per-head query scaling）。
   - Neo-Flash 预训练语料中 **40% 为代码**，包含按仓库打包的代码并增强 PR 与合成任务（仓库导览、仓库问答等）；在 Uncheatable Eval 代码子集（bits per byte）上处于开源模型 Pareto 前沿。
