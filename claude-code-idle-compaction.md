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
