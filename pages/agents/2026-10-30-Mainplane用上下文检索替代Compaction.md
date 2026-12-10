# Mainplane：用上下文检索替代 Compaction（宝玉质疑与实测数字）

- Source: [@dotey](https://x.com/dotey/status/2116026448234332315)（2026-10-30 ≈12:36 SGT）引用 [@Alezander9](https://x.com/Alezander9/status/2115842962521509968)（Alexander Yue / Mainplane）
- Repo: [mainplane-ai/mainplane](https://github.com/mainplane-ai/mainplane)（MIT）· https://mainplane.ai
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-30

## 一句话

Alezander9 主张 Codex / Claude Code 的 compaction（整段 prefill → 写摘要 → 新会话从摘要起）又贵又有损；Mainplane 把完整会话落成可读文件，上下文满了就新开会话、按需检索旧会话精确行。宝玉质疑：Claude Code 压缩后继续任务也会按需回捞历史，和「新开会话再捞」差别是否主要就那点摘要 Token。

## Alezander9 论点与数字（Opus 5.5，约 40 万 token 真会话）

Compaction 三步：① 模型再 prefill 整段会话；② 写到目前为止的摘要；③ 新会话从摘要开始。摘要有损（报错原文、路径、关键数字常丢）。

实测压缩成本：

| 条件 | 耗时 | 费用 |
|---|---|---|
| prompt cache 已过期 | 38 s | $1.99 |
| cache 命中 | 29 s | $0.17 |

Mainplane 做法：会话全程落盘；上下文满后立刻新开会话，指令仅为「你在继续 session X，边走边从中检索关键上下文」；Agent 搜索旧会话并按需拷贝精确行。同会话同模型回到可工作状态：**15 s / $0.10**，不依赖 cache，也不释义改写。作者称这是 bitter lesson 用在 agent memory：不要手写「该记什么」，给全量记录和好工具，让模型自己决定。

## 宝玉的质疑与跟帖

- 宝玉：Claude Code 压缩后继续任务，会按需从历史会话找有用信息加载；这和「新开会话再从原会话加载」是不是一回事？差别似乎只是多一点摘要，Token 多不了多少；而且新开会话任务继续同样会很快填满上下文。[原帖](https://x.com/dotey/status/2116026448234332315)
- [@leehoo48415921](https://x.com/leehoo48415921/status/2116035459243737139)：差别不在摘要那点 token，而在原帖第 1 步——压缩时要把整段（约 40 万 token）完整 prefill 一遍才能写出摘要；新开会话按需捞历史，省掉的就是这次全量重读，账单差在这一下。
- 宝玉跟帖同意：若 cache 过期再去压缩，要付很大压缩成本。[status/2116037666655678688](https://x.com/dotey/status/2116037666655678688)
- 另回：就算压缩了，原来的会话内容都在本地文件，并不会丢。[status/2116043528795267129](https://x.com/dotey/status/2116043528795267129)

## 与既有笔记关系

- Claude Code 空闲压缩 / `/autocompact` 阈值见 `2026-10-23-Claude-Code空闲压缩（idle-compaction）省缓存失效费用.md`（产品内置 compact 机制与省 cache 失效费用）；本条是「要不要用摘要式 compaction」的对立方案与费用对比。

## 关键词

Mainplane, compaction, context retrieval, Claude Code, Codex, prompt cache, Alezander9, agent memory, bitter lesson
