# 宝玉不用 ADE：官方桌面端、双模型出方案互查与跨 Session 交接

- Source:
  - 宝玉 [dotey/2132331712168210781](https://x.com/dotey/status/2132331712168210781)（2026-12-14 12:27 北京时间），长帖，附两张图（未解读）
  - 同串回复：[不需要 ADE 也可以异步并行](https://x.com/dotey/status/2132335181377720360)（12:41）、[更愿意自己按任务选模型和 agent](https://x.com/dotey/status/2132353237235716336)（13:53）、[回复 @Toronto_Han「我不觉得」](https://x.com/dotey/status/2132498428106006795)（23:30）
  - 相关回复：[跨 Harness 找 Session 更麻烦](https://x.com/dotey/status/2132376649090191603)（15:26）、[persist 为主，怕它偷懒](https://x.com/dotey/status/2132486999516803347)（22:44）
- Captured: 2026-12-15 08:35 北京时间 @dotey 批次
- Evidence: x-thread（帖子全文已读；评论区只作背景）

## 宝玉的说法

有朋友问他用什么 ADE（Agentic Development Environment，把多个编码 Agent 集中管理的开发环境），宝玉说他不用 ADE，「真没太有必要」。

- **日常工具**：用得最多的是 Claude App 和 Codex App，有时配合 Cursor 和 GitHub Copilot，都是桌面应用。他认为官方 Agent 都挺好用，「Antigravity 还要努力，不过也凑合，也不担心封号」，自己不太爱折腾。
- **简单任务**：直接用 Opus 5.5 或 Gemini 4 Neno（原文如此）；这两天也用 GPT 6.3 Astra，「刚开始还挺耐用」。
- **复杂任务**：让 Fable 5.2 和 GPT 6.3 Astra 各做一个方案，他说通常 Fable 做得更好；以较好的方案为基础，自己提意见，再把另一个方案交给它查漏补缺。方案定了再实施。如果由 Fable 实施，他通常加一句：

  > 按照方案完整实施，注意你的职责是编排设计和验收，具体执行让 opus subagent 去做

  他说这样可以节约一点成本。同日另一条回复里他也说「Fable 编程任务比 Astra 强很多」[帖](https://x.com/dotey/status/2132334038149214226)。
- **跨 Session 交接**：
  - Codex：在 Session 上点邮件图标、Copy deeplink，把链接发给新 Session，无论哪个 Agent 都能正常读取对话内容。
  - Claude：把 Session 在任务列表里的名字复制出来，让 Agent 自己去找：「Claude code 有一个 Session “【Session 在列表的名字】”，你读取一下」。他请有更好办法的人告知。
  - 或者让 Agent 自己写交接文档：「把你手头的任务写一个 Handoff 文档交接一下，我要交给另一个 Agent，确保它能从你没做完的地方接手，能快速了解上下文。」

## 评论区里的补充与不同意见

- @ValarMind 说日常任务没有那么多异步并行交付，做 ADE 只会分散专注度；宝玉回复：不需要 ADE 也可以异步并行，「无非就是多用几台电脑或者多开几个 worktree」[帖](https://x.com/dotey/status/2132335181377720360)。
- @huiskylabs 推荐 ADE（如 @orca_build），说可以把对各家模型的使用习惯开个 bot 代理，由 bot 按任务开不同模型的 Session；宝玉回复：能理解有人喜欢这么用，「不过我更愿意自己根据任务选模型和 agent」[帖](https://x.com/dotey/status/2132353237235716336)。
- @Toronto_Han 说宝玉的这些需求用 ADE 加 pstack 会更方便；宝玉回复「我不觉得」[帖](https://x.com/dotey/status/2132498428106006795)。
- @ErwinWu000 说 Claude、Codex 和 AntiGravity 都可以用 @ 找到不同 Session；宝玉回复「感谢，跨 Harness 的话就麻烦一些」[帖](https://x.com/dotey/status/2132376649090191603)。
- @wey_gu 推荐 @NowledgeMem，说 hand over、切换 AI、切换账号、换电脑都会顺滑；宝玉回复「很早就听说 @NowledgeMem 的厉害，有机会试试」[帖](https://x.com/dotey/status/2132362790601916851)。
- @Gekkof91 问一般用什么思考程度，persist 还是 exhigh；宝玉回复「persist 为主，怕它偷懒」[帖](https://x.com/dotey/status/2132486999516803347)。
- 其他读者的做法（未验证）：@yuwenthf 说用 magpie 按名称找 Claude Session；@LiPeng2006 说跟旧会话说「开个新会话做 xxx」，旧会话会整理交接信息并建好新会话；@Suchuanyi 提醒交接文档要写清哪些决定已经拍板、动过哪些文件、哪些只是试过没成，否则接手的 Agent 容易把「打算做」当成「已经定了」。

## 为何值得记

这是一份可直接复用的个人工作流：官方桌面端为主，复杂任务让两个强模型各出方案再互查，实施阶段让强模型只负责编排和验收、把执行交给更便宜的子 Agent，跨会话用 deeplink、Session 名或 Handoff 文档交接。对是否需要 ADE 的争论，也记录了宝玉「自己按任务选模型」的立场。
