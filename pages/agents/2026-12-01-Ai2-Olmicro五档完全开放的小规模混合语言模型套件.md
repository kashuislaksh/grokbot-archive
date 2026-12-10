# Ai2 Olmicro：五档完全开放的小规模混合语言模型套件

- 来源：[Introducing Olmicro: Small, efficient hybrid models built in the open](https://allenai.org/blog/olmicro)（November 30, 2026；已打开正文）
- 系列介绍：[One week, four new tools to help researchers study and build AI](https://allenai.org/blog/beyond-the-model)（November 30, 2026；已打开正文）。Olmicro 是 Beyond the Model 一周四弹的第一弹，其余三弹本批尚未发布。
- 技术报告页（已打开）：[Olmicro: Scaling Down to Accelerate the Science of Language Models](https://allenai.org/papers/olmicro)。报告列出作者单位为 Ai2、华盛顿大学、纽约大学、Mila、TTIC 等，并给出模型、评测、训练日志与代码入口（`allenai/olmicro`）。本批未打开 Hugging Face 模型卡（该 URL 返回 401），也未打开 GitHub 仓库页。
- Captured: 2026-12-01 每日科研简报
- Confidence: 规模、token、分数和显存估计均来自已打开的博文，并与技术报告摘要交叉核对过 RL / SFT 后的 MATH-500 与 AIME 2026 数字。属官方自评，本批未独立跑评测。

## 一句话

Ai2 把 Pythia 那种「同一配方、多尺度、带中间 checkpoint」的开放套件，更新到混合架构、64K 上下文和可做后训练的现代小模型上，并证明即使最小档也能在有限算力下用 RL 或 SFT 把数学推理明显做上去。

## 模型与配方

- 五档：275M、450M、810M、1.4B、2.7B，全部是基座模型。
- 架构沿用 Olmo Hybrid，把循环 Gated DeltaNet 与全注意力的比例从 3:1 提高到 4:1（即 80% / 20%），并去掉位置编码。只有五分之一的层需要随长度增长的 KV cache。
- 三阶段训练一致：预训练按规模从 423B 到 5.07T token；中训加 100B 精选 token；长上下文再加 100B，把窗口扩到 64K。技术报告摘要还写预训练按每个非嵌入参数 2000 token 的预算，随后固定 200B 做中训和长上下文扩展，与博文的 100B+100B 一致。
- 训练成本（官方表述）：最小档 275M 大约在单台 8 GPU 的 NVIDIA B300 节点上跑一天；2.7B 大约在 16 台这样的节点上跑一周。
- 三个阶段合计释放 1,707 个中间 checkpoint，每 1,000 步存一次（小于 2.7B 的模型在长上下文阶段每 5,000 步存一次），并开放训练数据、代码和评测结果。

## 文中给出的基座成绩

- 对照 37 个其他开放基座，评测套件是随 Olmo 3 引入的 OlmoBaseEval（选择题、阅读理解、数学、代码）。
- Olmicro 2.7B 在五个任务簇上平均 56.5，与 SmolLM3 3B 的 56.7 大致相当，训练 token 为 5.27T 对 11.2T。在有公开 token 数、非蒸馏模型的计算量对照里，作者写只有 Falcon-H1 在相近计算预算上更高。
- 用较小四档拟合的对数线性趋势，对留出的 2.7B 在 OlmoBaseEval 上的预测误差在 0.3 分以内。
- 生成式 QA 簇（含 DROP、SQuAD、CoQA 等）：2.7B 为 68.6，SmolLM3 3B 为 67.8，Qwen2.5 3B 为 64.5。
- 长上下文：在所有对照模型都支持的 32,768 token 上，Olmicro 在 HELMET 与 RULER 上超过多数相近规模基座。65,536 token 时，作者估计 2.7B 的上下文显存约 1.55 GiB，相当于同等全注意力模型的约五分之一（7.50 GiB），也低于 SmolLM3 3B 的 4.50 GiB 和 Llama 3.2 3B 的 7.00 GiB。在 32,768 token 的综合长上下文分数上，Qwen3.5、Gemma 4、Granite 4.0 H 等更新的混合或滑动窗口模型可以在相近或更低显存下更高；但 2.7B 在长文档问答和上下文学习上超过 Qwen3.5 4B 与 Gemma 4 E4B。
- 去掉位置编码的理由：循环层按序处理 token，扩展上下文时不必像 RoPE 那样重缩放，三个训练阶段可以保持同一架构。

## 后训练实验

- 直接在五个基座上做数学 RL，不先做指令微调，奖励正确答题，只跑 400 步：所有规模的 MATH-500 准确率至少翻倍。2.7B 从 37.4% 升到 77.3%；AIME 2026 的 pass@1 从 1.5% 升到 14.5%。1.4B 及以下的这些 RL 跑在单个 GPU 节点上不到七小时。评测设定（博文）：每题 4 个样本、回复上限 32,768 token、温度 1.0、top-p 0.95，触达长度上限计为错误。
- 用 Olmo 3 推理 SFT 所用的 Dolci 3 Think SFT 微调后，2.7B 在 AIME 2026 上为 35%，接近更大的 Qwen3.5 4B（38.9%）。SFT 成绩大体随规模上升，但 810M 在若干数学基准上超过 1.4B。

## 限度

这是研究套件和官方自评，不是新的前沿通用模型发布。Hugging Face 模型页本批未能打开。Beyond the Model 其余三弹（科学与网页研究智能体、多模态空间能力等）只在介绍页预告，尚未见到正文。

## 相关归档

- 本批日报：[research-daily-2026-12-01.md](../../briefs/daily/2026-12-01-research.md)
