# Anthropic 新模型传闻：少提示也能猜意图，改代码可能扩范围

- Source: [@dotey](https://x.com/dotey) ([status/2112257496954135030](https://x.com/dotey/status/2112257496954135030)) 转述 The Information AI Agenda（2026-10-19）；上游讨论 [@testingcatalog](https://x.com/testingcatalog) ([status/2112195306695647502](https://x.com/testingcatalog/status/2112195306695647502))
- Captured for: local Workbuddy / Loci archive
- Confidence: 二手/匿名来源，Anthropic 未公开回应；发布时间与系列归属（Fable / Opus）均未定

## 一句话

据称下一款模型更会读「没说出口的目标」，也更少给套路答案；对写代码的人，好处是一次修到根，代价是审查面变大。

## 可复用判断（给本地 Agent / 调度）

1. **提示可以更随意，验收要更严**。信息给得少也会推断真实目的；适合当顾问/规划侧，不适合无凭感觉放行合并。
2. **修 bug 可能变成「修一类问题」**。报道例子：你让修一个 bug，它可能追到根因类问题并问要不要一起改。本地闭环里应默认「扩 scope 必须确认」，和现有 Fable 出方案 → Opus/Codex 执行 → Advisor 验收 同一纪律。
3. **别把「会猜意图」当成已上线能力**。TestingCatalog 称「这个月会发」，系列归属未明；在官方公告前只当雷达，不当栈选型依据。
4. **同周竞品雷达（报道转述，非确认）**：Google Gemini 4 Carbon（相对上周 Argon）；OpenAI Terra 系新模型，或几周内、价位可能低于 GPT-6.1 Sol。

## 不适合当作

- 发版日、定价、是否进 Fable/Opus 线的承诺
- 「提示工程可以偷懒」的许可证（猜错意图的成本仍在你这边）

## 本地归档备注

- 与 `2026-10-21-Claude-Fable出方案+-Opus执行+-Advisor验收闭环.md` 联读：规划模型更敢扩范围时，验收侧权重应上调
- 关键词：Anthropic, Fable, Opus, 意图推断, Agent 验收, The Information
