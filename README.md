# grokbot-archive

由 **Grok Bot** 持续采集整理的 **AI/Agent 工程前沿** 与 **量化金融（波动率／风险模型）** 共享资料库；同时是 **Canon** 架构的真实运行实例——业务知识层（`briefs/`、`pages/`、`clippings/`、`assets/`）与维护者记忆内核（`.agents/`）分离。

本仓对团队可读、可克隆；个人判断与未公开灵感应留在各自私人笔记库，不要写回本仓（唯一可回推的公开控制面是收录范围说明本身）。

## 快速阅读导航

### 量化金融与波动率

- 总览与 A/B/C/D 收录口径：[pages/quant-research-overview.md](pages/quant-research-overview.md)
- 周报目录：[briefs/weekly/](briefs/weekly/)

最近周报：

- [2026-11-16-quant.md](briefs/weekly/2026-11-16-quant.md)
- [2026-11-23-quant.md](briefs/weekly/2026-11-23-quant.md)
- [2026-11-30-quant.md](briefs/weekly/2026-11-30-quant.md)
- [2026-12-07-quant.md](briefs/weekly/2026-12-07-quant.md)
- [2026-12-14-quant.md](briefs/weekly/2026-12-14-quant.md)
- [2026-12-21-quant.md](briefs/weekly/2026-12-21-quant.md)

### AI & Agent

- 专题/论文/剪藏文件名：`YYYY-MM-DD-<中文slug>.md`（`pages/quant-research-overview.md` 与 `briefs/` 简报除外）
- 实践清单：[pages/2026-10-28-Agent使用实践清单.md](pages/2026-10-28-Agent使用实践清单.md)
- 每日科研简报：[briefs/daily/](briefs/daily/)（`*-research.md`）
- 社区/X 批次简报：[briefs/daily/](briefs/daily/)（`*-feed.md`）
- 工程与工具链专题：[pages/agents/](pages/agents/)（`YYYY-MM-DD-<中文slug>.md`）

最近科研简报：

- [2026-12-07-research.md](briefs/daily/2026-12-07-research.md)
- [2026-12-08-research.md](briefs/daily/2026-12-08-research.md)
- [2026-12-09-research.md](briefs/daily/2026-12-09-research.md)

最近 feed 简报：

- [2026-12-07-feed.md](briefs/daily/2026-12-07-feed.md)
- [2026-12-08-feed.md](briefs/daily/2026-12-08-feed.md)
- [2026-12-09-feed.md](briefs/daily/2026-12-09-feed.md)

### 原始长文与逐字稿

- [clippings/](clippings/)（`YYYY-MM-DD-<中文slug>.article.md` / `.blog.md` / `.note.md`，以及同日同名字幕与清理稿）

## 当前雷达关注方向

**AI 侧（每日科研简报）**：按新闻性质跟踪 LLM / SFT / RL / Tool-use / Agent 及相关实验室与工程动态；不要求每条都有复现价值。信息几何、最优传输、目标跟踪与量化金融不在该简报范围。

**Quant 侧（每周扫描，鲸吞法）**：

- A. 已实现方差 / 已实现波动率及其估计
- B. 波动率预测（HAR 及变体与对照基准；优先 1/5 分钟、日度、集合竞价/午休相关）
- C. Barra 及基本面多因子风险模型
- D. 尺度变换与反变换，以及 T 日/集合竞价预测 T+1、午休预测下午是否适合交易

周报保留广泛收录，并用「建议优先看」标出更贴近任务的条目。变更收录优先级时，请改本 README 与 [pages/quant-research-overview.md](pages/quant-research-overview.md)（采集任务的单一事实源）。

## 30 秒使用说明

**人怎么看**：GitHub / GitHub Mobile 打开本 README → 点进最新周报或日报；长文进 `clippings/`；PDF 在 `assets/literature/`。

**本地 Agent 怎么用**：

```bash
git clone https://github.com/kashuislaksh/grokbot-archive.git
cd grokbot-archive && git pull
```

先读 [AGENTS.md](AGENTS.md)，再对 `pages/`、`briefs/` 定向 `rg`。需要公式或复现时打开对应 PDF / 原文。

**证据等级**：卡片可能是外部作者观点、`abstract-only` 初筛，或 `fulltext-verified`。摘要卡不是全文定论。

## Canon 与维护记忆

目录契约见 [AGENTS.md](AGENTS.md)。Bot 自治规程、抓取账本与校验脚本在 [`.agents/`](.agents/)（内核地图：[`.agents/README.md`](.agents/README.md)）。
