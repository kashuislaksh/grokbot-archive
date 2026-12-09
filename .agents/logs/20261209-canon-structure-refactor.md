# 2026-12-09 Canon 结构重构

- Date: 2026-12-09（America/Los_Angeles 盒内本地日）
- Branch work: `refactor/canon-structure`；安全备份：`backup/pre-canon-refactor` @ `359a0b1`
- Motivation: 将平铺根目录与旧 `inbox/`/`sources/`/`quant/`/`transcripts/` 无损迁入 Canon（`briefs/` + `pages/` + `clippings/` + `assets/` + `.agents/`），便于团队共享与 Agent 定向检索。

## 迁移统计（存量 git mv）

| 去向 | 文件数 |
|------|--------|
| briefs/daily `*-feed.md` | 49 |
| briefs/daily `*-research.md` | 38 |
| briefs/weekly `*-quant.md` | 4 |
| pages/literature（原 quant/notes） | 101 |
| pages/literature（原根目录论文卡） | 50 |
| pages/agents | 250 |
| pages/ 根层专题 | 34 |
| clippings/ | 25 |
| assets/literature/ | 73 |
| .agents/logs/crawls/ | 50 |
| .agents/memory/box-restore-repos.md | 1 |
| **映射合计** | **675** |

另：根 `README.md` 重写；原 `quant/README.md` 拆为 `pages/quant-research-overview.md` + `.agents/memory/quant-weekly-scan-rules.md`。

根目录专题三路归类：`pages/literature` 50、`pages/agents` 250、`pages/` 根层不确定/综合 33（清单见迁移 scratch，未入库）。

## 链接与校验

- 相对 Markdown 链接按 old→new 映射重写；`python3 .agents/scripts/verify_links.py` 目标 `broken_links=0`。
- 抽检 5 篇历史简报/论文卡：去掉链接 target 后正文与重构前一致。

## 定时任务路径同步状态

本执行环境**不能**直接改写队友「情报官」名下的 Routine Prompt（`@dotey` 归档、每日科研简报、每周量化研究扫描等）。仓内已落地：

- 根 `AGENTS.md` / `README.md` 写入路径
- `.agents/memory/*` 规程
- `.agents/skills/*/SKILL.md` 脱敏技能

需人工/父代理把宿主平台定时任务指令替换为新路径（见交付回复中的可复制指令块）。容器恢复技能应对齐 `.agents/memory/box-restore-repos.md`（仓外 skill 文件由父代理更新）。

## 第二克隆

`/workspace/local-archive` 仍可能停在旧 HEAD，需自行 `git pull`；本重构只改 `/workspace/repos/local-archive`。
