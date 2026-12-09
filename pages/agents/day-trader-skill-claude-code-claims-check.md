# day-trader-skill：Claude Code 日间交易技能包（兼 HiSeven 推广帖说法核对）

- Source: [@hisevenih / HiSeven｜🕊️](https://x.com/hisevenih/status/2116720884329443617)（2026-11-01 02:36 UTC / 10:36 SGT），约 **9** 赞、**2** 收藏、**10** 回复、~914 浏览（抓取时）
- 账号自述：蓝鸟会成员；「专注 Web3、AI Agent 与自动化工作流」及加密相关推广（核对时约 2.97 万粉）
- Date: 2026-11-01（归档核对）
- Tags: Claude Code, Claude Skills, 日间交易, 量化, Yahoo Finance, SEC EDGAR, Alpaca, 营销话术核对
- 仓库：[Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill)
- 前作（投资组合向 v1）：[Jakeschincariol/trader-skill](https://github.com/Jakeschincariol/trader-skill)（核对时约 **1016**★）
- **非投资建议**：仓库 README 与本文均声明——这是读公开数据并做算术的软件，多数日间交易者会亏钱；勿把技能包输出当作买卖指令。

## 原帖全文（意见 / 营销话术，非已核实事实）

> 单日暴涨600+Star！拆解day-trader-skill：把11个专业量化交易技能装进Claude Code
>
> 给用 Claude Code 和 Cursor 做量化的朋友安利一个单日暴涨 600+ Star 的王炸技能包：day-trader-skill。
> 以往写交易脚本要自己封装指标和绘图，它直接把华尔街交易员的日常工具沉淀成了 11 个原子 Skill：
>
> 1️⃣ 实时盘口形态自动识别：输入指令即可让 Agent 自动扫描 K 线头肩顶、双底突破与动量背离，给出置信度打分；
> 2️⃣ 突发快讯秒级情绪映射：接入 SEC 与财经快讯流，遇到突发财报或美联储决议，秒级提炼核心利好利空关键数字；
> 3️⃣ 千次毫秒级交易复盘回放（Trade Replay）：在投入真金白银前，支持在终端一键重放历史真实盘口，复盘 1000 次该策略的胜率与最大回撤。
>
> 把专家的工作流写成 Skill，才是提效的终极解法。 #ClaudeCode #量化工具
>
> 素材来源：https://github.com/Jakeschincariol/day-trader-skill

文风偏模板化安利（「王炸」「原子 Skill」「终极解法」），与仓库作者 README 的克制语气不一致；下列核对以 **GitHub API + 克隆后的代码/README** 为准。

## 核实：仓库本身是什么（2026-11-01 GitHub API + 本地克隆）

| 项 | 值 |
|---|---|
| 全名 | `Jakeschincariol/day-trader-skill` |
| Stars / Forks | **4004** / **941**（API 抓取时） |
| License | **MIT**（根目录 `LICENSE`，Copyright 2026 Jake Schincariol） |
| 创建 / 唯一 push | **2026-10-20T14:17:54Z** 创建；单笔 commit `3d0f4ef`（同日 14:17:50Z） |
| Commit 信息 | “The Trader skill v2: 11 day-trading skills”；`Co-Authored-By: Claude Opus 5.5` |
| 作者 | [Jakeschincariol](https://github.com/Jakeschincariol)（Jake Schincariol；站点 [opusjake.ai](https://opusjake.ai)；核对时约 22 public repos、2861 followers） |
| Topics | `backtesting`, `claude`, `claude-skills`, `day-trading`, `stock-market` |
| 结构 | **11** 个 `trader-*/` 目录（各含 `SKILL.md` + 标准库 Python）；`.claude-plugin/`（`plugin.json` v2.0.0 + marketplace）；`tests/` + fixtures；**无** `curl\|bash` 安装脚本、**无** pip/npm 依赖声明 |

README 口径（与帖子不同）：免费、MIT、无需注册；数据来自 **Yahoo Finance 图、Nasdaq Trader 代码表、SEC EDGAR、众议院 Clerk**；默认 **纸交易**；**没有用户说 yes 就不会下单**；并写明 Yahoo 非官方 API、可滞后/限流，以及 Time Machine **是模拟不是预测**。

### 十一个 Skill（与 README 表一致）

| 命令 | 角色 | 实际能力（据 README / 代码） |
|---|---|---|
| `/trader-scanner` | Chart Scanner | 全市场日线 setup + 开盘区间突破（ORB，5 分钟 K） |
| `/trader-news` | News Monitor | Yahoo 头条 RSS + SEC 8-K Atom；关键词打标 |
| `/trader-entry` | Entry Timer | 按 setup 逐 bar 判断 waiting / triggered / expired |
| `/trader-exit` | Exit Planner | 入场前写 stop / target / flat-by |
| `/trader-timemachine` | Time Machine | 默认 **10,000** 次蒙特卡洛重放 + 历史同 setup 复跑 |
| `/trader-risk` | Risk Manager | 对照限额 PASS/BLOCK |
| `/trader-budget` | Budget Manager | 按预算与每笔最大亏损算仓位 → `orders.json`（Alpaca 形状，不下单） |
| `/trader-broker` | Order Executor | 展示票据；需 risk PASS + 用户显式 yes + Claude「Allow once」；默认纸账户 Alpaca MCP |
| `/trader-alerts` | Price Alerts | 止损/止盈/收盘前平仓提醒 |
| `/trader-analyst` | Earnings Analyst | SEC XBRL companyfacts / submissions |
| `/trader-pelosi` | Pelosi Tracker | 众议院 STOCK Act PTR 公开披露（可选 `pdftotext`） |

数据流示例（README）：`scanner → news → entry → exit → timemachine → budget → risk → broker`。

## Star 增长：「单日 600+」能否成立？

GitHub **stargazers 列表 API** 对本仓库返回 404/需更高权限，无法用 `starred_at` 自证。第三方快照（二次来源，非 GitHub 官方）：

- [GitNova](https://gitnova.dev/en/r/Jakeschincariol/day-trader-skill.md)（约 2026-11-01 03:39 UTC）：总计约 **4003**★；近 13 日日增（UTC，最旧→最新，最后一天为当日部分）：**70, 201, 366, 258, 302, 560, 371, 271, 321, 615, 375, 294, 32**。其中有一天 **+615**，故「单日暴涨 600+」**数量级可成立**。
- [GitDiscover](https://gitdiscover.org/repositories/Jakeschincariol/day-trader-skill)：10-23→11-01 从 787→3970 量级持续爬升。
- [Trendar](https://trendar.org/repo/Jakeschincariol/day-trader-skill)、[OSS Radar](https://ossradar.net/repo/Jakeschincariol/day-trader-skill)：近一周数千星增量，与「约两周从 0 到 ~4k」一致。

**口径修正**：仓库已创建约 **12 天**，不是「刚冒头只有 600 星」；当前总量约 **4k**。帖子用「单日 600+」当标题钩子，省略了持续两周的热度。GitNova 标注 star growth looks organic（启发式，非逐个审查）。

## 说法对照表

| 帖子说法 | 判定 | 依据 |
|---|---|---|
| 仓库存在且可装进 Claude Code / Skills | **属实** | 11 个 `SKILL.md`；`/plugin marketplace add` + `cp -r trader-* ~/.claude/skills/` |
| 「11 个」Skill | **属实** | 上表 11 目录；与 README「The eleven」一致 |
| 「单日暴涨 600+ Star」 | **部分属实** | 第三方日增峰值约 **+615**；但总星约 **4004**，热度已持续约两周，非仅一日新闻 |
| 「华尔街交易员日常工具」 | **营销夸张** | 作者自述为 Claude skills + 免费公开数据脚本；非券商/交易台官方工具 |
| 头肩顶、双底突破、动量背离 + **置信度打分** | **不属实** | `trader-scanner` 的 `SETUPS` 仅有：`breakout_20d`、`bull_flag`、`reclaim_ma20`、`oversold`、`oversold_bounce`，另加 **ORB**。全库无 `confidence` / 头肩 / 双底 / divergence 实现 |
| 「实时盘口」形态扫描 | **夸大** | Yahoo **1m/5m K 线**与日线 spark，非整手 tick 盘口；README 自承非逐笔 |
| 接入 SEC + 财经快讯；财报/美联储「秒级情绪映射」 | **部分属实 / 话术夸大** | `news.py` 确拉 Yahoo RSS + SEC 8-K Atom，并对 Fed/FOMC/earnings 等做 **正则关键词标签**；**不是**情感模型，也不是推送式「秒级情绪」；SEC 调用需自报 `sec_user_agent` |
| 「千次毫秒级」Trade Replay；重放「历史真实盘口」；胜率与**最大回撤** | **不属实 / 严重误读** | 默认 **`replays=10000`**（可调），算法是用近约 **60 个交易日**的 **5 分钟 K** 做 **蒙特卡洛路径重采样**，外加历史同 setup 复跑；**不是**毫秒级真实盘口回放。代码/文档强调胜率类占比（target first / stop first / neither）；**未**实现帖子所称的「最大回撤」指标输出 |
| 装上就会自动真钱交易 | **不属实（设计上反对）** | 仅 `trader-broker` 可导向下单；需 risk PASS + 聊天显式 yes + Claude Allow once；默认 `paper: true`；`ticket.py` **不**直连券商 |

## 安全与风险（安装前）

- **未见**：硬编码 API Key、助记词/钱包、`curl … | bash`、混淆脚本、自动无确认实盘下单路径。
- **有意设计的券商路径**：文档引导配置 **Alpaca MCP**（`ALPACA_API_KEY` / `SECRET` 放在本地 config/环境变量，勿贴进聊天）；若用户把工具设成 Always allow 并填入**实盘**密钥，仍可能造成真实下单——风险在用户配置，不在仓库偷偷下单。
- **`trader-pelosi`**：`subprocess` 仅用于可选调用本机 `pdftotext`（poppler）解析 PDF。
- **Issues**：抽样标题大量无内容（如重复 “Trade”“Nifty”“ravi”），信号质量杂，不像严肃量化社区 issue 区。
- **再次强调**：非投资建议；模拟赔率 ≠ 未来收益。

## 为何值得记

- 真实存在、代码量不小（各 skill 数万字符级 Python + 离线 unittest fixtures）的 **Claude Code 日间交易 skill 包**，两周内冲到约 **4k★**，值得作为「Agent + 交易工作流」样本入库。
- 推广帖把 README 里较克制的 ORB/旗形/RSI、关键词新闻、蒙特卡洛 Time Machine，改写成头肩/双底/置信度、秒级情绪、毫秒真实盘口——典型 **AI 安利扩写**；归档时必须把博主意见与代码事实拆开。
- 若试用：先跑 `tests` 与纸账户；不要把券商工具设为 Always allow；SEC 工具填真实联系邮箱作 User-Agent。

## 主要阅读链接

- 原帖：https://x.com/hisevenih/status/2116720884329443617
- 仓库：https://github.com/Jakeschincariol/day-trader-skill
- README（raw）：https://raw.githubusercontent.com/Jakeschincariol/day-trader-skill/main/README.md
- 前作 trader-skill：https://github.com/Jakeschincariol/trader-skill
- Alpaca MCP（文档指向）：https://github.com/alpacahq/alpaca-mcp-server
- Star 日增二次来源：https://gitnova.dev/en/r/Jakeschincariol/day-trader-skill.md 、https://gitdiscover.org/repositories/Jakeschincariol/day-trader-skill
