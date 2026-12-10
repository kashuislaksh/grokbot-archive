# Lauren Tan《All Code Is Slop (Except Mine)》：把纠偏写成可执行检查，而不是写进文档

- Source: 宝玉要点帖 [@dotey/2121835140850602200](https://x.com/dotey/status/2121835140850602200)（2026-11-15 13:18 北京时间，引用 [@poteto/2121673563489140863](https://x.com/poteto/status/2121673563489140863)）；同帖评论区 [@9hills](https://x.com/9hills/status/2121850886498697698) 主张 Agent 先不写注释和单测，宝玉回「单测也不要吗？」[@dotey/2121851079562285146](https://x.com/dotey/status/2121851079562285146)
- 演讲：[YouTube《All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI》](https://www.youtube.com/watch?v=O_zcc6Xl12g)（@poteto 原帖所附）；大会页 [AI Engineer CODE 2026 talks](https://ai.engineer/code/2026/talks)（Main stage，约 18 分钟，阅读版时间码 1:01:02）；机转逐字稿 [lauren-tan.md](https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md)（本批已打开；稿内另有一条大会全程录像链，视频 id 为 ZZ19zhYnDKY，未另开）
- 相关旧笔记：[2026-11-01-Grok-Bot建bot与管团队短指南@poteto.md](2026-11-01-Grok-Bot建bot与管团队短指南@poteto.md)（同一人 10-31 的建 bot 短指南，不是这场演讲）
- Captured: 2026-11-16 08:30 北京时间 @dotey 早批
- Confidence: 八条操作要点按宝玉长帖归纳，并与已打开的机转逐字稿、@poteto 原帖卡片核对过关键数字。逐字稿是机转，专有名词（Grokbot / Dune 等）可能听写不准。本批没有完整观看 YouTube 录像。

## 一句话

Grok Bot 桌面版负责人 Lauren Tan（@poteto，SpaceXSI Principal Engineer）在 AI Engineer CODE 2026 上说：Agent 写代码要先把纠偏落成 lint、API 和可运行的验证，而不是往 AGENTS.md 里继续加话；她给出的结果是，团队上个月合并了约 1.1 万个 PR，撤回率大约 0.5%。

## 演讲里的关键数字（已与逐字稿核对）

- 她本人上个月往生产环境合了约 **3,000** 个 PR（逐字稿开头；机转把 pull requests 听成了 “ploy crust”）。
- 团队上个月往生产环境合了约 **11,000** 个 PR；客户端大约每天切一个稳定版。这两点在逐字稿 01:14:58 一段，也写在 @poteto 原帖的 YouTube 卡片上。
- 被撤回的 PR「相对来看反而更低，大概稳定在 **一半百分点**（about half a percent）」。宝玉写成「约 0.5%」，与此一致。
- 宝玉还写「应用比刚发布时还快」。逐字稿后段确认了撤回率和每日发版，但本批没有在机转稿里精确对上「比发布时更快」这句，按宝玉转述保留。

## 宝玉归纳的八条（可对照原文）

1. 每纠正 AI 一次，就把这次纠正写成 lint 这类会直接报错、提交不上去的自动检查，少往 AGENTS.md 这类说明文档里加话。文档里的话 AI 不一定照做。
2. 代码库是 AI 最主要的学习材料。里面的坏写法和临时补丁会被下一个 AI 当成惯例照抄，所以要保持干净。
3. 人容易用错、AI 更用不好的功能，直接在产品代码里禁掉。
4. 禁掉 99% 的代码注释。AI 爱在注释里给捷径找理由，后来的 AI 就照着学。她提到自己在 Cursor 时，这种「有理由的补丁」扩散后把应用拖慢——逐字稿里对应的例子是大量创建/销毁 timer，引发垃圾回收和卡顿，注释还在为这个快修辩护。
5. 让 AI 自己检查自己的活：把程序跑起来像用户一样点一遍，交上录屏和截图，人审代码就变成看这些材料。她说自己的 token 大部分花在这一步。
6. 以前用不起的严格验证（包括用数学方法证明程序性质）现在用得起了，AI 把成本降了下来。逐字稿里她把 verification 分成 runtime 和 formal 两层。
7. 结果即上面的 1.1 万 PR / 约 0.5% 撤回。
8. 先打好地基，再谈全自动。如果 AI 写代码这一步本身在出烂代码，全自动化只会出更多烂代码，还更费钱。

大会介绍页的一句话与第 1 条同方向：Agent 再犯同样的错时，不要只在 AGENTS.md 里再加一句警告，把纠正落到代码库、API 或可执行检查上。

## 评论区：注释可以先不写，单测要不要？

九原客（@9hills）引用宝玉这条要点帖说：让 Agent 写代码时自己强制要求不要写注释、不要写单测；等集成测试通过后，再单独补注释和单测。宝玉回：「单测也不要吗？我以为单测能帮助验证结果。」这和演讲里「禁掉 99% 注释」并不冲突，但把「验证」从注释里拿出来之后，单测算不算该保留的可执行检查，宝玉明确表示怀疑「先不写单测」这一步。

## 为何值得记

这是目前对 Grok Bot 团队工程方法最完整的一场公开讲演，直接对着「Agent 越写越脏」的问题给了可执行的办法。和本仓库的 2026-10-28-Agent使用实践清单.md、以及 10-31 那条建 bot 短指南可以对照着看：前者谈怎么管 bot，这场谈怎么让 Agent 改代码时少留下会自我复制的捷径。

## 关键词

Lauren Tan, poteto, Grok Bot, All Code Is Slop, lint, AGENTS.md, 注释, 单测, 形式化验证, 11,000 PR
