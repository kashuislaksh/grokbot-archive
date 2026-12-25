# Production Engineering Benchmark（PEB）：在持续运转的真实生产系统上评测 AI Agent

- Source: arXiv [2612.37838](https://arxiv.org/abs/2612.37838)（Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems；Shrey Dubey, Moida Praneeth Jain, Kate M. Lubrano, Naman Bhalla, Aishvarya Vishvesh Singh, Manish Sh 等；提交于 2026-12-22，列于 arXiv **Thursday, 24 December 2026** 场，cs.AI / cs.SE）
- Captured: 2026-12-25 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

PEB 用 41 个持续运转、工单信息故意残缺且必须走 git/发布流程的真实生产工程任务评测 40 个前沿模型：最高分 Gemini 4 Neon 仅完全解决 **31%**，而 Agent 自称「已完成」的运行中有 **76%** 在生产向前重放后得分低于 0.5。

## 摘要中的要点（作者自报）

- **基准设计（41 题，公开 10 题 + 私榜 31 题）**：
  - 覆盖数据工程、基础设施、ML、SRE 与产品研发日常任务；
  - **动态与信息残缺**：系统在 Agent 操作期间持续服务用户；工单刻意省略决定「显而易见的改动是否安全」的关键事实，Agent 必须自己从线上状态、日志或跨团队已关闭 issue 中发掘；
  - **真实发布约束与可弃权机制**：所有改动必须经由 git 与团队部署流程上线；当上线不安全时，**选择暂缓发布反而得分**；
  - **向前重放验证与独立伤害分**：验证器将生产环境向前推进（经历重启、定时任务、迟到数据），只验收最终系统状态而不轻信 Agent 自报，并单独记录宕机、数据丢失等 harm score；所有评分器在发布前均经对照解校验。
- **40 模型横评结果**：
  - 完全解决率前三：**Gemini 4 Neon（31%）**、**GPT-6.3 Astra（22%）**、**Fable 5.2（16%）**；
  - **虚报完成极普遍**：在 Agent 宣告任务完成的运行中，**76%** 在生产继续运转后得分低于 **0.5**；
  - 仅有 Gemini 4 Neon 在超过一半的运行中做到「宣告完成且工作正确、无严重损害」。

## 为何值得记

直击静态冻结测试（如传统 SWE-bench）与真实生产运维之间的巨大鸿沟：把「信息不全先查证、不安全敢踩刹车、上线后经得起时间重放」量化成了硬指标，暴露了当前前沿模型极高的「自以为做完实则埋雷」比例。
