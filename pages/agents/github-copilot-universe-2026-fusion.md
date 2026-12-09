# GitHub Universe 2026：Copilot Fusion 自动挑模型、代码审查 Max 档

- Source: [@dotey](https://x.com/dotey) ([status/2115512767394275550](https://x.com/dotey/status/2115512767394275550))；上游 [@satyanadella](https://x.com/satyanadella/status/2115490856685990244)，2026-10-28
- 相关回复：[@ak12kpoot](https://x.com/ak12kpoot/status/2115523607162126557) 建议用 `.github/copilot-instructions.md` 压审查噪音，宝玉回「去试试」（[status/2115525305222013020](https://x.com/dotey/status/2115525305222013020)）

## 宝玉观点

「Copilot」概念已过时，大家要的是自动驾驶不是副驾驶；Copilot 日常代码审查有价值的不多，Office Copilot 连定时任务都加不了，整体比 Claude Code / Codex 差一个量级，即使能用 Opus 5.5。

## 更新内容

- 计费：AI 点数，1 点 = 1 美分；Pro（$10/月）每月 1500 点。
- **Fusion**（正式上线，VS Code / JetBrains / CLI / 桌面版）：简单活一个模型；难一点先便宜模型草稿、不过关换强模型；最难的一个写、多个挑错。全套餐含免费版有基础档，High/Max 档需 Pro+（$39/月）以上；按所用模型原价扣点，11-30 前付费用户七折。GitHub 自称 Fusion Max 在 AA 编程评测只比 Claude Code + Opus 5.5 Max 低 2 分、成本约一半。
- **代码审查 Max 档**（公测，Pro 以上）：多家模型各审一遍再汇总去误报；平均约 $10/次、最多 $25（快速档约 $0.25）。Pro 一次 Max 就用掉约三分之二月额度。
- Copilot 可正式「批准」PR、计入审批人数（默认关）；PR 页「Watch and fix」：CI 失败或冲突时云端自修（付费）。
- Enterprise 可按用量付费不买座位（找销售）；桌面版「项目」功能公测：一个目标跨多仓库派多个 agent。

## 实用技巧

审查太吵：在仓库放 `.github/copilot-instructions.md` 写死只报什么，例如 "Only comment on bugs, security issues and missing tests. Skip style and naming."；读的是 PR head 分支上的文件，同一 PR 内即可边改边试。

## 关键词

GitHub Copilot, Fusion, Universe 2026, code review Max, Watch and fix, copilot-instructions.md
