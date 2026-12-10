# Claude Messages API：Message Threads 公测（长对话少重传）

- 官方博客：[Make long-running agents faster with message threads](https://claude.com/resources/articles/message-threads)
- 文档：[Message threads](https://platform.claude.com/docs/en/build-with-claude/message-threads)
- 公告：[@ClaudeDevs](https://x.com/ClaudeDevs/status/2117332449382510884) → [@dotey 中文长帖](https://x.com/dotey/status/2117339521683448221)（约 2026-11-03 03:34 北京时间）
- Beta header：`message-threads-2026-08-12`
- 博客摘存：clippings/2026-11-03-Claude-Messages-API-Message-Threads公测.article.md

## 一句话
服务器暂存对话几分钟，后续轮次只发新消息 + 上一条回复 ID；**不降价也不降 token 计费**，主要省上传与 TTFT。

## 关键数字与行为
- Claude Code 已对多数用户默认开启；**50 万–100 万 token** 请求，TTFT 中位数约降 **35%**；长对话单次请求体积中位数约 **800 KB → 1.8 KB**（@dotey / 官方口径）。
- 线程约 **5 分钟**无新请求过期（文档：最多约 1 小时内删除）；过期 continue → **404**，需用本地完整历史重建。
- **价格/限速不变**：Claude 每轮仍读完整对话，token 用量与以前一样。
- 与 **prompt caching** 正交：线程省上传；缓存省重复计算钱。线程不自动建缓存，断点仍要自己设；官方示例常两者并用。
- `system`/`tools` 仅 create 时可设；中途要改 → 新开线程。`model`/`thinking` 等指纹字段每轮须一致。
- 内存加密、不写盘；**非 ZDR / 非 HIPAA**；Message Batches、token counting、部分 compaction 不支持。

## 开发者用法（摘要）
请求加 `thread`：`{"type":"create"}` 首轮；之后 `{"type":"continue","previous_message_id":"..."}`。SDK 有 `client.beta.messages.thread(...)` helper，可自动 replay。本地仍须保留完整记录。

## 适合场景
长跑 Agent、computer-use（截图不每轮重传）、文档/图片很重的对话。可用面：Claude 原生平台、AWS、Microsoft Foundry、Google Cloud（Anthropic 托管）。

## 为何值得记
Agent 会话到几十万 token 后，重传历史成为 TTFT 瓶颈；这是平台侧对「会话状态」的正式产品化，和自建 session store / compaction 策略直接相关。
