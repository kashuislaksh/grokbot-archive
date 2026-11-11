# 软件开发的瓶颈已不是「做出来」，而是让 Agent 用、让人审查微调

- Source: [@dotey](https://x.com/dotey/status/2120237447963415014)（2026-11-11 03:29 北京时间）引用 [@kieranklaassen](https://x.com/kieranklaassen/status/2119904489717272680) 用 Fable 5.2 三天做出团队剪辑器 Everycut；补充经验见 [status/2120254102097526953](https://x.com/dotey/status/2120254102097526953)，并回链旧帖 [status/2115282464935473225](https://x.com/dotey/status/2115282464935473225)（已归档 `agentic-video-editing-opus-55.md`）
- 同一思路的后来一悟：[status/2120312745543315897](https://x.com/dotey/status/2120312745543315897)（2026-11-11 08:28 北京时间），把 Claude Artifacts 比作继 Google Docs 之后的下一次形态变化
- 相关：`claude-whiteboards-sheets-data.md`、`vista8-capwise-screen-recorder.md`、`baocut-virtual-streamer-mesh-avatar.md`、`manus-ai-native-org-transformation.md`
- Captured: 2026-11-11 08:30 SGT @dotey 早批
- Confidence: 判断是宝玉的方法论文，不是评测。Everycut 功能列表来自 Kieran 原帖。

## 一句话

宝玉认为，现在做专业软件已经不是瓶颈；真正难的是三件事：让 Agent 用你的软件、让人尽早预览和微调、以及用原子化能力去满足长尾个性化需求。后来他又补了一句：Google Docs 当年把软件从「单机」变成「云端」，Claude Artifacts 代表的是软件从「给人用」变成「给 Agent 用，人审查微调」。

## 让 Agent 用，而不是让 Agent 点界面

他写自己绝大部分专业工作已经不再依赖自己去操作软件，而是给 Agent 一条指令，比如视频剪辑。对 Agent 来说，复杂的 GUI 几乎没有价值，让它去点按钮又慢又容易错；更友好的方式是命令行、MCP 和代码。Kieran Klaassen 在 Every 用 Fable 5.2 三天做出来的 Everycut（屏幕录制、时间线、按词剪辑的逐字稿、混音器，外加一个会按他同样方式按按钮的 agent），正好是反例和例证叠在一起：人可以很快做出专业工具，但若核心操作仍是「agent 去按我按过的那些按钮」，界面本身并没有为 Agent 改写。

## 人只要检查、标记、微调

以前的软件把界面做复杂，是因为人要全程操作。把繁琐步骤交给 Agent 之后，人需要的是检查结果，以及对结果做标记、评论和微调。宝玉的建议是：如果要做视频编辑器，不要再做那么复杂的界面，一个能看到生成结果的播放器，再加一个可以标记和评论的工具就够了。他点名认为 Manus 新版本的视频生成还在配一套复杂的 Timeline，这一点没想明白。这和他 10 月底把 BaoCut 时间线编辑器退居二线的做法一致。

做 BaoCut 时，他总结了「尽早让人评估视频」的三级确认：

1. 第一级是脚本（可选）。先写 Script 再确认，但纯文本不够直观，也需要耐心；改进办法是生成可视化的 HTML 分镜草稿。
2. 第二级是 HTML / JS 版本或类似可预览的内容。现在 Opus 5.5 做的视频基本是网页就能预览，不必先截屏录制成片。BaoCut 里他定义了一套兼容 HTML 的格式（他称为类似 hyperframe），视频生成好一部分就能在播放器里看，不必等全部完成，也不必等待漫长的截屏录制。
3. 第三级才是最终成片，前面都确认完了再导出。

## 功能原子化，去满足长尾需求

以前的软件只能取最大公约数，Office、CapCut 这类巨无霸很专业，却要操作手册，个性化需求很难满足。现在做软件的成本低了，人人都在做自己的工具——他举例向阳乔木做录屏软件，就是为了美颜、虚拟主播这类自己的需求。未来软件的能力会被拆到一条条命令和 MCP 调用上，Agent 用脚本当胶水按需组合；软件提供原子化能力，不必再做复杂 UI，动态生成就够了。至于人人都能做软件之后怎么把软件卖出去，他承认自己也没答案。

## 为何值得记

这是把 Artifacts、剪辑工具、MCP 和「人只做验收」收成一套产品判断的长帖，可当作后续看新工具时的对照标准：它是为人点选设计的，还是为 Agent 调用、为人审查设计的。

## 关键词

Agent-native software, Claude Artifacts, BaoCut, Everycut, MCP, 宝玉
