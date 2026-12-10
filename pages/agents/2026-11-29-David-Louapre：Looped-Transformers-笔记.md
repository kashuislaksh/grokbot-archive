# David Louapre：Looped Transformers，同一组权重再算几遍

- Source: [@dotey 视频帖](https://x.com/dotey/status/2126711724359233963)（2026-11-29 00:16 北京时间），引用 [@lvwerra](https://x.com/lvwerra/status/2125985244214137153)（Leandro von Werra，2026-11-26 16:09 UTC）
- 宝玉与 von Werra 所链正文：David Louapre，《[Looped Transformers: Thinking twice with the same weights](https://huggingface.co/spaces/dlouapre/looped-transformers)》（页面标注 Nov. 25, 2026；本批打开了 HF Space、渲染站 [dlouapre-looped-transformers.hf.space](https://dlouapre-looped-transformers.hf.space/)，并阅读了源文 [app/src/content/chapters/post.mdx](https://huggingface.co/spaces/dlouapre/looped-transformers/raw/main/app/src/content/chapters/post.mdx)）
- 宝玉本期视频（约 347 秒 + 295 秒）：https://x.com/dotey/status/2126711724359233963/video/1 （本批未审看，下面不以口播为准）
- 相关：[2026-11-22-Thinking-Machines发布Inkling-2-Mini.md](2026-11-22-Thinking-Machines发布Inkling-2-Mini.md)、[2026-11-24-智谱GLM-5.4向Coding-Plan订阅开放：看图，每周额度比5.md](2026-11-24-智谱GLM-5.4向Coding-Plan订阅开放：看图，每周额度比5.md)
- Captured: 2026-11-29 08:30 北京时间 @dotey 早批
- Confidence: 循环层数、门控和微型实验的数字以已打开的 Louapre 正文为准。Inkling / GLM-5.4 的架构与评测数字是他对两家发布材料和 [TML-d24-varloop-research model card](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) 的转述；他在文末写 “check them against the card before publishing”，本批没有打开该 model card 或两家原始发布页去复核这些基准分数。微型实验是约一百万参数、单一合成任务、双向注意力，作者自己把它定位为机制说明，不是 26B 模型上的测量。

## 一句话

Thinking Machines 的 Inkling 2 Mini 和 Z.ai 的 GLM-5.4 都把中间若干层用同一组权重反复算多遍。科普作者 David Louapre 用「参数决定能存多少、循环决定能算几步」把这件事拆开，并在微型模型上做了四组对照；宝玉的视频帖把结论收成一句：参数决定书架多大，循环决定草稿打几遍。

## 两家模型怎么循环

Louapre 把普通 Transformer 里绑在一起的两件事拆开：一层既增加存储的参数，也增加每个 token 依次经过的计算步。Looped transformer 只让中间的 core 重复，prelude 和 coda 各跑一次。

- **Inkling 2 Mini**：24 层分成四块、每块 6 层；prelude 一次，中间 12 层的 core 跑 3 次，coda 一次，因此是 **24 层权重、每 token 48 次层计算**。MoE 总参 26.4B，每层 8/128 expert；跑一遍激活 3.4B，core 每多一遍大约再加 1B，三遍时相当于 5.4B 激活、存的仍是约 26B 的权重，checkpoint 约 20 GB。每一遍都从 prelude 的输出重新开始，第 2、3 遍再通过学到的门控并入上一遍的「留言」；门控训练之初是关着的，训练中才逐渐打开。48 次层计算各自保留 KV cache，注意力显存仍随遍数增长。作者转述：循环中间 12 层在 28 项评测里有 27 项优于循环最后 12 层；同系列非循环对照训练算力少 7.5%，但要达到循环模型在长 agentic traces 上的 loss，推理算力要多 140%。另有研究变体 [TML-d24-varloop-research](https://huggingface.co/thinkingmachines/TML-d24-varloop-research)，训练时用 1 到 5 遍，加载时可选遍数。
- **GLM-5.4**：约 750B，不是从零训成循环模型，而是把已经预训练好的 GLM-5 基座做继续训练，让其中 **28 层跑两遍**。官方理由（Louapre 引用）是：同等预训练算力下，从零训练的 looped 模型仍落后于不共享权重的模型。为避免第二遍把隐藏状态写爆，他们用「每个 token、每一遍」的门控决定写回多少；训练后第一遍写得保守，第二遍把门开大，更难的 token 第一遍更新也更大。第二遍复用第一遍选出的注意力 cache，自己只保留一段短滑动窗口，并复用第一遍的稀疏注意力索引。作者转述他们对 30B 对照的结果：同等参数量下，循环版训练算力大约多 10%，提升主要在数学、科学推理和长上下文。

## 微型实验在说明什么

任务是「寻宝」式的链跟踪：点落在圆环上，模型要顺着箭头走到终点。作者训了约百万参数的小模型（「普通 GPU 上几分钟」），对应宝玉列出的几个问题：

1. **不加参数为何能变深？** 循环家族的 core 只有 1 层、重复 1–4 次，参数始终约 0.63M；深层家族则是 1–4 层各跑一次，参数从 0.63M 长到 1.22M。跟踪最多 48 跳的链时，能走多远主要跟「实际应用了多少层」走在一起，而不是跟存了多少参数：3 层恰好走到 7 跳后崩溃，与指针跳跃 (2^L-1) 的预期一致；6 层时两家都能做完 48 跳。循环模型在参数一个不增的情况下，可以从 7 跳走到 48 跳。
2. **多循环能多背知识吗？** 不能。在一张一百万条随机事实表上，浅模型、4 遍循环和同等应用层数但参数更多的深层模型相比，能记住多少主要由参数量决定，循环帮不上忙。这与他转述的 Inkling 变体在 SimpleQA Verified 上 1 遍 6.3、3 遍 7.3「几乎没动」相一致（数字未复核 model card）。
3. **考试时临时加轮管用吗？** 结论里写：超出训练时用过的遍数不久，收益就会停。他转述 Inkling 变体训练最多 5 遍、后期训练用 3 遍，Humanity's Last Exam 在 3/4/5 遍是 24.9、25.4、25.9，几乎不再涨（同样未复核 model card）。
4. **每一轮在算什么，以及为什么会崩、门控如何学会停。** 没有门控时，内部状态会随遍数增大。小模型里的门控会在前几遍开着，答案找到后几乎降到零，而且更长的链关得更晚——这是一种自适应计算。作者也写：若像 Inkling 那样把门控从全关开始、又只有很小的训练预算，门可能一直开不起来，多余的遍就等于没跑。

作者自己的总括：多一遍有助于多步推理，不加知识；收益会到头；循环需要稳定机制；同等算力下并不是免费午餐——当稀缺的是能塞进笔记本或一块 GPU 的权重，而不是算力时，循环才划算。他还转述两家都报告循环模型写出的推理更短（例如该 Inkling 变体在 GPQA 上 1 遍 3,703 token、3 遍 1,731；GLM-5.4 输出短 10%–14%），但他的玩具模型只输出一个 token，这件事复现不了。

## 宝玉怎么讲

长帖先点名 Inkling 2 Mini 和 GLM-5.4，再用「书架大小 vs 打草稿遍数」对应 Louapre 的四组实验，末尾那句结论与正文一致。资料来源三行分别指向 Louapre 此文、Thinking Machines 对 Inkling 2 Mini 与 TML-d24-varloop-research 的材料，以及 Z.ai 的 GLM-5.4 页。视频本身本批未看。

## 为何值得记

循环层是这两款新模型共享的结构选择，也是「推理要的是步数、记忆要的是参数」的一次清楚对照。以后若要解释 Inkling / GLM-5.4 为什么要 loop，或对照可变遍数和门控，可以从这篇和两家原始笔记一起回去。

## 关键词

Looped Transformer, David Louapre, Inkling 2 Mini, GLM-5.4, prelude-core-coda, 门控, test-time compute
