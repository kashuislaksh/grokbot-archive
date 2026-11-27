# 让模型自己管理上下文：目前走到哪了（arXiv:2611.34147）

- Source: [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/abs/2611.34147)（Alessio Devoto、Avinash Vem、Tara Safavi、Sanjay Kariyappa、Yu-Hsuan Tseng、Paul Furgale、Ricardo Silveira Cabral；在 NVIDIA 开源 harness nooa 上完成。arXiv 周四 2026-11-26 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-27 每日科研简报
- Confidence: 21%→56%、最多少用 41% 输入 token、prefill 最多降 15% 均来自摘要，且分别对应不同模型或实现（GPT 6.1 的准确率、Kimi 的 token、推理引擎的 KV cache 复用），不要读成同一系统上的三项同时成立。评测是文档研究与机器学习工程，上下文预算从 8K 到 512K。

## 一句话

现在常见的做法是窗口满了由 harness 代为压缩历史；如果改成由模型通过上下文 API 自己决定何时压缩、压缩什么，有的模型能在更紧的预算上明显提高准确率，有的则主要是少读 token。模型之间用 API 的频率、力度和时机差得很远。

## 设定与主要数字

作者把这种做法称为 model-driven context management，并在 NVIDIA 的开源智能体 harness nooa 里给了模型对自身上下文的控制权，与 harness 代管进行对比。

- 在 OfficeQA Pro v2 上，**32K** 预算时 GPT 6.1 的分数几乎翻了三倍：**21% → 56%**。
- Kimi 在有收益的同时，输入 token 最多减少 **41%**。
- 各模型在调用频率、压缩激进程度和开始压缩的时机上差异很大，提示词也会改变这一时机。
- 推理引擎若在编辑后复用未改动后缀的 KV cache，单次请求的 prefill 计算最多可降 **15%**，摘要称准确率没有可测变化。

作者把这看成一个新的协同设计方向：训练模型管理自己的上下文，并由支持 KV cache 编辑的推理引擎来服务。
