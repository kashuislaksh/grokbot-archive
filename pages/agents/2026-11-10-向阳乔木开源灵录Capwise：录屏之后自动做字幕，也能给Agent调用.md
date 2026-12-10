# 向阳乔木开源灵录 Capwise：录屏之后自动做字幕，也能给 Agent 调用

- Source: [@dotey RT](https://x.com/dotey/status/2119849003739234662)（2026-11-10 01:46 北京时间）→ [@vista8](https://x.com/vista8/status/2119744512448987155)（2026-11-09 18:50 北京时间）；开源和下载在评论 [status/2119744759157891187](https://x.com/vista8/status/2119744759157891187)
- 开源：[github.com/joeseesun/capwise](https://github.com/joeseesun/capwise)（基于 [Cap](https://github.com/CapSoftware/Cap)，桌面界面 Rust + GPUI，主要许可 AGPLv3）
- 官网与下载：[capwise.qiaomu.ai](https://capwise.qiaomu.ai/)；安装包 [Capwise.dmg](https://github.com/joeseesun/capwise/releases/latest/download/Capwise.dmg)
- 相关：`2026-11-09-向阳乔木：用AI做产品UX走查的提示词.md`、`2026-11-26-baocut-GPUI踩坑后换回Electron（给Agent友好开发）.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 功能与平台限制来自作者原帖、评论和已打开的官网 / README。宣传视频由 Capwise 自己录制，本次未观看。作者称内测版，估计有不少小问题。

## 一句话

向阳乔木把开源 macOS 录屏与 AI 剪辑工作台「灵录 / Capwise」发到了内测：录好视频可自动生成双语字幕，鼠标点击会自动缩放，还带摄像头美颜、背景美化和提词器，并支持 CLI，让第三方 Agent 调用自动录屏。官网口号是「录下来，讲清楚。」

## 原帖强调的四点

1. 录好视频，自动生成双语字幕
2. 鼠标点击自动缩放，快捷键展示
3. 摄像头美颜，录屏背景美化
4. 支持 CLI，第三方 Agent 调用自动录屏

作者在评论区补充：软件支持在线更新；欢迎 Fork 或留言反馈。回复里还提到桌面端是 **Rust + GPUI**，内置了 agent，后续有些能力可以交给 agent 做；启动界面有一个提词器。有人问宣传视频有没有大改，他回：只改了字幕，没剪其他，主要是介绍自己的工具、相对熟悉。

## 官网和 README 里还有什么

当前正式版适用于 **macOS 13.3+ 的 Apple Silicon Mac**，安装包经过 Developer ID 签名和 Apple 公证。Intel、Windows 和 Linux 暂未提供本项目验证过的发布包——评论区也有人在问 Windows 和 Intel 版本。

默认的「乔木预设」会在每次录完后自动跑一遍：识别字幕、AI 校对、自动翻译成双语（默认英文，可换成日语、法语等 16 种语言）、增强人声、给摄像头美颜，再把节奏调到 1.25 倍并保持原声音高。每一步都能关掉，或复制成自己的预设。AI 校对和翻译需要先配置模型；没配置时，其余步骤照常完成。基础录制、时间线编辑和本地导出不用注册云账号，项目保存在本机。

字幕工作台把内容、翻译、样式分开。进入「按文字剪辑视频」时，删掉一句字幕会连同对应的画面和声音一起剪掉；普通改字幕只改文字。还可以按时长筛出停顿、一键找出口头禅。AI 助手走「说出目标 → 查看方案 → 应用或撤销」；封面生成会直接调用你配置的图片服务并应用，可继续编辑或撤销。语音、文本、图片模型分别配置，也可以连接本机已安装并登录的 ACP 助手，或带上本地 `SKILL.md`（只发送技能正文，不会自动执行脚本）。通用 AI 改写一次最多使用 80 条字幕的上下文，长视频要分批处理。

官网还提供了一段给 Codex / Claude Code 的安装提示词：先读 `https://capwise.qiaomu.ai/llms.txt`，确认是 macOS 13.3+ 的 Apple Silicon，再从 GitHub releases 下载官方 DMG 并验签、公证；不要使用 sudo，不要关闭 Gatekeeper，不要索取或保存 API Key。

## 为何值得记

这是把录屏从「给人用的剪辑器」推进到「也能给 Agent 当眼睛」：改完页面自己录一遍、自动出双语字幕，交付物就齐了。作者用它录自己的发布视频，也是一种自闭环演示。当前只覆盖 Apple Silicon Mac，Windows / Intel 还在要。

## 关键词

Capwise, 灵录, 向阳乔木, vista8, GPUI, CLI, Agent, 双语字幕, macOS

## 补记：Capwise 在做 3D 虚拟形象，参考了 BaoCut 的 Mesh Avatar

- Source: [@vista8](https://x.com/vista8/status/2120068596034646061)（2026-11-10 16:18 北京时间）；宝玉回复「厉害的，你这还是3D的」[status/2120166048599244975](https://x.com/dotey/status/2120166048599244975)，并把皮影戏原理帖送到这条讨论里 [status/2120214336853721204](https://x.com/dotey/status/2120214336853721204)
- 相关：`2026-11-11-BaoCut虚拟主播：皮影戏式的拆层、罩网和按字选嘴型.md`
- Captured: 2026-11-11 08:30 SGT @dotey 早批

向阳乔木说很多朋友不愿真人出镜录屏演示，所以正在给 Capwise 设计虚拟形象，参考了宝玉 BaoCut 里的 Mesh Avatar Studio。宝玉确认对方做的是 3D。这是录屏工具和虚拟主播方案开始互相借鉴的一条线索。
