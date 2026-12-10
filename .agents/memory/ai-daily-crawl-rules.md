# X/社区巡检与每日 AI 科研简报：公开方法

本规程只写可公开的信息源分层、去重与失败处理；不含账号凭据或私有 token。写入路径以根 `AGENTS.md` 为准。

## 写入路径（Canon）

- 社区/X 批次简报：`briefs/daily/YYYY-MM-DD-feed.md`
- 每日科研简报：`briefs/daily/YYYY-MM-DD-research.md`
- 工程/产品专题卡：`pages/agents/YYYY-MM-DD-<中文slug>.md`（跨界综合可平铺 `pages/YYYY-MM-DD-<中文slug>.md`）
- 论文卡：`pages/literature/YYYY-MM-DD-<中文slug>.md`
- 长文原文备份：`clippings/YYYY-MM-DD-<中文slug>.article.md`（或 `.note.md` / `.blog.md` 等既有后缀）
- URL 审计账本：`.agents/logs/crawls/YYYY-MM-DD-feed.md` / `YYYY-MM-DD-research.md`
- 跑批前：工作树干净时 `git pull --rebase`；阅读根 `README.md` 中的 AI 侧雷达说明

## 信息源分层（社区 / X）

参考公开笔记中的「盯三类账号」做法（实验室/公司官方号、关键人物、新闻与爆料号），并为常见主题准备可复制搜索语句。Grok Bot 侧 X 读取不另计 API 费；其他 Agent 复用时需自备接口预算。

判新旧与价值：同 URL 同日不重复记账；跨日重读可再记一行并注明「重读」。重要可复用 → 主题卡；轻量 → 仅写入当日 feed 简报；闲聊可只留链接 + `disposition: light`。

## 信息源分层（每日科研）

- **arXiv**：`cs.LG` / `cs.CL` / `cs.AI` / `stat.ML` / `cs.MA` 等与 LLM / Agent 相关分类的 new 列表与 RSS；运行前核验 [localtime](https://arxiv.org/localtime) 与已挂牌场次。论文默认打开摘要页与提交历史，未通读全文则卡片标 `abstract-only`。
- **实验室 / 公司博客与 Newsroom**：OpenAI、Anthropic、DeepMind、Google Research / blog.google、Hugging Face Blog 与 Daily Papers、Ai2、MiniMax、Mistral、Kimi、Thinking Machines、DeepSeek、Microsoft Research 等——**仅记录实际打开过的页面**。
- **范围外**：信息几何、最优传输、目标跟踪与量化金融不在本简报范围（量化走周扫规程）。

## 去重判据

- 同一论文/博文若已在既有 `pages/` 卡展开，科研简报可一句带过并相对链接旧卡，避免重复长文。
- 当日 feed 与 research 可能并行写入；开头注明是否已见对方批次，避免两条「重要条目」互相复制。
- crawl 账本一行一 URL；`disposition` 指向最终落点（新账本用新相对路径）。

## 403 / 429 / RSS 与时区切场

- 站点 403（例如部分 Microsoft Research 页面）：在 Coverage 写明未能核验，不要编造条目。
- 429 / 额度耗尽：缩小并发、改用已成功的列表页或 RSS，并在简报写清受限源。
- arXiv 场次按美东公布；北京时间早间跑批时核对 localtime，避免把尚未挂牌的「当日」场当成已覆盖。
- RSS 与 HTML 列表不一致时，以实际打开的页面为准，并在 Coverage 列出打开过的摘要/博文。

## 证据标签

新 `pages/` 卡头部写明 `Source`、`Captured`、`Evidence`（`abstract-only` / `fulltext-verified` / `x-thread` 等）。严谨复现必须回到 PDF 或原文。
