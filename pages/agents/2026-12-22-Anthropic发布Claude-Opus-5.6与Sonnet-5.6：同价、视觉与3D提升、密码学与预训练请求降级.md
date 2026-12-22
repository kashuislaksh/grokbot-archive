# Anthropic 发布 Claude Opus 5.6 与 Sonnet 5.6：同价、视觉与 3D 提升、密码学与预训练请求降级

- **Source**: [宝玉长帖：Anthropic 发布 Claude Opus 5.6 和 Claude Sonnet 5.6](https://x.com/dotey/status/2135102325597598023)（2026-12-22 03:57 北京时间），引用 [@claudeai 发布帖](https://x.com/claudeai/status/2135097185549070631)
- 官方博客：[Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）
- **Captured**: 2026-12-22（北京时间）@dotey 批次
- **Evidence**: `x-thread` + 官方博客正文已读。定价、FrontierCode 分数、拼图、540 页文档、思考模式强制开启、假期额度翻倍与官方博客一致；宝玉写的「Opus 5.6 调到 Low 档单次 1.28 美元跑出 56.2%」在官方博客正文中未找到对应文字，可能来自图表，未核实。

## 一句话结论

Anthropic 发布 Opus 5.6 与 Sonnet 5.6，API 价格与上一代相同；Sonnet 5.6 成为 claude.ai 免费版默认模型。编程与视觉/空间能力明显提升，同时安全防护覆盖密码学，并包含 LLM 预训练这一小块 AI 研究；多数情况下相关请求会被转给更早的模型回答。

## 要点

- **价格**：Opus 5.6 每百万输入/输出 4 / 20 美元，Sonnet 5.6 为 2 / 10 美元，与上一代一致。
- **编程**：FrontierCode 2.0 上 Opus 5.6 57.6%、Sonnet 5.6 52.1%（均为最高思考档），高于 GPT-6.3 Astra 44.1%、Gemini 4 Neon 46.2%；官方对照表中上一代 Opus 5.5 为 47.3%。Terminal-Bench 4.1：Opus 5.6 73.0%，Sonnet 5.6 67.9%。
- **视觉与空间**：不看参考图、只用鼠标操作电脑拼拼图，Opus 5.6 五次都在 13–17 分钟内完成，Opus 5.5 五次都没完成（宝玉帖写 144 块，官方正文摘录未出现块数）。同步推出 Claude 3D Builds（beta），可用文字或照片生成、调整 3D 模型，见 [claude.ai/new/3d-builds](https://claude.ai/new/3d-builds)。
- **细节核对**：外部测试让 Sonnet 5.6 审查 540 页文档，找出 94% 的预设错误，Sonnet 5.5 为 65%。官方称对照设计稿检查应用时，修复了 11 处偏差中的 10 处，有的只有 2 像素。
- **安全策略**：官方写明覆盖生物、网络安全、LLM 预训练（不含日常编程或其他机器学习）和密码学；Opus 5.6 因能力原因推迟了公开发布以加强防护，官方承认目前偏严、会误伤正当工作。宝玉的说法是：因 Anthropic 和 OpenAI 近期测试新模型时发现部分互联网加密算法漏洞，大部分密码学、数论、量子算法问题，以及用 Opus 5.6 问大模型预训练研发，会自动切回 5.5。此前「下一代 Opus 起拦截预训练研究」见 [2026-12-20 卡片](2026-12-20-Anthropic扩大AI研究用途防护：下一代Opus起拦截大模型预训练研究.md)。
- **API 变化**：两款模型思考模式始终开启，请求里关闭会报错；原来不用思考模式的 Sonnet 5.5 用法，官方建议把 effort 设为 Low 并调高 max_tokens。Sonnet 5.6 在 Claude Code 默认档位下因调用更多工具，成本约高 10%；对成本敏感可把 effort 设为 Low。
- **假期活动**：12 月 21 日至 1 月 3 日 16:00 PT（北京时间 1 月 4 日 08:00），符合条件的 Pro、Max、Ultra、Team 及按席位 Enterprise 用量上限最高翻倍；多数此前已在这些套餐上的用户今天还获得一次用量重置，须在 12 月 24 日 23:59 PT（北京时间 12 月 25 日 15:59）前使用。宝玉帖写「Claude 送了一次重置，12/25 之前用完，另外 1/3 前 Token 用量翻倍」（[帖](https://x.com/dotey/status/2135100560475042249)）；有人问为何看着只有 5 小时额度翻倍，宝玉回「应该不至于，ultra 都没有 5 小时限制的」（[回复](https://x.com/dotey/status/2135138964704985475)）。

## 社区演示（宝玉转发或引用，视频均未审看）

- 鹈鹕骑自行车：提示词 “A pelican riding a bicycle. Take it as far as it can possibly go.”，配合 Blender 等工具（[宝玉](https://x.com/dotey/status/2135106621420548388)）。
- 3D 建模工具上线介绍（[宝玉](https://x.com/dotey/status/2135114055119769848)，引用 [@markletree](https://x.com/markletree/status/2135099137729478805)）。
- 500 个城市做成层层嵌套的雪花球，宝玉评开头旧金山建模质量高，后面审美疲劳、建模粗糙（[宝玉](https://x.com/dotey/status/2135123061703688455)，引用 [@edwinarbus](https://x.com/edwinarbus/status/2135116148907888835)）。
- Opus 5.6 用代码做的创意视频（[宝玉](https://x.com/dotey/status/2135130282621595914)，引用 [@DaLucasGonzalez](https://x.com/DaLucasGonzalez/status/2135110849840972190)）。
- Claude 用代码做的可玩 3D 滑板（[宝玉](https://x.com/dotey/status/2135135765042725138)，引用 [@brandongalang](https://x.com/brandongalang/status/2135105706399613052)）。
- 更早的灰度演示见 [Opus 5.6（灰度）演示：The Last Boring Slide](2026-11-27-Opus-5.6灰度演示：The-Last-Boring-Slide.md)。

## 为何值得记

这是当前 Claude 主力模型换代：同价、编程分数超过上一代 Opus，视觉和 3D 是重点；同时安全降级范围扩大到密码学，做相关方向的人会遇到自动切回旧模型。API 侧思考模式不能再关闭，迁移时需要改请求参数。
