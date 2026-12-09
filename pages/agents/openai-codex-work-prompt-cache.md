# Codex / Work：登录用户提示缓存永久命中；API 可保留 12 小时

- Source: [@dotey](https://x.com/dotey) ([status/2112775224236077393](https://x.com/dotey/status/2112775224236077393))，转述 [@thsottiaux](https://x.com/thsottiaux) ([status/2112712984644784534](https://x.com/thsottiaux/status/2112712984644784534))；官方文档 [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-21

## 一句话

Codex 与 Work 的登录用户侧，提示缓存会永久保留，回旧对话或隔几小时恢复会话仍保证命中、没有“缓存失效惩罚”；API 侧缓存最长可保留 12 小时（默认仍 30 分钟）。

## 产品侧（Codex / Work）

- 登录用户：缓存永久保留。
- 回到几小时前的旧对话，或中断后再恢复，都保证命中缓存。
- 作者理解：不会按缓存失效另收惩罚价；并猜测可能已落到磁盘。
- 作者自评：这几天里目前最有价值的更新之一。

## API 侧

- 提示缓存最长可保留 **12 小时**；默认仍是 **30 分钟**。
- 首次写入按原价约 **2.5 倍**；之后读缓存约 **1 成**。
- 细节以官方文档为准：https://developers.openai.com/api/docs/guides/prompt-caching

## 对本地工作流的意义

- 长任务、多轮 Agent 会话更敢“放着再回来”，不必为了省缓存而硬挤在同一连续时段。
- 与 Codex Desktop / Work 日常使用叠加时，回看旧线程、恢复执行的边际成本更低。

## 关键词

OpenAI, Codex, Work, Prompt Caching, 提示缓存, 12 小时, 永久缓存, Token 成本
