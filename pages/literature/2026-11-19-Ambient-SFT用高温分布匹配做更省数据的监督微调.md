# Ambient SFT：用高温分布匹配做更省数据的监督微调

- 论文：[Ambient LLMs: Data-Efficient Supervised Fine-tuning via Temperature Matching](https://arxiv.org/abs/2611.23229)（Giannis Daras、Marios Papachristou、Adam Klivans、Antonio Torralba、Constantinos Daskalakis），arXiv 周三（11-18）挂牌
- 本批打开了列表摘要，未见代码仓链接，未打开 PDF。
- Captured: 2026-11-19 每日科研简报
- Confidence: 「平均相对提升最高约 21%」来自摘要原句 “leading for up to 21% average relative improvement to standard SFT”。分任务明细与温度敏感性摘要未给全。

## 一句话

标准 SFT 往往只用比预训练小得多的数据集，容易过拟合并忘记数据分布的尾部。这篇用冻结的预训练模型当噪声教师，要求微调后的模型在**高温**下的条件分布仍与预训练模型对齐，从而用「不完美的预测」扩充微调信号。

## 方法与结果（摘要）

- 温度超参表示对预训练模型的信任程度：\(T \to \infty\) 退回普通 SFT，\(T=1\) 相当于知识蒸馏。
- 作者称该做法在领域适应、指令微调与推理上都优于标准 SFT，平均相对提升最高约 **21%**。

## 相关归档

- 本批日报：[research-daily-2026-11-19.md](../../briefs/daily/2026-11-19-research.md)
