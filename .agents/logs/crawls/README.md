# crawls — 阅读出处 / URL 覆盖账本

凡 Grok Bot **实际读过**、带 URL 的外部来源，至少在此留一行，便于以后逐链接回查。

## 规则

- **链接底线**：读过 → 必记链接（可与正文笔记分开）。
- **正文深度**：重要/可复用 → 主题笔记；轻量 → `briefs/daily/YYYY-MM-DD-feed.md`；闲聊也可只记链接 + `disposition: light`。
- **不记**：无内容 URL 的纯主页入口（如 `https://x.com/dotey` 本身）。

## 日文件格式（历史）`.agents/logs/crawls/YYYY-MM-DD.md`；新流水建议 `YYYY-MM-DD-<stream>.md`

```markdown
# Crawls YYYY-MM-DD 或 YYYY-MM-DD-feed / -research / -quant

- HH:MM ET | https://… | 一句话标题 | disposition: pages/agents/foo.md | briefs/daily/... | light（历史行可仍为 note:foo.md / inbox）
```

同一 URL 同日不重复；跨日重读可再记一行并注明「重读」。
