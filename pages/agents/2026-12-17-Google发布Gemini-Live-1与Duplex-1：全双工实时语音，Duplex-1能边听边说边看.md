# Google 发布 Gemini Live 1 与 Gemini Live Duplex 1：全双工实时语音，Duplex 1 能边听边说边看

- Source:
  - 宝玉 [dotey/2133304653571924140](https://x.com/dotey/status/2133304653571924140)（2026-12-17 04:53 北京时间），整理帖全文，附 33 秒视频（未看），引用 [Sundar Pichai](https://x.com/sundarpichai/status/2133291624889458987)
  - 宝玉回复 @9hills [dotey/2133305844183740560](https://x.com/dotey/status/2133305844183740560)（04:58）
  - 帖中提到的 Google 官方博客，本批未打开链接
- Captured: 2026-12-17 08:37 北京时间 @dotey 批次
- Evidence: x-thread（依据宝玉整理帖；跑分与价格为帖中转述，未对照官方页面）

## 两款模型

Google 12 月 16 日（美国时间）发布两款实时语音模型：

- **Gemini Live 1**：面向客服、电话助理这类语音 Agent，支持 70 多种语言，已换进 Gemini App 手机版的 Gemini Live，免费用。
- **Gemini Live Duplex 1**：只在 AI Studio 和 API 里给开发者用，主要针对英语优化。

## Duplex 1 能边听边说边看

现在的语音助手大多像对讲机：用户说完它再说，用户插一句「嗯」它就停下来。Duplex 1 是「全双工」模型：用户边想边说、随口应一声，它会接着讲；用户说话时它会回「嗯嗯」，发现用户说错了会主动插话。

开着摄像头时它边说边看，Google 演示里它看着人画海盗船，一路改猜测。宝玉对比：OpenAI 的全双工模型 GPT-Live-1 9 月就开放了 API，但只收声音和文字，不看视频。

## 跑分

- 第三方评测机构 Artificial Analysis 的语音对话综合榜：Duplex 1 以 90.9 分第一，Live 1 以 89.6 分第三，第二是创业公司 Phonic 的 Phonic 1.1（90.2），GPT-Live-1 是 83.6。
- Live 1 在多语言客服任务测试 Tau-Bench 3.0 Voice 上完成 88.0%，上一代是 79.2%，比第二名只高 0.7 个百分点。
- 宝玉注明的保留：Tau-Bench 3.0 分数出自 Google 自己的图表，对比的还是 OpenAI 9 月的 GPT-Live-1；AA 的「对话节奏」分项上，Duplex 1（95.2%）反倒低于 Live 1 和搭配 Sol 的 GPT-Live-1。

## 价格

- 两款在 Gemini API 都有免费层。
- Duplex 1 按连线时长收费：纯语音每分钟 0.09 美元，开视频 0.105 美元，后台思考另算，没人说话也照常计费。OpenAI 的 GPT-Live-1.1 每分钟 0.05 美元，Duplex 1 贵将近一倍。
- Live 1 单价和上一代 Gemini 4 Live 相同，新加了缓存，重复的上下文只收 5% 的钱。

## 普通用户与产品线

12 月 14 日 Google 宣布 Gemini Live 能边聊边办事、挂了电话接着干，当时说用的是 Gemini 4 Live，今天改称由 Live 1 驱动，正在 Android 和 iOS 推送。这些办事功能暂不含英国和欧洲经济区。

与 Skydive 的区别（宝玉整理）：OpenAI 两天前推出的 Skydive 也是「边说边看屏幕」，但它看到屏幕后会直接替用户点鼠标、敲键盘操作 Mac，只给 Pro 和 Business Premium 用户。Duplex 1 能看用户的屏幕和用户讨论，不会动用户的电脑；Gemini Live 办事则是通过 Gmail、日历、Docs 这些连接好的 Google 应用。

## 宝玉的评价

@9hills 说 Gemini 的 Agent 产品力如果 Muse 是 100 分，ChatGPT Dots 是 30 分，Gemini Agent 是 1 分，像 Gemini Task 的单会话版本。宝玉回复：「哈哈，Gemini 做产品一直不行，感觉得换一批人，一群不懂产品的掌握了话语权做不出来好东西」。

相关卡片：[ChatGPT 推出 Skydive](2026-12-15-ChatGPT推出Skydive：语音实时操作Mac，官方称快10倍以上但很耗额度.md)、[Google 新版 Gemini agent](2026-12-15-Google新版Gemini-agent：聊天与任务合进一条长对话，四国免费.md)
