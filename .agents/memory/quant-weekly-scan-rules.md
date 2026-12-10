# 每周量化研究扫描：执行规程

本文件面向维护者 Bot。读者向主题范围见 [`pages/quant-research-overview.md`](../../pages/quant-research-overview.md)。下列口径提炼自既有周报运行记录与原 `quant/` 约定，不含凭据。

## 写入路径（Canon）

- 周报：`briefs/weekly/YYYY-MM-DD-quant.md`（日期为该周北京时间周一批次日）
- 单篇论文卡：`pages/literature/YYYY-MM-DD-<中文slug>.md`
- 开放获取 PDF：`assets/literature/<id>-<slug>.pdf`（PDF 不改中文日期名）
- 论文卡内本地 PDF 链接：`../../assets/literature/<id>-<slug>.pdf`
- 本轮 URL / 覆盖账本：`.agents/logs/crawls/YYYY-MM-DD-quant.md`
- 跑批前先 `git pull --rebase`（工作树干净时），并阅读根 `README.md` 与 `pages/quant-research-overview.md` 的 A/B/C/D 范围

## 检索源清单

- **arXiv**：主扫 `q-fin`；补扫 `stat.ME`、`stat.AP`、`econ.EM`、`stat.ML` 的 pastweek / new HTML；并用标题或主题关键词补检 `cs.LG` 等交叉到 q-fin / 波动率的稿件。
- **Crossref**：窗口检索（期刊 online-first）；部分请求会 429，能返回的查询仍须复核。
- **OpenAlex**：可作补源；共享额度耗尽（429）时不得假装已扫全，应在周报「未完成或受限」写明。
- **SSRN**：页面常难以稳定打开；仅在可核验为窗口内新挂牌且未入库时收录，打不开则在周报注明未能作为独立新稿源。

## arXiv 美东公布场次核验

- 运行前打开 [arXiv localtime](https://arxiv.org/localtime)，核对当前 EST/EDT 与 `/list/*/new`、RSS 已挂到哪一场。
- 周报须写清覆盖窗口：自上次成功运行以来至本批实际已公布场次；若周日场尚未公布，写明 localtime 与列表仍显示的最近工作日场。
- 仅记录实际打开过的来源；论文默认读摘要页 / 提交历史，全文以下载到的开放 PDF 为准并在卡片标注。

## 429 / 403 与降级记录

- Crossref / OpenAlex 429：记下受限源，改用已成功返回的查询与 arXiv HTML；不在无结果时声称「无相关新稿」。
- 出版商 PDF 403 / 非 OA（Wiley、部分 Springer、ACM 等）：按摘要或标题收入卡片，注明未取得全文；不得把摘要转述写成已核实公式。
- Microsoft Research 等实验室站点 403：在覆盖说明中写明未能核验，换 RSS 或其他镜像若可用。

## 入库原则

- 鲸吞法：与 A/B/C/D 相关即收，不按复现价值剔除。
- 周报保留「建议优先看」短列表，指向最贴近任务的条目。
- 既有预印本在本周替换场首次入库时，可记入并注明版本。
