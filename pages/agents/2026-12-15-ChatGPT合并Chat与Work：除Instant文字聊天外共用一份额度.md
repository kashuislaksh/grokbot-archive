# ChatGPT 合并 Chat 与 Work：除 Instant 文字聊天外，思考、语音、生图与 Codex 共用一份额度

- Source:
  - 宝玉 [dotey/2132542309090603305](https://x.com/dotey/status/2132542309090603305)（2026-12-15 02:24 北京时间），整理帖全文，引用 [ChatGPT 官方帖](https://x.com/ChatGPT/status/2132537083780825269)
  - 宝玉 [dotey/2132594896355705027](https://x.com/dotey/status/2132594896355705027)（05:53）：合并后 Pro 用户获得一次免费重置
  - 宝玉列出的帮助页（本批未打开）：https://help.openai.com/en/articles/20001733
- Captured: 2026-12-15 08:35 北京时间 @dotey 批次
- Evidence: x-thread（依据宝玉整理帖）

## 变化

OpenAI 在 12 月 14 日把 ChatGPT 的 Chat 和 Work 两个标签页合成一个对话界面，先推给 Pro，Plus 和 Business 本周晚些时候跟上。对付费用户影响最大的是额度：Chat 以前单独算额度，现在与 Work、Codex 共用一份；除 Instant 文字聊天外，其他用法都从这一份里扣。

## 额度怎么算

- 合并前 Work 和 Codex 已共用一份，Chat 另有一份，两边互不影响。Chat 那份具体有多少条，OpenAI 一直没公布。
- 现在只剩一份额度，按 Token 计，不再按条数；模型越强、任务越复杂，扣得越多。
- 不扣：只有 Instant 文字聊天，联网搜索、问上传的文件、跑 Python 都算在内，仍不限量（有防滥用限制）。额度用光后 Instant 也能接着聊。
- 要扣：调高推理档位、选更强模型、语音、生成图片、深度研究，以及 Codex 里的一切。Codex 文档说生成一张图平均花掉同类不带图回合 3 到 5 倍的额度。深度研究即使在 Instant 下发起也照扣。
- 自动升档容易忽略：新版默认开「自动提高智能」，在 Instant 下说「帮我取消视频会员」，ChatGPT 会自己切到高推理并打开内置浏览器，这一步开始扣额度。可在设置 → 通用里关掉 Automatic Higher intelligence，之后只建议、不自己升档。

## 会不会变少

OpenAI 帮助页说「预计绝大多数人不会比以前更频繁地等重置」，但没给数字，也没说新额度是否等于原来两份之和。OpenAI 发言人 11 月对 TechCrunch 说，少数最重度用户可能更早碰到上限。宝玉据此判断，可能吃亏的是既重度用 Codex、又常在 Chat 里开高推理或深度研究的人；只用 Instant 聊天的人基本感觉不到。

Plus 和 Business 标准席位有每 5 小时和每周两道限制；Pro 和 Business 高级席位只有每周限制。剩余百分比和重置时间在设置 → 用量查看。

省额度：12 月 11 日上线的 GPT-6.3 Astra，官方说同样额度能干的活约是 GPT-6.2 Astra 的 3 倍；Fast、Ultrafast 会扣得更多。跟 dot 聊天目前不扣这份额度，但 dot 派到 ChatGPT 或 Codex 的任务照扣。

## 界面

模型名旁多了推理档位滑块：Plus 默认 GPT-6.2 Sol 的 Instant、Medium、High，再往右是 GPT-6.3 Astra 的 Light、Medium；Pro 最右多一档 Pro，就是原来 Work 里的 Ultra，只是改名。以前只能在 Work 和 Codex 里选的 GPT-6.3 Astra，现在聊天里也能选。选 Medium 或更高档，任何模型都能用 Work 的工具：做幻灯片、建网站、在云端编辑文件、用内置浏览器。原来 Work 里的 Sol 改名 GPT-6.2 Sol Work，放在「旧模型」里。Codex 在桌面版仍是单独入口。

推送时间两处说法不完全一致：官方推文说先推 Pro；帮助页写正在向全球 Plus、Pro、Business 推送，Enterprise 几周后。11 月 24 日起已有一小批 Pro 用户先用上。

## 合并后的免费重置

宝玉 12-15 05:53：「我的 ChatGPT/Codex 用量刚重置了，Pro 用户的 ChatGPT 和 Codex 额度合并后，将立即获得一次免费重置。」[帖](https://x.com/dotey/status/2132594896355705027)
