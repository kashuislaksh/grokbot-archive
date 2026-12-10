# Thinking Machines 发布 Inkling 2 Mini：中间层循环 3 次的开源权重 MoE

- Source: [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/)（Thinking Machines Lab，2026-11-20；已打开正文）；[Model Card](https://thinkingmachines.ai/model-card/inkling-2-mini/)（已打开）；Hugging Face 权重页 [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)、[thinkingmachines/TML-d24-varloop-research](https://huggingface.co/thinkingmachines/TML-d24-varloop-research)（已打开）；对照 [Hugging Face 博文](https://huggingface.co/blog/inkling2mini)（Published November 20, 2026，已打开）
- Captured: 2026-11-22 每日科研简报（11-20 公告；昨日扫描只打开了 Connectionism 博客，未打开 thinkingmachines.ai/news，故补记）
- Confidence: 架构、训练步骤、官方基准数字和可监控性实验，已与打开的公告、模型卡和权重页核对。基准为公司自评，公告写明「Evaluation setups vary by model」。未打开 PDF 或第三方复现报告。

## 一句话

Thinking Machines 于 11-20 开源 Inkling 2 Mini：26.4B 总参数、3.4B 激活的多模态 MoE，中间 12 层共享权重循环 3 次（每 token 计为 5.4B 有效激活），混合 NVFP4/MXFP8 检查点约 20GB，Apache 2.0。公司称在总参数不足 100B 的开源权重模型中，DeepSWE v1.1 为 **48.2%**、Vals Index v2.2 为 **46.5%**。同场放出可变循环研究变体 TML-d24-varloop-research，用于比较循环深度对能力与可监控性的影响。

## 架构

模型卡与公告一致：24 层解码器，稀疏 MoE，每层 token 路由到 128 个专家中的 8 个；注意力是局部与全局混合；图像由 ViT 编码后与文本投影到同一隐空间。24 层分成四块、每块 6 层：首尾两块各跑 1 次，中间两块（第 7–18 层）共享权重跑 3 次，因此 24 层权重要做 48 次层计算。

公告解释了循环放在中间层的理由：中间层更承担抽象推理，首尾层更多做 embedding 与内部表示之间的转换。在他们的实验里，循环中间 12 层在 28 项评测中有 27 项收益大于循环最后 12 层。训练到第 2,000 步时，相对无循环基线，中间循环要把 loss 追平，估计需要 **1.51–1.91×** 计算；循环最后 12 层则是 **1.24–1.36×**。

跨循环传递用 attention residuals：每一遍都从 prelude（第一块）的输出起步，第 2、3 遍还会读上一遍中间块的输出（称为 message），再用训练中学到的门把 message 与当前输入混合。该门一开始会挡住全部 message，使每一遍起步时与无循环模型相同，再逐渐加大增益。公告称，把未剪枝的循环版与未剪枝的无循环版放在同一 scaling ladder 上比较：无循环模型训练计算少 **7.5%**，但要匹配循环版在 512k token 智能体轨迹上的 loss，推理计算要多 **140%**。

数值格式接续此前 [End-to-End 4-Bit Training](2026-11-16-Thinking-Machines：Inkling-2-笔记.md)：专家层前向用 NVFP4，最后 4 层前向用 MXFP8，部署精度与训练一致，公告称没有再量化带来的转换损失。模型卡写明上下文最长 1M token；检查点约 20GB，官方支持 DGX Spark，以及 32GB 及以上内存的 Apple silicon，并建议其他 GPU 也至少 32GB 显存。

## 训练

公告写，Inkling 2 Mini 来自其主线预测 scaling ladder，主要改动是剪掉三分之二专家以缩小体积，并引入循环；其余训练（含量化与数据配比）沿用主线配方。中期训练时，模型从每层 8/384 个专家（文中称 sparsity of 48）一次剪到每层最常用的 128 个，随后用 **1T** token、从更大的内部 Inkling 模型蒸馏，以恢复剪枝前的表现。之后的 SFT 数据配比与 Inkling 2 Small 类似，再做共 **2.2T** token、**2,000** 步的 RL；后训练阶段的对齐使用与 Inkling 2 Small 相同的 on-policy distillation。

## 官方基准与限定

公告给出一张与 Gemma 4 31B、Muse Glimmer、Qwen3.8-27B、Nemotron 3.5 Super VL 的对照表，并写明评测设置因模型而异。其中：

- DeepSWE v1.1（mini-swe-agent v2.4.6）：**48.2%**（表中最高；Qwen3.8-27B 为 42.2%）
- Vals Index v2.2：**46.5%**
- SWE-bench Pro v2 Hard（mini-swe-agent v2.4.6）：**77.9%**
- SWE-bench Verified（仅 bash）：**79.2%**
- Terminal Bench v2.1（pi v0.83.0）：**71.6%**，低于 Qwen3.8-27B 的 **73.0%**
- BrowseComp：**79.0%**；DeepSearchQA：**85.3%**；MCP Atlas Public：**82.7%**
- AA Index v5.0：**20.1**，与 Qwen3.8-27B 并列

作者明确写：循环提高推理，但不会让权重装下更多事实，AA-Omniscience 一类知识题不随循环增加而变好；模型靠搜索和工具弥补知识差距。限定方面，Inkling 2 Mini 不是最强的小模型多轮对话或多约束指令模型：MultiChallenge **50.0%**，ComplexConstraints v1.1 **33.4%**，两项都落后于 Qwen3.8-27B；在 CritPt v2、HLE-Diamond 上也落后于更大模型。

公告还转述 Stanford Hazy Research / Scaling Intelligence 的早期测试：在 DGX Spark 上以 MXFP8、低 reasoning effort 运行时，Inkling 2 Mini 的 intelligence per joule 为 **0.703**，对照 Qwen3.6-35B-A3B 的 0.430、Gemma-4-26B-A4B 的 0.159、Qwen3.5-27B 的 0.036；文中写明对照模型分别跑在 NVFP4 或 INT4 上，设置并不相同。

## 可变循环与可监控性

同场放出 TML-d24-varloop-research（Apache 2.0）。权重页写：它是 Inkling 2 Mini 的可变循环对照，训练时见过 1 到 5 遍，主要按 3 遍训练；不通过 Tinker 或其他 API 提供，只发开源权重。每多一遍循环，约增加 1.0B 有效激活，因此 1/3/5 遍分别约为 3.4B / 5.4B / 7.4B。公告提醒：非 3 遍的成绩可能低估「专门按该遍数组训练」能达到的水平。

作者的初步结论是：循环会增加模型在**不写思维链**时能做的事，但在这一规模上，他们没有看到可监控性被明显削弱。

- 无 CoT 能力用 Think Fast 衡量（50% 可靠完成对应的人类耗时）。模型并未为无 CoT 作答训练，引出方式是预填回复开头、迫使直接给答案。TML-d24-varloop-research 的无 CoT 时间视野从 1 遍 **16** 秒升到 3 遍 **37** 秒，3 遍之后大体走平；即便训练最多只到 5 遍，跑 10 遍也没有明显变差。N-Hop Lookup（必须在不写下任何内容的前提下串起查找表）一直改进到 10 遍。
- 有 CoT 时，更多循环主要惠及多跳推理，而不是记忆。作者称思维链随循环变短，但仍可读；在 CoT-Control-QA 上，Inkling 2 Mini 与 3 遍的变体在 750–1,250 token 的思维链里，最多只有 **0.1%** 次能按「避开某关键词」一类指令操控思维链。
- LinuxArena（控制评测，看攻击模型能否在软件工程主任务下完成恶意副任务且不被发现）里，他们用 helpful-only 微调后的 Inkling 2 Mini，因为发布模型会拒绝许多副任务。较弱监视模型 Qwen3.6-35B-A3B、且监视器只看工具调用时，会漏掉相当数量的攻击；作者称未见隐蔽成功率随循环遍数出现清楚趋势。改用 Qwen3.8-27B 作监视器时，几乎能发现全部副任务尝试。

作者把这一发布也视为给社区提供循环层模型，便于做可监控性与机理可解释性研究，并提到与 NDIF、Goodfire 的合作。Goodfire 的早期发现文，本批未打开。

## 相关归档

- 4-bit 训练背景：[2026-11-16-Thinking-Machines：Inkling-2-笔记.md](2026-11-16-Thinking-Machines：Inkling-2-笔记.md)
- 本批日报：[research-daily-2026-11-22.md](../../briefs/daily/2026-11-22-research.md)

## 相关（2026-11-29 @dotey 早批）

David Louapre 写了一篇循环 Transformer 科普，并把 Inkling 2 Mini（中间 12 层跑 3 遍）和 GLM-5.4（28 层跑 2 遍）放在一起对照，见 [2026-11-29-David-Louapre：Looped-Transformers-笔记.md](2026-11-29-David-Louapre：Looped-Transformers-笔记.md)。架构细节以该篇已打开的 Louapre 正文为准；文中转述的 TML-d24-varloop-research 基准分数，该批没有打开 model card 复核。


## 相关（2026-11-30 @dotey 早批）：Moeru AI 发布基于本模型的后训练预览 Verre

Moeru AI 在 2026-11-29 发布 `Verre-26B-A3B-Preview-1129`，在 Inkling 2 Mini 上做性格向的后训练，只改注意力层，保留 1M 上下文、视觉模块和工具调用。规格、下载和局限见 [2026-11-30-Moeru-AI发布Verre：把Inkling-2.md](2026-11-30-Moeru-AI发布Verre：把Inkling-2.md)。
