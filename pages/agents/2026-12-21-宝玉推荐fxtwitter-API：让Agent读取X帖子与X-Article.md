# 宝玉推荐 fxtwitter API：让 Agent 读取 X 帖子与 X Article

- **Source**: [@dotey：如果你的 Agent 需要访问 Twitter 内容](https://x.com/dotey/status/2134778081307173318)
- **Captured**: 2026-12-21（北京时间）
- **Evidence**: `x-thread`（依据 @dotey 原帖；帖中文档链接 https://docs.fxembed.com/api/introduction/ 本批未打开）

## 一句话结论

宝玉建议：如果 Agent 需要访问 Twitter/X 内容（包括 X Article），可以让它用 **fxtwitter API**。他说这个 API 开源免费，限制为每个 IP 每分钟 1000 次请求，普通用途足够。

## 要点

- 用法：直接告诉 Agent「用 fxtwitter 请求」即可。文档：https://docs.fxembed.com/api/introduction/
- 来历：宝玉之前把 X 链接丢给 Antigravity，它居然直接抓下来了；回头看会话历史，发现是 Antigravity 主动用了 fxtwitter 的 API。
- 注意：有的模型并不知道这个办法，可能需要人主动说一句。
- 抓取时该帖约 738 赞，是本批 @dotey 原创帖中互动最高的一条。

## 为何值得记

对依赖 X 内容做情报采集、剪藏的 Agent 工作流，这是一个低成本的公开读取入口；也能解释部分 Agent 为何能直接读出 X 链接内容。速率限制等细节以宝玉帖中说法为准，未对照文档核实。
