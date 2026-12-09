# Cicada（知了）：开源 macOS 实时字幕 / 同传 / AI 会议纪要

- 作者帖：[@wquguru](https://x.com/wquguru/status/2117574590075691483)；宝玉转发：[@dotey](https://x.com/dotey/status/2118052017755005210)
- GitHub：[wquguru/cicada](https://github.com/wquguru/cicada)（Apache-2.0）
- 官网：[cicada.indaloop.app](https://cicada.indaloop.app)
- Captured: 2026-11-05 09:00 SGT @dotey 批次

## 一句话
原生 macOS 会议助手：听系统音频做实时双语字幕、同声传译（虚拟麦）、约每 45 秒更新的飞书风纪要（鱼骨图 + 原话引用/待办）；ASR 本机，隐私友好；目前 **macOS 26+ / Apple Silicon**。

## 功能
- **场景**：Zoom / 腾讯会议 / 飞书 / YouTube / X Space 等——只要 Mac 能出声；**不派机器人进会**。
- **字幕**：实时双语；本机 Apple SpeechAnalyzer（macOS 26）。
- **纪要**：约每 45s 更新；总结/议题/鱼骨图；结论与待办带原话出处与时间；可导出 Markdown / Word / SRT。
- **同传**：按住右 ⌥ 说中文 → 译成外语经 **BlackHole 2ch** 虚拟麦进会；可音色克隆。
- **说话人识别**：实验性（WeSpeaker ResNet34-LM，本机）。

## 模型与费用
- 纪要/翻译：Ling-3.1-flash；同传：Ming-3.0-audio-flash；音色：Ming-3.0-tts-0.5B。
- **无 Ling key**：字幕/翻译/记录/基础同传仍可用（Google/Apple Translation + Mac TTS）；**纪要整理 + 声克隆**需 Ling key。
- Ling：约 **¥0.15–1/小时**；月赠约 ¥10 ≈ **10–50h**（作者 X 称 50h，README/官网更精确）。

## 隐私与数据
- 声音本机转文字；出网主要是文字（及同传时按键语音）；无自有服务器埋点；数据目录 `~/Library/Application Support/LiveSubs`。
- BlackHole 2ch（GPL）安装时下载公证包。

## 路线图
本人发言入纪要、macOS 14.4+、正式公证、Windows/Android；**不做 iOS**（系统禁采他 App 音频）。

## 为何值得记
「系统级听会」+ 开源 + 本机 ASR，避开会议 bot 权限/对方同意问题；对跨国会与直播字幕有直接可用性。

## 关键词
Cicada, 知了, macOS, meeting notes, simultaneous interpreting, Ling, Ming, BlackHole, SpeechAnalyzer
