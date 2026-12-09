# Salesforce SOV-Omni-1-Mini

- Source: [Welcome Salesforce SOV-Omni-1-Mini: An Open-Weight Speech Understanding & Reasoning Model](https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini)（Published December 3, 2026，已打开正文）。开发团队署名为 Missionforce Sovereign AI。
- Captured: 2026-12-04 每日科研简报
- Confidence: 架构与榜单数字均来自已打开的这篇 Hugging Face 博文。排名写明截止 2026-12-03，属官方转述的第三方榜，本批未打开 Artificial Analysis、Scale 或 VoiceBench 原榜复核。

## 一句话

Salesforce 放出 Apache 2.0 的开权语音理解与推理模型 SOV-Omni-1-Mini：语音编码器配 Gemma 4 31B 骨干，把识别和推理放在同一个模型里，面向语音到工具调用和语音到语音智能体；官方写它在 τ-Voice 2.0、Audio MultiChallenge 和 VoiceBench 上是截止当日的开权第一。

## 设定与数字

博文区分两种用法。Speech-to-action 是单向的：人说出请求，模型决定步骤、调用工具并完成任务，例如用语音更新 CRM 记录。Speech-to-speech 是双向的：模型理解每一轮对话并写出回复，再交给任选的 TTS；作者提供了一个把这些部件拼起来的初始 harness。

模型把语音识别和推理做在一起，而不是级联两套系统。骨干是 Gemma 4 31B，外加语音编码器。权重按 Apache 2.0 在 Hugging Face 上发布。博文写的榜单（收录与排名截至 2026-12-03）是：

- Scale Audio MultiChallenge（多轮真实语音，含口误、打断和背景噪声）：通过 59.69% 的对话，开权第一、总榜第五（文本输出榜）。
- Artificial Analysis Big Bench Audio（从语音做多步推理）：97.0%，开权第二、总榜第十一；文中写它高于榜上的 GPT-Live-1（Astra, medium）90.1% 和 GPT-Realtime-2.1（High）95.8%。
- Artificial Analysis τ-Voice 2.0（模拟航空、零售和电信客服电话中的工具使用）：解决 44.9% 的场景，开权第一、总榜第十二。
- VoiceBench：90.60，开权第一。

核心贡献者名单见原文，此处不逐一抄录。

## 限度

这是官方发布稿和官方转述的第三方榜，不是全面的语音智能体评测。本批没有打开模型卡或 GitHub 仓库，也不能转述其中未在博文出现的上下文长度、时延或许可以外的使用条款。Speech-to-speech 仍依赖外部 TTS，不是端到端语音生成模型。

## 相关归档

- 当日汇总：[research-daily-2026-12-04.md](../briefs/daily/2026-12-04-research.md)
