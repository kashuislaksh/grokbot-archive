# AI 写代码太快，Git 扛不住：OpenAI Pando vs Anthropic Scion

- 中文长帖：[@dotey](https://x.com/dotey/status/2117484277277286623)（约 2026-11-03 13:09 北京时间 / 05:09 UTC）
- 引用：[@OpenAIDevs](https://x.com/OpenAIDevs/status/2117408792346509663)（2026-11-03 00:09 UTC）
- OpenAI 原文：[Scaling Git at OpenAI](https://openai.com/index/scaling-git-at-openai/)（2026-11-02）→ 全文 `clippings/2026-11-03-AI写代码太快，Git扛不住：OpenAI-Pando-vs-全文剪藏.article.md`
- Anthropic 原文：[Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control)（2026-10-13）→ 全文 `clippings/2026-11-03-AI写代码太快，Git扛不住：OpenAI-Pando-vs.article.md`
- Captured: 2026-11-03 17:00 SGT @dotey 批次

## 一句话
两家都撞上「agent 写代码太快 → 源码管理系统成瓶颈」：OpenAI 用 **Pando** 换 Git 服务器后端但保留 Git 协议/客户端；Anthropic 用 **Scion** 整套替换 Git（提交在服务器、配套审查/搜索/CI 自研）。两套都只内部用。

## 规模数字（原文）
| | OpenAI | Anthropic |
|---|---|---|
| 合入增速 | 以 2024Q1 为基准，2026Q3 主线提交约 **15×**，Q4 预计约 **25×** | 日合入：2026-05 ~**2500** → 2026-09 **>30000**（~**12×**/4 月） |
| 旧系统症状 | 拉/推变慢，合并失败，可靠性一度 **<90%** | 主线历史 ~**100GB**，压缩工作副本 >**25GB**；CI 日拉约 **2500 万**次；naive 全量 >**600PB**/日；最多几百台 Git 镜像 |
| 新系统结果 | 推送中位等待缩短近 **80%**；日分发近 **1PB**；单小时峰值 **57TB**；缓存命中 >99%；商用机可跑满 **10Gbps** | 服务器 CPU/内存约为原 Git 镜像的 **1/200**；CI/研究拉代码快约 **两个数量级**；仅 CI 省约 **25%** CPU |

## 解法对照
- **OpenAI / Pando**：工程师与 agent 仍敲 `git push/pull`；每分支独立协调（因果一致，非全仓瞬时一致）；复用 packfile + `packfile-uri`；推送时默认只对照 trunk 打包（中位包 <20KB）。
- **Anthropic / Scion**：changeset 在服务器生成，无 push；尽量少用分支；客户端按需取 content-addressed 对象；工作副本可选/稀疏/虚拟化；合并后、上线前测（不再全局合并锁）。
- **对外**：OpenAI 在研究如何把 Pando 能力给用户，并已向上游 Git 贡献若干修复；Anthropic 认为 Scion 难直接外用，只分享设计，期待 GitHub/GitLab/社区吸收，并预计 **6–12 个月**内同类问题更常见。

## 谁做出来的（agent 叙事）
- Pando：立项到上线 **10 周**；核心设计 1 人；代码主要由 Codex 驱动的 agent 写；2026-04 起生产流量；Rust；含 Lean/TLA+ 形式化与长时间红队。
- Scion：约 **7 人 / 5 个月**（同期 Antique 审查工具等）；Claude Mythos Preview 重写导入管线 → 内存 **1/20**、速度 **4×**；工程师价值在说「不」、把握约束与取舍。

## 为何值得记
把「agent 产能」从模型能力叙事推到**工程基础设施**瓶颈：源控、CI、审查都要为 always-online 的 agent/job 重设计。对用 GitHub/GitLab 的团队，OpenAI 路线（改 Git 后端/上游贡献）更近；Anthropic 路线是巨型 monorepo + 全栈替换的极端样本。

## 关键词
Pando, Scion, monorepo, agent-scale Git, Codex, Claude, packfile-uri, Antique
