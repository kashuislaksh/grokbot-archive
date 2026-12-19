# LazySweep（Mark Now, Sweep Later）：前缀缓存下 Agent 上下文清理的最优调度，避免激进清理 1.6–2.3 倍成本暴涨

- Source: arXiv [2612.28038](https://arxiv.org/abs/2612.28038)（Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents；作者 Haoxuan Jia, Yingguang Yang, Yang Liu, Shang Luo, Chenhao Wu, Yangming Li, Yancheng Chen, Kefu Xu, Congjing Ran, Hao Peng, Philip S. Yu, Bin Chong；43 页，5 图，32 表）。列于 arXiv **Friday, 18 December 2026** 场 cs.CL / cs.AI / cs.DS / cs.LG；提交日期 2026-12-17。
- Captured: 2026-12-19 每日科研简报
- Evidence: abstract-only（仅读列表、摘要页与提交信息，未通读 PDF 全文）

## 一句话

Agent 框架清理历史工具输出虽能缩短上下文，却会破坏 KV 前缀缓存导致后续全部重算；本文把「标记死 token」与「何时清理」解耦为动态价格租买问题，提出 LazySweep，在 7,215 条真实会话上距事后最优解不超过 6.8%。

## 摘要中的要点（作者自报）

- **核心矛盾**：前缀缓存下命中 token 比重新计算便宜 **10–50×**，但每编辑一次历史上下文都会让编辑点之后的所有内容失效重算。此前文献结论冲突（激进掩码有时省一半费用、有时反而更贵），且缺乏与事后最优调度（offline optimum）的真实会话对比。
- **算法设计（LazySweep）**：参考 CADOC 分离「标记（Mark，哪些旧结果已死）」与「清理（Sweep，何时真正删掉）」。死 token 每次调用付 cache-read「租金」，清理则一次性付保留内容的重算「买断价」。LazySweep 在累计租金达到当前重算价格时才触发清理；全量清理下具有 $2(1+\eta)$-竞争比（$\eta$ 为周期内价格增幅），稳态下仅损失二阶项。
- **离线与在线实测**：
  - 在 **7,215 条**真实会话与 7 种价格比下，LazySweep 始终落在事后最优成本的 **6.8%** 以内；相比之下，针对每种价格比单独调优的固定周期调度偏离最高达 **13.5%**，CADOC 规则在结果乱序失效时多花 **19.4%**。
  - 在 **SWE-bench Verified** 的 5 组预注册在线实测中，LazySweep 的问题解决率与激进掩码（eager masking）及仅溢出清理（overflow-only）持平（差距 ≤ **2 分**），而激进掩码的输入 token 费用高出 **1.6–2.3×**。

## 为何值得记

直接戳中编码 Agent Harness 最常见的隐性账单陷阱：随意裁剪中间工具输出反而把 Prompt Caching 打碎导致账单翻倍。LazySweep 给出了有理论保证且几乎零调参的通用触发规则。
