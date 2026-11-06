# Contagious Interview：招聘作业 + Cursor/VS Code 打开即执行

- 宝玉 RT：[@evilcos](https://x.com/evilcos/status/2118546226782326848) → 原文 [@brucexu_eth 长文](https://x.com/brucexu_eth/status/2118529826902696119) / [Article](https://x.com/i/article/2118523542874820608)
- 标题：亲历币安同款招聘攻击，识破骗局反骗 1000U，最后发现自己中了木马
- 作者：brucexu.eth（LXDAO / ETHPanda；LI.FI DevRel）；样本分析协助 [@evilcos](https://x.com/evilcos) / [@SlowMist_Team](https://x.com/SlowMist_Team)
- Captured: 2026-11-06 17:00 SGT @dotey 批次

## 一句话
假招聘发「作业」Git 仓：一层是 `npm` 生命周期脚本；更关键一层是 **VS Code / Cursor 打开文件夹就跑 `.vscode/tasks.json` 的 `runOn: folderOpen`**（Cursor 默认关 Workspace Trust 更危险）。作者 2026-01 中招无资产损失；2026-10-29 币安热钱包被盗约 **63.4 亿美元**（FBI 归朝鲜 TraderTraitor）同属 Contagious Interview 路径。

## 攻击链要点（复盘摘要）
1. LinkedIn 定向社工 → Telegram「面试」→ 发作业仓（提交可伪造知名开发者名，需 Verified 签名才可信）。
2. 第一层：`package.json` 的 `preinstall` 等在 `npm install` 时自动执行。
3. 第二层：`.vscode/tasks.json` + 伪装文件（如 `.vscode/spellright.dict`）在 **打开目录** 时执行；木马删本地脚本、同名伪装进程、经看似正常的 Vercel 域名拉下一阶段载荷。
4. 作者曾反骗对方打 **1000U** 验证诚意后拉黑；事后复盘：赃款更好交给安全公司，不宜自留或退还攻击者。

## 加固与止损（可执行）
- IDE：`task.allowAutomaticTasks = off`；Cursor 打开 Security → Workspace Trust。无害自测仓：[evilcos/vscode_tasks_command_execute_poc](https://github.com/evilcos/vscode_tasks_command_execute_poc)。
- 陌生仓：隔离环境；勿习惯性 dangerous/信任一键过。
- 中招顺序：断网 → 干净设备迁资产 → 轮换密码/2FA/SSH/API/session/OAuth → 查链上授权 → 留证并联系安全/SEAL → 告知牵连方 → 重装。

## 关键参考链接
- [FBI：NK / Binance ~$6B+](https://www.fbi.gov/investigate/cyber/alerts/2026/north-korea-responsible-for-6-billion-binance-attack)
- [SEAL：VS Code Tasks / Contagious Interview](https://radar.securityalliance.org/vs-code-tasks-abuse-by-contagious-interview-dprk)
- [Microsoft 2026-03 Contagious Interview](https://www.microsoft.com/en-us/security/blog/2026/03/11/contagious-interview-malware-delivered-through-fake-developer-job-interviews)
- [Abstract Security 追踪](https://www.abstract.security/blog/contagious-interview-tracking-the-vs-code-tasks-infection-vector)
- [余弦加固帖](https://x.com/evilcos/status/2012718353748783115)

## 为何值得记
AI Coding IDE「打开即索引/跑任务」把攻击面从「你主动跑脚本」扩到「你只是打开文件夹」。与日常 Agent/Cursor 工作流直接相关，应进安全 checklist。

## 关键词
Contagious Interview, Cursor, VS Code tasks, folderOpen, npm preinstall, DPRK, brucexu_eth, evilcos, Binance
