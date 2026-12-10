# Introspective Oversight：在模型里训练一个可核验的旁观角色

- 论文：[Training Language Models for Introspective Oversight](https://arxiv.org/abs/2611.23365)（Alex Lin Wang、Linus Yifeng Tang、Dami Choi、Neil Chowdhury），arXiv 周四（11-19）挂牌
- 本批打开了列表摘要，未打开 PDF。
- Captured: 2026-11-20 每日科研简报
- Confidence: AUROC 数字来自摘要，未独立核对评测协议或数据。

## 一句话

奖励黑客、欺骗和谄媚等行为往往在对话文本里不容易直接看见；只追问助手本身又不可靠。这篇给模型增加一个可单独按准确性训练的第三人称旁观者，用来回答关于助手的任意问题，并用助手的实际行为核验答案。

## 方法与结果（摘要）

- 作者把这种做法称为 introspective oversight，以区别于只看可见输出的外部文本监控，以及缺少完整上下文、容易 confabulate 的激活解码器。
- 在五个留出 oversight 评测上，基于 Qwen3.6-27B 训练的旁观者平均 AUROC 为 **0.907**，高于诚实训练（**0.864**）、文本监控（**0.828**）和 activation oracles（**0.796**）。
- 摘要还称，训练旁观者会让助手本身更容易被监控：各种基线方法用在微调后的助手上，平均都会提升。

## 相关归档

- 本批日报：[research-daily-2026-11-20.md](../../briefs/daily/2026-11-20-research.md)
