# Claude Code：空闲压缩（idle compaction）省缓存失效费用

- Source: [@dotey](https://x.com/dotey) ([status/2110491642964889896](https://x.com/dotey/status/2110491642964889896))；上游 [@lydiahallie](https://x.com/lydiahallie) ([status/2110484840256819380](https://x.com/lydiahallie/status/2110484840256819380)), 2026-10-14
- Captured for: local Workbuddy / Loci archive

## 一句话

长会话空闲约 1 小时、prompt cache 即将失效时，Claude Code 会主动跑一次 compact；你回来时只重处理摘要，而不是整段对话，避免第一次请求费用飙升。

## 怎么关

在 `~/.claude/settings.json`：

```json
{
  "idleCompaction": false
}
```

## 本地归档备注

- 关键词：Claude Code, idle compaction, /compact, prompt cache, Token 节约

## 追加 2026-10-29：`/autocompact 300k` 提前压缩阈值

- Source: [@dotey](https://x.com/dotey) ([status/2115505947187585302](https://x.com/dotey/status/2115505947187585302))；上游 [@lydiahallie](https://x.com/lydiahallie/status/2108624109538291901)
- 1M 上下文模型默认约 967K token 才触发 auto-compact；每条消息都带全部历史，后期每次交互都在重复读取海量 token。即便 warm cache 下走廉价缓存读取、压缩本身只相当一次请求，读取量仍计入使用额度。
- 运行 `/autocompact 300k` 把阈值提前到 300K（原推建议 400K，宝玉自用 300K 够了）。auto-compact 是把整段对话替换成短摘要，不是保留最近 1M。
- 宝玉回复补充：1M 上下文适合「一次性处理一本长篇小说」这类场景（[status/2115610522846724131](https://x.com/dotey/status/2115610522846724131)）。

## 相关（2026-10-30）

关于「摘要式 compaction 是否该被按需检索取代」的对立方案与费用对比，见 `mainplane-context-retrieval-vs-compaction.md`（宝玉引用 Alezander9 / Mainplane）。
## 追加 2026-12-03：1M 模型默认自动压缩上限改为 400k，要 1M 需主动设置

- Source: 宝玉 [dotey/2127946475652968733](https://x.com/dotey/status/2127946475652968733)（2026-12-02 10:02 北京时间；引用 Claude Code 的 Lydia Hallie [lydiahallie/2127937350835806672](https://x.com/lydiahallie/status/2127937350835806672)，已读全文）。
- Lydia 写：对大多数 1M 模型，Claude Code 正在把 400k auto-compact 作为默认推出，以改善长会话的用量；若仍要完整 1M 窗口，可运行 `/autocompact 1m`，或在 `/config` 里设置。宝玉的转述是：「默认上下文自动压缩的上限是 400k 了，主动设置才是 1M。」
- 这和 2026-10-29 那条追加正好反过来：当时默认约 967K 才触发，宝玉把阈值提前到 300k 以节省额度；现在官方把默认提前到了 400k。若某类任务确实需要一次性塞进接近 1M 的上下文，需要主动改回去。
