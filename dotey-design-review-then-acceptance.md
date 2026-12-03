# 宝玉：不再用 AI「看」代码，改成设计审查加运行验收

- Source: 宝玉长帖 [dotey/2128204210994925990](https://x.com/dotey/status/2128204210994925990)（2026-12-03 03:06 北京时间；引用响马 [xicilion/2128166467753632144](https://x.com/xicilion/status/2128166467753632144)）。跟帖：对 DavidX 说 UI 也是先设计再开发，并引用自己较早的 Baoyu-Design 做法 [dotey/2128276267011301383](https://x.com/dotey/status/2128276267011301383) → [dotey/2086144247388905833](https://x.com/dotey/status/2086144247388905833)；回复 @geniusvczh [geniusvczh/2128282901032886674](https://x.com/geniusvczh/status/2128282901032886674)，同意回归测试是基本盘，并谈 executable spec [dotey/2128284442796110039](https://x.com/dotey/status/2128284442796110039)。
- 可与 [anthropic-solving-code-review.md](anthropic-solving-code-review.md)、[baoyu-design-v2.md](baoyu-design-v2.md) 并读。
- Captured: 2026-12-03 08:30 北京时间 @dotey 早批
- Confidence: 流程来自宝玉对自己日常开发的说明，不是对照某套工具的评测。响马原帖已读全文。@geniusvczh 原帖已读全文。Baoyu-Design 旧帖是他本人此前写过的做法，细节以已有 baoyu-design-v2.md 为准。

## 一句话

宝玉认为，只让 AI「看」代码（尤其是 GitHub Copilot 那种不带运行环境的审查）几乎只能挑出鸡毛蒜皮，看起来没问题的改动仍会在测试环境里翻车；他现在把传统 Code Review 拆成两段：实现前审查设计，完成后新开会话做运行验收，只有安全、成本等要害才再细看代码。

## 他期望的审查，和现在怎么做

他先回忆：在 Coding Agent 普及以前，自己审代码会先弄清要解决什么问题、设想自己会怎么做，再对照对方的实现。即便这样认真「看」，合并后跑到测试环境还是经常出问题，因为很多缺陷只有跑起来才暴露。

他期望的好结果有两类：

1. 能指出设计问题。一开始设计错了，后面都是屎上雕花。
2. 能验证出代码问题。看起来没问题，真跑一遍才会暴露，尤其是单测和集成测试难以覆盖的地方。

实际做法：

1. **实现前先审查设计。** 相对复杂的功能，先让 Agent 写设计文档，自己看，必要时再换一个模型帮着审大方向。简单功能可以省略。
2. **完成后做测试验收，而不是再找 Agent 审代码。** 新开一个会话，把先前的功能说明和设计文档发给它，让它验收相关改动，在本机用 Computer Use / Browser Use 实际跑一遍，并提供截图、录屏或报告作为证据。可选：发现问题就直接修。

安全、成本相关的改动仍要额外认真审查。一句话：不再用传统 Code Review，而是「设计的审查 + 结果的验证」。

评论区里他还补了两点。DavidX 问是否也包括 UI 原型设计再验证，他回「UI 先做设计再开发」，并指向自己更早的做法：第一版先用 Claude Design 打磨 UI 原型，放到本地用 Baoyu-Design Skill 维护；新功能默认先改原型再改实现，规则已写进 Agents.md / claude.md。@geniusvczh 指出：若 CI 里没有足够的 regression test，第二步验收也保证不了新改动不打破旧行为，自动化测试才是 single source of truth，文档不如 executable spec。宝玉同意「必要的自动化测试覆盖是基本的」；executable spec 最好由人认真写，偷懒一点也可以把需求文档扔给 Agent，或把需求说清楚，让它倒推个七七八八。

## 响马那条被引用的判断

响马写：让 AI 审代码，它几乎总能提出一些有理有据的建议；一旦按这些建议继续 vibe，极大概率得到臃肿而无用的实现。「无数个正确放在一起就是谬误。ai 并不总是知道如何取舍。」宝玉的主帖是接着这条判断往下讲自己的替代流程。

## 为何值得记

这是一份可直接对照自己工作流的取舍：把「看 diff」从默认环节拿掉，改成设计把关和带环境的验收，并明确回归测试 / executable spec 仍是验收能成立的前提。它和 Anthropic 把自动审查做成多层瑞士奶酪不是同一条路，但都承认「只看代码」不够。

## 关键词

Code Review, design doc, Computer Use, Browser Use, executable spec, regression test, Baoyu-Design, 响马
