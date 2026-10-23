# Karpathy：理解 LLM 输出——ASD-STE100、图示、HTML、讲解视频

- Source: [@karpathy](https://x.com/karpathy) ([status/2105819303471976479](https://x.com/karpathy/status/2105819303471976479)), 2026-10-02
- Captured for: local Workbuddy / Loci archive

## 一句话

模型会越来越多地自己干活；人的时间会更多花在「看懂输出」。Luckily，也可以让模型产出大块、可丢弃的自定义制品（网页、讲解视频）来帮你理解。

## 输出形态（由浅到深）

1. **写作 / ASD-STE100**：要求用 [ASD-STE100](https://www.asd-ste100.org/)（航空维修用受控英语）解释。约束重、句式干净，往往更好读。嫌太严可要「80% of the way to ASD-STE100」。
2. **图示 / 图像**：别只写字，让模型出 diagram；更好扫、更好记。
3. **HTML 网页**：要「in HTML」拿可交互页面；前端能力已够做出漂亮体验与动画。
4. **讲解视频（最看好）**：任意主题生成定制 explainer。可试：「Create a 3b1b style video explainer on X. Use my ElevenLabs API key for audio narration」（或让模型找本地/免费 TTS 替代）。

## 可复用提示

```
Explain <topic> in ASD-STE100 (or 80% of the way to ASD-STE100).
Prefer short sentences, defined vocabulary, no ambiguity.
```

```
Don't just write. Produce a clear diagram (or HTML page / 3b1b-style explainer video) that I can use to verify I understand.
```

## 判断

- 智能与代码越便宜 → 值得为「理解」临时生成以前不划算做的软件制品。
- 人的工作会上移到 oversight；模型也能帮你做 oversight 用的制品。

## 关键词

Karpathy, ASD-STE100, controlled language, explainer video, HTML artifacts, LLM oversight
