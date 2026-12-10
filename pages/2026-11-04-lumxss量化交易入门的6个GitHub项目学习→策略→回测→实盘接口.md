# lumxss：量化交易入门的 6 个 GitHub 项目（学习 → 策略 → 回测 → 实盘接口）

- 原文：[@bkdgiffug / lumxss](https://x.com/bkdgiffug/status/2117430560532689250)（2026-11-03 09:36 北京时间）
- 账号自述：web3 撸毛、日常分享、Cryptox AI / AI 工具；核对时约 3.4 万粉
- 热度（2026-11-04 04:35 北京时间读取）：约 1.5 万浏览、334 赞、356 收藏、68 转发、4 回复、2 引用
- 配图：awesome-quant 中文 README 目录截图（「超棒的量化分析师」分类 TOC）
- 性质：资源清单安利帖；仓库星数/维护状态未在本笔记中独立核实
- **非投资建议**：帖文与本文均不构成交易建议；作者收尾也强调别把「会写代码」和「能赚钱」混为一谈

## 核心观点
卡住量化入门的往往不是「策略本身」，而是工具链散落：数据、学习材料、示例策略、回测引擎、交易所接口各找各的。作者用 6 个开源项目串一条路径——先学别人的做法，再写策略，最后用回测验证。

## 六个项目（按作者编号）

| # | 项目 | 作者简述 | 链接 |
|---|---|---|---|
| 1 | **awesome-quant** | 量化工具总入口：数据、回测、风控、交易库分类汇总 | [wilsonfreitas/awesome-quant](https://github.com/wilsonfreitas/awesome-quant) |
| 2 | **machine-learning-for-trading** | 机器学习量化经典教材，27 章配套 Notebook，从数据推到策略 | [stefan-jansen/machine-learning-for-trading](https://github.com/stefan-jansen/machine-learning-for-trading) |
| 3 | **quant-trading** | 现成策略参考：配对交易、统计套利、MACD、布林带等 | [je-suis-tm/quant-trading](https://github.com/je-suis-tm/quant-trading) |
| 4 | **backtrader** | Python 老牌回测框架；策略先用历史数据跑，别急着真金白银 | [mementum/backtrader](https://github.com/mementum/backtrader) |
| 5 | **zipline** | Quantopian 当年那套回测引擎；适合研究事件驱动回测 | [quantopian/zipline](https://github.com/quantopian/zipline) |
| 6 | **ccxt** | 加密货币量化常用库；一套 API 对接多家交易所 | [ccxt/ccxt](https://github.com/ccxt/ccxt) |

## 作者收尾（原意）
先把别人的做法学明白 → 再动手写策略 → 最后用回测验证。别把「会写代码」和「能赚钱」混为一谈。

## 对用户的启发
- 与已归档的 [day-trader-skill](agents/2026-11-01-day-trader-skill-Claude-Code日间交易技能包.md)（Claude Code 日间交易技能包）可互补：那边偏「Agent/Skill 封装盘口与复盘」，这边偏「传统 Python 量化开源栈」；若要做量化相关 Agent/Skill，可把本清单当依赖与学习路径参考，而不是直接当交易信号源。
- 落地顺序可按帖文链路：awesome-quant 摸地图 → ML-for-trading / quant-trading 学与抄 → backtrader 或 zipline 回测 → 加密侧再碰 ccxt；任何实盘前先过回测与风控。
- 归档时未打开各仓库页：后续若深挖某个库（维护活跃度、Python 版本、与 day-trader-skill 的重叠），可单独补笔记并改 sources 的 disposition。

## 相关笔记
- [2026-11-01-day-trader-skill-Claude-Code日间交易技能包.md](agents/2026-11-01-day-trader-skill-Claude-Code日间交易技能包.md) — Claude Code 日间交易技能包（兼推广帖核对）
