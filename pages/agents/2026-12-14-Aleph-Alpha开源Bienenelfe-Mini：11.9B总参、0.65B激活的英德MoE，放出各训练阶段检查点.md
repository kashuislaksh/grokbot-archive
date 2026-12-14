# Aleph Alpha 开源 Bienenelfe-Mini：11.9B 总参、0.65B 激活的英德 MoE，放出各训练阶段检查点

- Source: Aleph Alpha 博客 [Bienenelfe-Mini: A Capable MoE for Research](https://aleph-alpha.com/en/blog/bienenelfe-mini/)（日期 12/12/2026，已读全文）；技术报告 [Bienenelfe-Mini: A Small Open-Weight Mixture-of-Experts Model](https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf)（38 页，PDF 创建时间 2026-12-11）；Hugging Face [Aleph-Alpha/Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)（仓库创建 2026-11-24，最后修改 2026-12-12 09:05 UTC）
- Captured: 2026-12-14 每日科研简报
- Evidence: 已读博客全文与技术报告摘要、代理模型案例一节；未通读技术报告全文

## 一句话

Aleph Alpha 于 12-12 发布面向研究的小模型 Bienenelfe-Mini，并以 Apache 2.0 放出基座、SFT 后、RL 后及中间检查点。它原本是开发 Bienenelfe 1.0/1.1 时的代理模型，用来低成本试验预训练与后训练配方。

## 规格与发布内容（博客）

- 英德双语推理 MoE：总参数 11.9B，每 token 激活 0.65B；50 层全 MoE，384 个专家中每 token 选 6 个，另有 1 个共享专家；架构是 Bienenelfe 1.0 宽度缩小 2.5 倍。
- 预训练 10T token，中期训练 2T，长上下文扩展 100B；最长训练长度 256k，外推最大上下文 1M。
- 后训练沿用 Bienenelfe 1.1 配方并略作更新，另加闭卷问答中弃答的奖励；支持工具调用和 none、low、medium、high 四档推理强度。
- 检查点：Base（预训练、中期训练与长上下文扩展后）、SFT（8,000 步、约 268B token）、最终 RL 模型（2,000 步 RL），以及加了来自 Bienenelfe 1.1 的在策略蒸馏的 (+OPD) 版本、RL 中间检查点和 GGUF 量化版。
- 资源：默认 FP8 约需 12GB 显存；BF16 可在单张 40GB A100 上运行；用 verl 做 RL 单节点即可（8 张 A100 或 H100）。

## 评测（博客，Aleph Alpha 自报）

- Base 的 Overall 为 71.0，后训练后为 65.5；博客称在所比较的开源小模型中均为最高，例如后训练后 MiniCPM5 2B 为 57.7、Qwen3.5 4B 为 59.4。作为参照的 Bienenelfe 1.1 为 75.6、Inkling 2 Mini 为 77.5。
- 后训练后 AIME 2026 为 86.9，SWE-bench Verified 为 57.8，BFCL v4 overall 为 59.0。
- 短板：长上下文、智能体工具使用和英文行业 RAG 落后于激活参数多三到七倍的稠密模型；MiniCPM5 在 AA-Omniscience 上的幻觉更少。
- 博客明确说它不面向生产使用，生产场景推荐 Bienenelfe 1.1。

## 作为代理模型的经验（博客与技术报告）

- SFT：在 Bienenelfe-Mini 与 Bienenelfe 1.0/1.1 上各跑了 18 个数据配方。知识、数学、代码、指令跟随基准上，当两个配方在 Bienenelfe-Mini 上相差至少 10 分时，大小模型对配方的排序约 90% 一致（所有配方对为 72%）；智能体基准上的一致性停留在随机水平，因此智能体配方直接在大模型上测试。
- RL：Bienenelfe 1.1 的推理长度惩罚是在 Bienenelfe-Mini 上开发的，该惩罚促成 Bienenelfe 1.1 相比 1.0 平均每任务输出 token 减少 41%。但代理模型不能复现所有效应：RL 期间高、低推理强度的输出长度差距，Bienenelfe 1.1 扩大 30–40%，Bienenelfe-Mini 在智能体环境只扩大 10–11%。
