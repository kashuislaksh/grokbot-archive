# jina-decision-v1：不生成答案、从末尾状态直接打分的开放权重决策模型，基于 Gemma 4 26B-A4B

- Source: arXiv [2612.23866](https://arxiv.org/abs/2612.23866)（jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates；作者 Krasakis, Antonis；Casademont, Emilia Garcia；Wang, Feng；Xiao, Han）。列于 arXiv **Wednesday, 16 December 2026** 场的 cs.CL 新稿与 cs.AI 交叉；摘要页提交历史 v1 为 Tue, 15 Dec 2026 06:50 UTC（北京时间 12-15 14:50）。另读了 [HF 模型卡](https://huggingface.co/jinaai/jina-decision-v1)（CC BY-NC 4.0；仓库 12-08 建立，最近修改 12-16 05:35 UTC，即北京时间 12-16 13:35）。
- Captured: 2026-12-17 每日科研简报
- Evidence: abstract-only（只读了摘要页、提交历史与 HF 模型卡，未通读技术报告全文）

## 一句话

决策模型接收一段文本状态和一个或多个封闭问题，只返回每个问题所给答案上的概率分布，不生成文本。jina-decision-v1 把 Gemma 4 26B-A4B 改造成这种模型，并放出权重（非商业许可）。

## 摘要与模型卡中的要点

- 用途：摘要举例，软件控制流里常需要封闭决策，例如工单分给哪个团队、智能体是否可以执行某个工具调用。
- 结构：基于 Gemma 4 26B-A4B（MoE，25.2B 总参、每 token 激活 3.8B）。答案标记来自单独的嵌入表，由一个 267 行的输出头根据提示末尾状态打分，因此不生成任何答案。训练上，在同一份通用与安全决策混合数据上做三个参数目标嵌套的低秩微调，再取平均。
- 评测：作者另组了一个安全基准，含 14 个任务，覆盖智能体护栏、策略与拒答、安全推理与分诊，来自 30 个开放许可的源仓库。摘要自报在该基准上得 82.3，比最好的外部系统高 7.9 分；在公开文本 Decision Index 0.3 上得 69.81，为所比较系统中最高。
- 模型卡：上下文 256K；本地运行需 Transformers ≥ 5.23 或 vLLM ≥ 0.29，并需加载仓库自带的自定义代码；普通的因果 generate 调用不能复现评测时的模型。另提供 Jina 托管 API。许可 CC BY-NC 4.0。

以上分数均为作者自报。

## 为何值得记

决策模型（只打分、不写回答）在 12-16 简报中以 Google 的 Gemini Decision 2 出现；jina-decision-v1 是同一形态的开放权重版本，可用于路由、工具调用放行、护栏等场景，但许可限非商业使用。参见 [2026-12-16 科研简报](../../briefs/daily/2026-12-16-research.md) 第 1 条。
