# Google 发布 Gemini 4 Carbon（AA 综合榜第一，先给安全防御方）

- Source: [@dotey](https://x.com/dotey) ([status/2115508498607833290](https://x.com/dotey/status/2115508498607833290))；上游 [@sundarpichai](https://x.com/sundarpichai/status/2115489219804352921)，2026-10-28

## 要点

- 距 Gemini 4 Argon 仅两周。Artificial Analysis 综合榜 v5.0：Carbon 59 分第一，比 Claude Opus 5.5 高 1、比 GPT-6 Astra 高 2。
- **暂时用不上**：本周只给部分网络安全防御者，之后经 Fairwind 计划（国家网安机构、关键基础设施、大平台；Google Cloud 申请+背景审查）扩大，再往后才到开发者/企业/普通用户，日期未公布（Pichai：「很快」）。
- API 价同 Argon：引入价每百万 token 输入 $2 / 输出 $10，之后 $4 / $20；Argon 引入价至 11-30，Carbon 引入期未说。
- 能力：可连续跑数天、遇死胡同自行换路，适合大代码库追隐蔽 bug；内部测试写安全代码成功率是 Argon 两倍多，无依据说法少约一半。
- 17 项对比拿 15 项第一。未赢：FrontierSWE 2（GPT-6 Astra 65.5% vs Carbon 61.2%）、OSWorld（Opus 5.5 87.2% vs 81.5%）。
- 安全三步：SEC-bench Pro 88.2%（Google 自跑；Astra 85.4%）、ExploitGym 54.8%（Astra 42.4%、Opus 5.5 34.5%）、CWE-bench 71.0%（Collinear 第三方）。分数为关闭安全防护后测得，故先限防御方使用，并参与美国政府自愿发布前测试。

## 为何值得记

前沿模型首次以「先给防御方」为发布节奏，攻防能力（ExploitGym）领先明显；编码/电脑操作仍不是第一。

## 关键词

Gemini 4 Carbon, Gemini 4 Argon, Fairwind, Artificial Analysis, ExploitGym, SEC-bench, CWE-bench

## 2026-11-10 正式开放（宝玉消费端说明）

- Source: [@dotey 长帖](https://x.com/dotey/status/2120191790774960630)（2026-11-11 00:28 北京时间）引用 [@sundarpichai](https://x.com/sundarpichai/status/2120185896469496180)
- 官方博客：[Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)（2026-11-10，Koray Kavukcuoglu）
- 开发者文档（本批未打开正文，价格与引入期已在官方博客脚注核对）：[What's new in Gemini 4 Carbon](https://aistudio.google.com/docs/whats-new-gemini-4-carbon)
- 演示：[鹈鹕骑车逛 Mountain View 园区](https://aistudio.google.com/apps/bundled/pelican-campus-quest?showAssistant=true&showPreview=true)，宝玉转述见 [status/2120205106608210251](https://x.com/dotey/status/2120205106608210251)
- Captured: 2026-11-11 08:30 SGT @dotey 早批

10 月 28 日那一版只给通过审查的网络安全防御团队。11 月 10 日正式开放给付费开发者、企业和 Google AI Ultra 订阅用户。官方仍把 Carbon 定位为目前最强、留给最难长任务的模型；四周前的 Gemini 4 Argon 仍是大多数写代码和知识工作的首选。

谁能用：普通用户要订 Google AI Ultra，才能在 Gemini App、搜索的 AI 模式、Antigravity 和 AI Studio 里用 Carbon，目前分批推送。宝玉写 Ultra 有两档：每月 **$99.99**（用量是 Pro 的 5 倍）和 **$199.99**（20 倍）；每月 $19.99 的 Pro 用不了，Pro 能用的最强 Gemini 还是 Argon。这两档标价来自宝玉长帖，官方这篇发布博客只写了「向所有 Ultra 订阅用户推送」，未在正文列出美元价格。

开发者走 Gemini API 付费层，模型名 `gemini-4-carbon`，免费层没有。价格与 Argon 相同：引入价到 **2026 年 11 月 30 日**，每百万 Token 输入 **$2**、输出 **$10**；12 月 1 日起 **$4 / $20**。这一点已与官方博客脚注核对，两周前发布时引入期截止日期尚未公布。官方也写明 Carbon 每轮思考用的 Token 比 Argon 多、响应更慢，同一任务账单会更贵。科研计划（1 万个名额、Antigravity 最高用量档免费 6 个月）的科学家也能用 Carbon；去掉网络安全限制的 「Carbon for cyber」仍要申请 Fairwind。

宝玉转述的对照（除 AutomatonBench 与 Artificial Analysis 综合榜外，其余多为官方或实验室自报，请当自家数字看）：

- Fable 5.2 发布后，Artificial Analysis 综合榜 v5.0.1（各取最高档）变成 Fable 5.2 **65**、Carbon **60**、Opus 5.5 **59**、GPT-6 Astra **57**。两周前 Carbon 还是该榜第一。
- Zapier AutomationBench：Carbon High 档 **53.9%**，每任务约 **$2.12**；Fable 5.2 Max 档 **51.5%**，每任务约 **$4.64**。官方博客也写 Carbon 在该榜与 CursorBench 4.0、Perplexity WANDR 上排第一，且每任务成本不到下一名外部模型的一半。
- 与 Google 合作的新评测 MKA（读带图表和工程图纸的文件干活）：宝玉写 Fable 5.2 **57%**，Carbon **54%** 排第二，官方说 Carbon 每任务花费不到第一名的六分之一。
- 写代码口径不一致：Google 说 Carbon 在 CursorBench 4.0 排第一，但宝玉查 Cursor 官网榜单时尚未列出 Carbon，当时第一是 Fable 5.2 Max 档 **60.0%**。Anthropic 的 FrontierCode 2.0 里，Fable 5.2 Xhigh 档 49.1%，Astra 42.8%，Carbon 41.1%。
- 诚实度：官方 375 个任务的 agentic honesty 测试上，Carbon 通过 **92%**（Argon 70%）；缺失实验数据时 98% 不会自己编，方法有缺陷时 68% 会指出来。

Antigravity 同时预览了 `/swarm`：一句话把当前对话变成协调员，拆成互不冲突的几块，每两到四个干活的 agent 配一个验证员。官方建议让 Carbon 当协调员、架构师和审查员，常规改文件交给更快更便宜的模型。Pro 和 Ultra 都能用 `/swarm`，只是 Pro 选不到 Carbon；每个 agent 单独耗额度，烧得比普通对话快。

宝玉还转了一个 Carbon 演示：一个 agent 在 Blender 和 Three.js 上建模，另一个审查渲染结果，最终做成可玩的 3D 游戏——一只鹈鹕骑车在 Google Mountain View 园区转悠，测试地址见上。官方博客确认这是 `/swarm` 演示之一。


## 续：同系列发布 Gemini 4 Hydrogen（2026-11-13 早批）

- 详见 [2026-11-13-Google发布Gemini-4-Hydrogen.md](2026-11-13-Google发布Gemini-4-Hydrogen.md)
- Google 于 2026-11-12 发布 Hydrogen，定位为日常写代码和跑 agent 的快省执行层，API 免费层可用；付费价每百万 Token $1.50 / $7.50，无引入期。官方建议与 Carbon 搭配，Antigravity 新加 Orchestrator 在同一会话里切换模型。


## 续：Gemini Pro 可在 Antigravity 使用 Carbon；网页端仍像未放开（2026-11-24 早批）

上文「Pro 选不到 Carbon」的观察已经过时，至少在 Antigravity 里是如此。2026 年 11 月 24 日，Varun Mohan 宣布付费 Pro 可在 Antigravity 使用 Carbon，并把原先单独的 Argon 额度并入统一 Gemini 桶。宝玉同时指出，Gemini 网页的 Carbon 选项仍带锁。截图、额度重置和统一额度的细节见 [2026-11-22-Antigravity配额重置、手机端替代与跨Workspace授权.md](2026-11-22-Antigravity配额重置、手机端替代与跨Workspace授权.md)。

宝玉的使用判断：Carbon「写作特别好」；Neon「不如 Opus 5.5，但一般的任务用起来还不错」。
