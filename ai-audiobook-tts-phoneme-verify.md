# AI 有声书：LLM 标音 + Agent 操 TTS，再用 Kaldi 音素验收

- Source: [@dotey](https://x.com/dotey) ([status/2113069735260688703](https://x.com/dotey/status/2113069735260688703)；跟进 [status/2113111603650474251](https://x.com/dotey/status/2113111603650474251))
- Related: [@goldengrape](https://x.com/goldengrape) 验证帖与文 [Kaldi 音素识别验证 TTS](https://quaily.com/goldengrape/p/using-kaldi-phoneme-recognition-validate-tts-pronunciation)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-22

## 一句话

自制 AI 有声书时，多音字错误会误导听众；可先用大模型标拼音 / 停顿 / 情感，再让 Agent 操 TTS。规模化质检不要靠人耳：把音频交给 Kaldi，比对解码路径上的音素序列与目标读音。

## 制作侧（dotey）

- 有高质量真人版时仍优先真人；AI 版多音字、生僻字常读错。
- 自做流程：LLM 先过一遍发音标注 → Agent 驱动 TTS → 再生成。
- 付费 TTS 普遍好于开源；作者自用 Gemini TTS 偏顺手，非声称最优。

## 验收侧（goldengrape，dotey 转述）

- 人工试听不可规模化。
- 流程：TTS wav → Kaldi ASR；不看识别出的汉字，而读音素（phoneme）路径，与目标字正确读音逐项比对。
- 实测环境提示（文内）：Linux x86_64、CPU、约 4GB 内存、磁盘约 4GB；需 curl / unzip / ffmpeg / python3。

## 一手链接

- Kaldi 验证文：https://quaily.com/goldengrape/p/using-kaldi-phoneme-recognition-validate-tts-pronunciation

## 关键词

TTS, 有声书, 多音字, Agent, Kaldi, 音素, Gemini TTS, 发音验收

## 备选 Agent 流水线（goldengrape，同线程）

在 Kaldi 音素验收之外，[@goldengrape](https://x.com/goldengrape) ([status/2113097040486166973](https://x.com/goldengrape/status/2113097040486166973)) 给出可整段交给 Agent 的步骤：

1. 让 AI 标出易读错字词（甚至全部多音字）
2. 换成常见同音字
3. TTS 生成后，切出标记位置前后 2–3 秒
4. 对标记段人工听审（或升级为 Kaldi 音素判定）
5. 读错则回退 **edge-tts** 生成并拼接；作者称给定单读音文字时 edge-tts 几乎不读错，可作回退

补充：罕见字/罕用法（如穴位名「攒竹穴」）即使用 Gemini TTS/flash 也可能错；flash 多音字正确率一般弱于非 flash。
