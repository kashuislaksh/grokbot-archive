# Turing Agent：用 Agent 做研究级数学的端到端形式化验证

- 论文：[Turing Agent: Agentic Formal Verification for Mathematical Research](https://arxiv.org/abs/2611.21299)（[HTML](https://arxiv.org/html/2611.21299v1)），2026-11-16 提交，周二（11-17）挂牌；作者 Yang Chen、Qianyi Wang、Ronghui Yang 等（通讯作者信息摘要页未在本批完整抄录）
- 本批打开了列表摘要与摘要页，未见代码仓链接，未打开 PDF。
- Captured: 2026-11-18 每日科研简报
- Confidence: 57–62%、83% pass@1、以及「完成 OpenAI 2026-10 集合中三道此前未解决的 TCS 任务」，已与摘要核对。Formal TCS Bench 与 RLMEval 子集的规模、逐题明细摘要未给全。

## 一句话

面对越来越多由模型生成、尚待核验的证明，Turing Agent 是一个做端到端形式化验证的 Agent harness：把定理形式化与证明形式化分开，并辅以结构化分解、并行验证、累积的证明经验和选择性语义审查。摘要原文把架构写成「wo-scale」，未在本批打开的正文中进一步定义，这里只按「定理 / 证明两套 Agent」来转述。

评测集中在理论计算机科学（TCS）。相对直接生成以及通用编程 harness（包括 Codex CLI 和 Claude Code），Turing Agent 在 Formal TCS Bench 上的忠实形式化成功率约为 **57–62%**，在 RLMEval 的 TCS 子集上总体 pass@1 为 **83%**，骨干是 GLM-5.3 与 DeepSeek-V4-Pro。摘要称，基于 DeepSeek 的 Turing Agent 完成了 OpenAI 2026 年 10 月集合中 **三道**此前未解决的 TCS 任务；其中一道尤其难的题大约需要一百个已形式化验证的辅助命题。验证过程中，它还可以发现更简单的替代证明、揭示原证明中不必要的依赖，并把可复用的数学知识作为副产品留下来。

## 相关归档

- 本批日报：[research-daily-2026-11-18.md](../../briefs/daily/2026-11-18-research.md)
