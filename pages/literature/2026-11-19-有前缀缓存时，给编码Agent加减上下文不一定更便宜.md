# 有前缀缓存时，给编码 Agent 加减上下文不一定更便宜

- 论文：[Context Has a Price: Adding and Removing Context for LLM Coding Agents under Prefix Caching](https://arxiv.org/abs/2611.22238)（Zerui Yang、Miaomiao Dong、Quan Xue、Chaorui Zhang、Xuanyu Zheng 等），arXiv 周三（11-18）挂牌
- 本批打开了列表摘要，未见摘要中的代码仓链接，未打开 PDF。
- Captured: 2026-11-19 每日科研简报
- Confidence: 18–34%、33–42%、19–36%、38–116% 等区间已与摘要核对。分数据集、分模型的明细摘要未给全。

## 一句话

编码 Agent 会反复把对话历史发给模型。多塞有用代码、或删掉旧的工具输出，直观上像是在省钱，但在前缀缓存把缓存输入标成未缓存价的十分之一时，同样的策略可能让账单更贵，也不一定提高解题率。

## 主要结果

研究把问题当成测量问题：在 SWE-bench Verified、SWE-bench 与 Loc-Bench 上对开源模型做了超过 **2 万** 次运行，并分别统计未缓存输入、缓存输入和输出 token。

- 主实验（evidence-package）里，检索到的代码让读文件和搜索命令减少 **18–34%**，但在缓存输入价格为未缓存十分之一时，费用上升 **33–42%**，且没有可测的解题率提升。
- 删除旧观察的效果取决于有没有缓存折扣：没有折扣时可省 **19–36%**；有十分之一折扣时，同一做法反而使费用增加 **38–116%**。
- 更短的提示并不保证更便宜的运行，因为 Agent 可能改用更多步。
- 并发实验还可能共享缓存前缀，从而扭曲费用对比。

作者的建议是：评估上下文管理方法时，应同时看 token 价格和 Agent 随后改变的行为，而不是只看提示变短了没有。

## 相关归档

- 本批日报：[research-daily-2026-11-19.md](../../briefs/daily/2026-11-19-research.md)
