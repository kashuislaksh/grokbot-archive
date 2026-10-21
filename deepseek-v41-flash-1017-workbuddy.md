# DeepSeek V4.1-Flash-1017：更快更短；Search API 11 月 1 日起收费

- Source: [@dotey](https://x.com/dotey) ([status/2111487902869832182](https://x.com/dotey/status/2111487902869832182)) 转述；官方 [@deepseek_ai](https://x.com/deepseek_ai) ([status/2111375640717033777](https://x.com/deepseek_ai/status/2111375640717033777)), 2026-10-17
- Captured for: local Workbuddy / Loci archive

## 一句话

Flash 升级成「更快、输出更短、同活更省」；官网/App 已切新版，API 名仍是 `deepseek-flash`。自家 Search/Fetch 接口北京时间 11 月 1 日零点起按次收费，接进编程工具里的自动搜索也会开始计费。

## 可复用判断（给本地 Agent / 选型）

1. **输出变短 = 同任务更省 token**。官方强调分数更高、完成更快、输出更短；短输出直接压账单，适合长循环杂活底座。
2. **API 名不变，客户端要升级**。模型名仍是 `deepseek-flash`；官方点名优化给 DeepSeek Harness、腾讯 CodeBuddy、**WorkBuddy** 等，建议 Harness 升到 `0.2.1-rc.1` 及以上。
3. **11 月 1 日前核对「自动联网」**。Search（关键词搜网页）与 Fetch（抓网页成文字）各约每 1000 次成功请求 5 元（英文版约 $0.75）；失败/空结果/超时不收。接到 Claude Code、Codex 或 DeepSeek Harness 后由模型发起的搜索，目前免费，**北京时间 11 月 1 日 00:00（10 月 31 日 16:00 UTC）起按次收费**。
4. **开源可自部署，个人机跑不动**。MIT；约 7630 亿参数，主要面向企业/云端。Hugging Face：https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
5. **分数口径要打折看**。官方自测里命令行自主干活进步大（约 31.2 → 42.3）；相对 Opus 5，部分自动办事项更高，高难问答与完整程序仍落后。

## 不适合当作

- 已经替你测过「接进 WorkBuddy 后账单会怎样」的结论（要看你是否开了自动 Search/Fetch、调用频率）
- 全行业「该不该换底座」的绝对建议（单厂商发布稿）

## 本地归档备注

- 可与 LobsterAI 9 月报合用：Flash 系仍是常见底座；缓存价之外，再盯「自动联网是否会在 11/1 后突然变贵」
- 关键词：DeepSeek Flash, WorkBuddy, Search API, Prompt 成本, Agent 底座
