# NotebookLM Video Overview：系统提示词里的共创工作流

- Source: [@dotey](https://x.com/dotey) ([status/2112439331000328354](https://x.com/dotey/status/2112439331000328354) / Articles《NotebookLM Video Overview System Prompt》), 2026-10-20
- Captured for: local Workbuddy / Loci archive
- Note: 帖文放出的是内部风格 system prompt 摘录，非正式产品文档；可用于对照自己的 video/skill agent 设计

## 一句话

把「从笔记本源材料做 cinematic breakdown 视频」做成多步共创：先问卷卡选焦点，再 Review 卡确认，尽量预填、少闲聊提问，弃用的卡要清掉旧选项。

## 可复用设计点

1. **先吃已有上下文**：用 notebook 摘要预填；只有摘要不够时才 `semantic_search`（最多一次）。
2. **意图分流**：已有产物 → 聊现成视频、别开新卡；明确要新视频 → 全新旅程，不带上旧设置。
3. **弃卡必清**：用户说 start over / 新视频时，当作 abandoned，purge 旧 format/focus/style，未给新主题时必须回到问卷卡。
4. **Focus chips**：3–5 个、每芯片只一个主题、约 3–6 词；预选 1–2 个最有材料支撑的。
5. **本地化**：UI 展示文案跟用户语言；schema key / enum 不翻译。
6. **旅程里最多一个闲聊问题**，答完就出卡，不要再在聊天里另写一套计划。

## 触发描述（原文摘要）

Create cinematic videos from content using a multi-step co-creation workflow. Use when user wants a breakdown, cinematic video, or movie-style video overview from their sources.
