# Gemini Omni 1.2 Flash：15 秒视频、降价 30%、正式 GA

- Source: [@dotey](https://x.com/dotey/status/2118820452038557790)（2026-11-07 ≈05:38 CST）；官方博客 [Introducing Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)（2026-11-05）；定价 [AI Studio · Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash)；Google 演示视频见原帖引用
- Captured: 2026-11-07 09:00 SGT @dotey 批次
- Confidence: 官方博客 + 宝玉长帖换算；画质对比目前主要来自 Google / 合作方说法

## 一句话

Google 发布 **Gemini Omni 1.2 Flash** 并首次正式商用（GA）：原生最长 **15 秒**带声视频，720p **$0.07/秒**（较 1.1 降约 30%），支持多轮对话改片与更强参考一致性；开发者/企业今天可用，Veo 3.1 预览在 Gemini API 上已让开发者迁到 Omni。

## 价格（按官方定价页换算，宝玉帖）

| 分辨率 | 约 15 秒成本 | 备注 |
| --- | --- | --- |
| 360p | ~$0.35 | 草稿 |
| 720p | ~$1.04（$0.07/秒） | 主力档 |
| 1080p | ~$1.56 | 定稿 |
| 4K | ~$3.13 | 定稿 |

- 时长 3–15 秒按整秒选；API **免费层不可用**，需付费账户。
- 自 **2026-12-03** 起，调用 1.1 的请求自动转 1.2，按 1.2 计价。
- 1.1 对照：约 $0.10/秒、最长 10 秒 → 以前约 $1 买 10 秒，现在约 $1 买 15 秒（720p）。

## 能力相对 1.1

1. **长度**：10s → 15s，一条产品介绍/社媒广告可一次生成完。
2. **多轮改片**：同一条上换产品/背景/光线/横竖屏，不必从头重来；适合广告多版本。
3. **参考更听话**：最多 6 张参考图 + ≤3 秒动作视频；人脸、衣服、包装文字、品牌色跨机位更稳。
4. **口型/多说话人、连续运镜**（博客强调）；SynthID 水印；Provisioned Throughput 可用。

## 入口

- 开发者：Google AI Studio + Gemini API；企业：Google Cloud。
- 普通用户：Google Vids（有 Google 账号即可生成 15 秒，不额外收费）；Gemini App 逐步推给 AI Ultra；Flow / Google Ads 亦可。

## 竞品对照（宝玉帖转述，非第三方盲测）

- Gemini API 上 Omni **接替 Veo**：Veo 3.1 预览 10/22 下线，官方让迁 Omni 1.2 或去 Cloud 用 Veo 正式版。
- OpenAI **Sora**：据帮助中心，Sora App 4/26 关、API 9/24 停服。
- Runway 平台带声视频约价（帖内）：Veo 3.1 $0.40/s、Veo 3.1 Fast $0.15、Seedance 2.0（720p）$0.30、可灵 4（720p）约 $0.16；Omni 1.2 的 $0.07 在这组里最低。
- 局限：快速体育动作、复杂物理仍待改进；官方文档写明主要完整评估英文，中文提示无保证；Gemini API 暂不支持上传自有音频作参考。

## 为何值得记

视频生成进入「可对话迭代 + 按秒便宜到广告可批量试错」阶段；和 Seedance/可灵同台比价时 Omni 1.2 是目前公开档里很激进的一端，且与宝玉侧 AI 视频工作流笔记可交叉对照。

## 关键词

Gemini Omni, 1.2 Flash, video generation, GA, Veo, pricing, multi-turn edit, Google DeepMind
