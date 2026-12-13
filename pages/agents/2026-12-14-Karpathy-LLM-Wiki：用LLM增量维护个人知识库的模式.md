# Karpathy《LLM Wiki》：让 LLM 增量维护一个持久的个人知识库

- Source: [gist: karpathy/llm-wiki.md](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f#file-llm-wiki-md)（Andrej Karpathy）。Gist 页面显示创建于 2026-04-05 00:25 北京时间
- 全文：[clippings/2026-12-14-Karpathy-LLM-Wiki：用LLM增量维护个人知识库的模式.article.md](../../clippings/2026-12-14-Karpathy-LLM-Wiki：用LLM增量维护个人知识库的模式.article.md)
- Captured: 2026-12-14 01:00 北京时间（用户手动归档；同一链接重复粘贴，只处理一次）
- Evidence: gist 文件全文（raw 地址读取；GitHub API 返回 502，未能取得修订历史）

## 核心观点

这是一份「想法文件」，设计成直接复制给自己的 LLM Agent（如 Codex、Claude Code、OpenCode / Pi），由 Agent 与用户一起落实细节。常见的文档问答是 RAG：查询时检索相关片段再生成答案，每次都从头重新发现知识，没有积累。LLM Wiki 的做法不同：LLM 增量构建并维护一个持久的 wiki，即位于用户与原始资料之间、结构化且相互链接的 Markdown 文件集合。加入新资料时，LLM 阅读、提取要点并整合进现有 wiki，更新实体页、修订主题总结、标注新旧说法的矛盾。知识编译一次并持续更新，而不是每次查询重新推导。wiki 是持久、可累积的产物。

分工上，用户负责找资料、探索和提出好问题，LLM 负责总结、交叉引用、归档和记账。作者的做法是一边开着 LLM Agent，一边开着 Obsidian 实时浏览结果：Obsidian 是 IDE，LLM 是程序员，wiki 是代码库。

## 三层架构

- 原始资料：用户整理的文章、论文、图片、数据文件，不可变，是事实来源，LLM 只读不改。
- Wiki：LLM 生成的 Markdown 目录，包括总结、实体页、概念页、对比、总览和综合论述，完全由 LLM 维护。
- Schema：一份文档（如 Claude Code 的 CLAUDE.md 或 Codex 的 AGENTS.md），规定 wiki 结构、约定，以及摄取资料、回答问题和维护时的流程。它让 LLM 成为有纪律的 wiki 维护者，由用户和 LLM 共同逐步演化。

## 三种操作

- 摄取（Ingest）：放入新资料，LLM 阅读、与用户讨论要点、写总结页、更新索引和相关实体页与概念页，并在日志追加记录。一份资料可能触及 10～15 个页面。作者偏好一次摄取一份并保持参与，也可以批量摄取、少监督。
- 查询（Query）：针对 wiki 提问，LLM 找相关页面并综合出带引用的答案，形式可以是 Markdown 页、对比表、Marp 幻灯片、图表或 canvas。重要的一点是，好的回答可以作为新页面归档回 wiki，使探索也能累积。
- 检查（Lint）：定期让 LLM 做健康检查，找页面间矛盾、被新资料取代的过时说法、没有入链的孤立页、被提及但没有独立页面的重要概念、缺失的交叉引用，以及可用网络搜索补上的数据缺口。

## 索引与日志

- `index.md` 面向内容：列出每个页面的链接、一句话摘要和可选元数据，按类别组织，每次摄取时更新。回答问题时先读索引再深入。作者称在中等规模（约 100 份资料、数百页）下效果出奇地好，可以不需要基于向量的 RAG 设施。
- `log.md` 按时间顺序，只追加，记录摄取、查询和检查。若每条以统一前缀开头，例如 `## [2026-04-02] ingest | Article Title`，可以用 `grep "^## \[" log.md | tail -5` 取最近记录。

## 可选工具与技巧

- 规模变大后可加本地搜索，作者推荐 [qmd](https://github.com/tobi/qmd)：面向 Markdown 的本地混合 BM25/向量搜索加 LLM 重排，有 CLI 和 MCP server。
- Obsidian Web Clipper 可把网页文章转成 Markdown；可设置附件目录并绑定快捷键把图片下载到本地，便于 LLM 查看。LLM 不能一次读完带内嵌图片的 Markdown，可以先读文字再单独看图。
- Obsidian 图谱视图可看连接、枢纽和孤立页；Marp 用于从 wiki 生成幻灯片；Dataview 可基于 frontmatter 生成动态表格。
- wiki 就是 Markdown 文件的 git 仓库，天然有版本历史、分支和协作。

## 为什么有效

维护知识库最繁琐的不是阅读和思考，而是记账：更新交叉引用、保持总结最新、标注矛盾、维持多页一致。人会因为维护负担增长快于价值而放弃 wiki；LLM 不会厌倦，也不会忘记更新引用，一次可以改十几个文件。这个想法与 Vannevar Bush 1945 年的 Memex 精神相近，当年没解决的是谁来维护，现在由 LLM 承担。

文末说明：文档有意保持抽象，只传达模式，不规定具体实现；所有内容都是可选、模块化的。

## 对用户的启发

- 用户使用 Obsidian Web Clipper 和 Logseq，并维护共享的 grokbot-archive 仓库。这个模式与仓库现有做法接近：原始资料、结构化笔记、URL 账本和索引式导航。
- 可借鉴的点：把好的问答结果归档回知识库；定期 lint 找矛盾、过时内容和孤立页；日志条目用统一前缀便于检索。
- 库内 context-as-infrastructure 论文把 LLM wiki 作为一种知识编译形态，可对照阅读。

## 相关笔记

- [Google 推出 Open Knowledge Format（OKF）](<2026-11-24-Google推出Open-Knowledge-FormatOKF.md>)（把 LLM wiki / Markdown + frontmatter 习惯收成开放格式）
