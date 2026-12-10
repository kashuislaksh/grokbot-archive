# OpenAI dot：同一个助理可以连上你的好几台电脑

- Source: [@dotey](https://x.com/dotey/status/2119898580131725439)（2026-11-10 05:03 北京时间）引用 [@OpenAIDevs](https://x.com/OpenAIDevs/status/2119883176726409645)（2026-11-10 04:01 北京时间）
- 官方说明：[Connect computers and apps to your dot](https://learn.chatgpt.com/docs/dots/computers-and-apps)
- 相关：`2026-10-21-Claude-Duet上线，与Grok-Bot-Muse-Dots对照.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 产品规则综合宝玉长帖与官方文档；未观看 OpenAI 演示视频。

## 一句话

OpenAI 给常驻助理 dot 加了多机连接：同一个 dot 可以连上你的好几台电脑，每个任务由你指定用哪一台。它可以把活派到一台专门的机器上构建和测试，不占你手上正在写代码的那台。

## dot 是什么

dot 是 OpenAI 9 月底在 DevDay 上发布的常驻 AI 助理，住在云端，有自己的云电脑和浏览器。你关了电脑它照样干活，在 ChatGPT、Slack、Teams 里都能给它发消息。之前就能连一台自己的电脑，用这台电脑上的文件、代码和软件；现在能连多台。

OpenAI 开发者账号举了三个例子：在第二台 Mac 的 Xcode 里测一处改动并截图；在笔记本和一台装着旧版 SDK 的机器上跑同一个测试、对比结果；在第二台电脑上把一套操作流程点一遍、记下哪一步出错，同时你自己的屏幕和鼠标仍可用来修 bug。

在连上的电脑上，dot 会新建 Codex 或 ChatGPT Work 的本地任务，也能接着做那台电脑上已有的 Codex 任务。任务在云端统一管，用的是那台电脑上的文件和工具。每个线程一次只用一台电脑；想让几台电脑各干各的，就让 dot 每台开一个线程。已经开始的任务，不会因为你换了选中的电脑跟着搬过去。

## 谁能用、怎么连

dot 正逐步向 ChatGPT Pro 各档和 Business Premium 用户开放。Pro 用户要年满 18 岁，欧洲经济区、英国、瑞士暂时用不了。Enterprise、Edu、Healthcare 目前要管理员开通，**11 月 18 日**起默认打开，除非企业选择关闭。

跟 dot 聊天不占 ChatGPT 的用量额度，它派给 Codex、Work 的任务照常算这两个产品的额度。

连电脑的步骤：在要连的那台电脑上打开 ChatGPT 应用，进入 dot 的资料页，在 “Computers” 下找到这台电脑，点 Allow，再点 Allow access 确认。连第二台，就到第二台电脑上再做一遍。连上后一直有效，但 dot 用它的时候，那台电脑得联网、ChatGPT 应用得开着。显示 Offline 只是暂时用不了，要彻底断开得点 Revoke access。这个授权和把电脑连到 Codex、开启 Work Sync 是分开的，光开那两个，dot 碰不到你的电脑。

官方文档还写了云电脑本身：打开电脑并不等于接管，要点 Take over 才能用它的鼠标和键盘，再 Return control 交还给 dot。云浏览器有自己的登录状态，不会继承你本机浏览器的登录；网站若屏蔽云浏览器，可以让 dot 改到已连接的本地电脑上另开一个本地任务，云端会话不会带过去。桌面端还在向 Pro / Business Premium / Enterprise 滚动推出页面和文件批注，用来标出希望它处理的那一块。

## 跟 Claude Duet、Grok Bot 比

宝玉的对照：Anthropic 对标产品是 10 月 21 日发布的 Claude Duet（研究预览，美国 Pro、Max、Ultra 排队试用），也有自己的云端虚拟机和浏览器，靠 6000 多个连接器和插件，在笔记本和手机关着时也能干活。Duet 的官方介绍里没提连接你自己的电脑；官方还说 Duet 暂时没法让你看它的浏览器，而 dot 可以打开云电脑并 Take over。想让 Claude 用你电脑上的东西，目前得走 Claude Code 的 Projects（公测，面向 Pro、Max、Ultra）远程控制，而且围绕的是代码仓库。

xAI 的 Grok Bot 在连本地电脑这件事上跟 dot 最像：所有 Bot 共用一台云电脑，你允许后也能在你的电脑上执行命令，每台连上的电脑单独设置，默认每条命令都要你批准。它还能让云电脑的网络流量从你的电脑走，网站看到的是你电脑的 IP。dot 遇到屏蔽云服务器的网站，办法是到你连上的电脑上另开一个本地任务。

## 为何值得记

常驻云端助理开始从「一台云电脑 + 可选连你自己的一台机器」变成可调度的多机工作区，和本地 Codex / Work 任务打通。这是和 Claude Duet、Grok Bot 对比时最具体的差异之一：Duet 还没强调连本机，Grok Bot 则在本机命令批准和出口 IP 上更细。

## 关键词

OpenAI, dot, Codex, ChatGPT Work, 多机, Claude Duet, Grok Bot
