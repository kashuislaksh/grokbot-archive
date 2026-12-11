# Google 发布 Gemini Transcribe 1 与 Gemini Transcribe Live 1 语音转文字模型

- Source:
  - 宝玉长帖 [dotey/2131092015886524915](https://x.com/dotey/status/2131092015886524915)（2026-12-11 02:21 北京时间）引用 [@GoogleAIStudio](https://x.com/GoogleAIStudio/status/2131086992570011924)
  - Google AI Studio 的 X 文章《Accurate, robust transcription for real-world audio》（本批经 X 读了正文）
- Captured: 2026-12-11 08:40 北京时间 @dotey 批次
- Evidence: x-thread + 官方 X 文章正文

## 一句话

Google 12 月 10 日发布两款语音转文字模型：Gemini Transcribe 1 做录音文件批量转写，Gemini Transcribe Live 1 做实时转写；两者接替 8 月的 Gemini 3.5 Transcribe，开发者当天可在 Gemini API 和 Google AI Studio 使用。

## 两款模型

- **Gemini Transcribe Live 1**：面向实时流式的级联语音 Agent、电话客服（8kHz 电话音质）；对嘈杂环境下的短回答和字母数字串识别更强。支持 88 种语言。
- **Gemini Transcribe 1**：面向批量转写，单次音频最长 8 小时（上一代 1 小时），带词级时间戳；15 分钟以内的录音可区分最多 8 位说话人（宝玉指出上一代是 30 分钟以内，长会议要自己切段）。支持 93 种语言。处理速度比上一代快约 30%（Google 说法）。
- 两款都支持最多 1000 个自定义词做偏置；这次可以和词级时间戳、说话人区分同时开启。会自动返回语种标签。

## 价格（宝玉按 Google 文档折算）

- Transcribe 1 每小时约 0.19 美元，Live 1 每小时约 0.38 美元，比上一代分别便宜约 36% 和 29%。
- 有免费层，但免费层数据会被用于改进 Google 产品。

## 评测（第三方 Artificial Analysis，宝玉转述）

- Live 1 实时转写错词率 2.6%，55 个模型中第 3，仅次于 Zoom 和微软。
- Transcribe 1 录音转写错词率 2.2%（上一代 2.6%），77 个模型中第 8；微软 MAI-Transcribe-2.5、ElevenLabs Scribe v3 更准。
- 参照：Whisper large-v3 多在 4%–6.5%，Deepgram Nova-3 约 5.2%。
- 每千分钟价格：Transcribe 1 3.2 美元，Scribe v3 3.33 美元，Nova-3 4.3 美元，MAI-Transcribe-2.5 1.67 美元。
- Google 自己称 Live 1 在 Voice Arena 流式 WER 和实体准确率上排名第 1。
- 中文：两款支持普通话和粤语，但 Google 公布的测试里普通话每 100 字约错 7 个，英语不到 3 个。

## 落地

- YouTube 所有视频（含 Shorts）的自动字幕当天起由新模型生成，Gemini App 已换上，Chrome 和 Antigravity 陆续推送。企业版在 Gemini for business 通过 API 和控制台可用。
- Pipecat、Agora、LiveKit、Stream 等实时语音平台正在接入 Live 1。

## 为何值得记

长音频（8 小时）、词级时间戳和自定义词同时可用，对字幕、会议纪要、Agent 语音输入流水线有直接价值；但普通话错误率明显高于英语，中文场景仍需实测。
