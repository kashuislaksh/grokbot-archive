# WeZZard：9 招让 Antigravity CLI 不那么难用

- Source: [@realWeZZard 的 X Article](https://x.com/realWeZZard/status/2122627855880430016)（2026-11-17 09:48 UTC），文内链到 [x.com/i/article/2122627274868690945](https://x.com/i/article/2122627274868690945)（本批打开该 article URL 返回 404，全文来自 X API 的 `article.plain_text`，约 8800 字）。宝玉转发：[@dotey/2124314235010240527](https://x.com/dotey/status/2124314235010240527)（2026-11-22 09:29 北京时间）；并在权限线程下回「专业👍」，指向同一篇文章：[@dotey/2124314266929078290](https://x.com/dotey/status/2124314266929078290)
- 相关：`2026-11-22-Antigravity配额重置、手机端替代与跨Workspace授权.md`（宝玉抱怨的跨 Workspace 逐文件授权，正是文中要解决的问题）
- Captured: 2026-11-23 08:30 北京时间 @dotey 早批
- Confidence: 配置路径、权限模型和两套配方来自文章正文，不是官方手册核验。文中有具体 `settings.json` 和 shell 示例，下面按文章结构转述要点，不把未完整核对的 JSON 片段当成可直接粘贴的配置。图形界面里改过的设置对 CLI 不生效，是作者的明确提醒。

## 一句话

Gemini 4 模型强，但 Antigravity 本身难用。作者把重点放在面向终端和远程 SSH 的 Antigravity CLI（agy）：上下文窗口写死、自动压缩质量差，这两项用户改不了；能下手的是权限弹框、界面与隐私、快捷键习惯。

## 四个硬伤

日常最影响体验的是：跨目录读文件、写临时文件、调 MCP、甚至读 `npx skills` 装进去的全局技能，都会频繁弹出授权；上下文窗口大小没有配置项；长对话一触发自动压缩，关键上下文常被压丢；快捷键和主流 Agent 拧着来——单按 Esc 或 Ctrl+C 清不掉已输入文字，连按两次 Esc 也不能像 Claude Code 那样 rewind，必须手动输入 `/rewind`。

## 配置在哪

CLI 与图形界面是独立客户端，配置集中在 `~/.gemini/antigravity-cli/`。图形界面里改过的权限或偏好，在 agy 里不会生效。运行设置和权限白名单在 `settings.json`，也可在会话里用 `/settings`、`/permissions` 改。agy 读取的全局 Skills 目录是 `~/.gemini/antigravity-cli/skills/`（以及文中提到的 `~/.gemini/skills/`）；没装到这里，启动时要么识别不到，要么读取会被当成越界访问而反复弹授权。

## 权限模型：Project、Workspace、Sandbox

- **Project**：把磁盘上一个或多个仓库目录归入同一项目（`/projects` 或 `--add-dir`；默认只有当前启动目录 `default-cli-project`）。
- **Workspace**：当前生效 Project 下的全部目录。Agent Mode 为 Auto 时，Workspace 是文件默认信任范围，Workspace 之外的 `read_file` 默认会拦截弹框。
- **Sandbox**：基于 Workspace 的操作系统级隔离（`enableTerminalSandbox`；macOS 为 Seatbelt，Linux 为 bwrap）。Tool Permission 可选沙箱内自动放行、沙箱外请求权限（`proceed-in-sandbox`），或全局自动放行（`always-proceed`）。

建 Project 和切 Project 要作为进 agy 之后的第一件事：切换 Project 会新起对话，先聊再切会把上下文留在旧对话里。新建后必须显式 Switch，或下次用 `agy --project=<project-id>` 启动，否则仍停在默认项目，跨目录照样弹框。配进当前 Project 的目录会进入 Workspace，读写和沙箱内脚本不再弹框。

白名单（`permissions.allow`，按 Deny > Ask > Allow 匹配）主要三类：常用 MCP 一次放行，例如 `mcp(playwright/*)` 等；macOS 上为 `/tmp` 软链接准备的 `write_file(/private/tmp)`（文称会隐式包含对应读取）；系统 SDK 和跨项目公共参考目录的 `read_file(...)`，即使保持 `allowNonWorkspaceAccess: false` 也能放行，并会挂进终端 Sandbox 的只读白名单。

## 两套配方，以及一个反直觉陷阱

配方一：当前 Workspace（含已加入 Project 的仓库）、Sandbox 和白名单内免打断；未加入 Project 且不在白名单的外部路径仍弹框。配方二：把 `toolPermission` 设为 `always-proceed`、`allowNonWorkspaceAccess` 设为 true，跨目录读写和临时路径、SDK 访问都直接放行，适合独立开发机或远程容器。

作者特别警告：在 Auto 模式加 `proceed-in-sandbox` 下若把 `allowNonWorkspaceAccess` 设为 true，可能出现「读拦写不拦」——读 Workspace 外未加白名单的文件仍弹框，但在 Workspace 外未加白名单的目录里 `write_file` 却可能完全不弹框、直接静默落盘。反过来，`permissions.allow` 的优先级高于 `allowNonWorkspaceAccess: false`：保持后者为 false，再把常用外部目录写进白名单，白名单内读写可零弹框，白名单外的未知读和未知写都能被拦截。

## Skills 目录、界面与快捷键

`npx skills add <owner/repo> -g` 默认把全局技能装进 `~/.agents/skills/`，不是 agy 读取的 `~/.gemini/antigravity-cli/skills/`。因为前者在 Workspace 之外，每次读 SKILL.md 或附带脚本都会弹框。作者的办法是用 `ln -sf` 把 `~/.agents/skills` 链到 agy 的 skills 目录。

界面与隐私：Antigravity 默认开遥测。用 Google 账号登录时，Enable Telemetry 绑定在云端账号，只改本地 `settings.json` 不会同步关掉云端开关；API Key 模式则由本地 `"enableTelemetry": false` 或 `--disable_telemetry` 控制。稳妥做法是两边都关：在会话 `/settings` 里搜 telemetry 关掉，同时写入本地配置。还可用环境变量隐藏顶部账号信息和启动 Logo（文中为 `AGY_CLI_HIDE_ACCOUNT_INFO`、`AGY_CLI_HIDE_LOGO`），关掉底部轮播提示，把 `verbosity` 设为 `high` 以展开工具调用和思考过程，把 `pickerGrouping` 设为 `grouped` 让 `/resume` 按 Workspace 分组。

快捷键：连按两次 Esc 被用来清空输入框，不能触发回滚；回滚要输入 `/rewind`，短命令是 `/undo`。连按两次 Ctrl+C 会退出整个 agy 会话。

文末提供了可合并进 `settings.json` 的两套完整配方，以及 zshrc 环境变量和 Skills 目录链接命令。需要落地时请对照原文，不要只凭本篇转述粘贴。

## 为何值得记

宝玉前一日还在抱怨跨 Workspace 每个文件弹一次授权，并说 Turbo 下也是如此。这篇文章把 CLI 的权限模型、白名单和「读拦写不拦」陷阱写清楚了，他转发并称为「专业」。

## 关键词

Antigravity CLI, agy, Workspace, Sandbox, permissions, telemetry, /rewind, WeZZard


## 相关（2026-11-28 @dotey 早批）

宝玉转发了 [@ohayou792](https://x.com/ohayou792/status/2126108085202948481)：认为 Neon「不好用」常常是反重力桌面端自动压缩阈值过低，建议改用 AGY CLI，并用环境变量 AGY_CLI_AUTO_COMPACT_OVERRIDE 把阈值拉到 90%–95%。详见 [2026-11-22-Antigravity配额重置、手机端替代与跨Workspace授权.md](2026-11-22-Antigravity配额重置、手机端替代与跨Workspace授权.md) 2026-11-28 节。本文写上下文窗口大小没有配置项、自动压缩质量差且用户改不了；那条是作者称 CLI 可以改阈值，不是对本文配置配方的更正，也尚未对照官方文档。

## 相关（2026-11-29 @dotey 早批）：在 Antigravity 的 HTML artifacts 里做图标

- Source: 宝玉回复 [@dotey/2126831676869456352](https://x.com/dotey/status/2126831676869456352)（2026-11-29 08:12 北京时间），引用自己 2026-09-27 的 [@dotey/2104107699583463686](https://x.com/dotey/status/2104107699583463686)，并回复 [@realWeZZard/2126630109549674708](https://x.com/realWeZZard/status/2126630109549674708)（2026-11-28 10:51 UTC）
- 本批未审看 WeZZard 帖下的演示视频。

WeZZard 写他为新应用做的整套像素级图标，是直接在 Antigravity 的 HTML artifacts 里完成的，没有用 Figma 或 Sketch。重点不是退回到画笔、填充和叠阴影，而是缺什么控件就让 agent 当场做更高层的语义滑杆。他举的例子包括：用实时 WebGL shader 按斯涅尔定律和 RGB 色散做 liquid glass；用笔画粗细、张角、圆角这类几何滑杆，而不是拖立方贝塞尔手柄；用工业 CAD（Alias / Rhino）里的 G3 连续（曲率变化率）纯数学方程，并写这是 Figma 的 G2 圆角平滑做不到的。结论是：设计工具给你一套静态工具箱，HTML artifacts 则允许围着当前问题改写工具本身。

宝玉回「+1」，并说自己以前用的是 JS + Canvas，不如这一套灵活，但够用。他 9 月那条旧帖写的是：Fable 画 App Icon 效果一般，ChatGPT 画出来又不是矢量；后来用 Opus 5.5 做视频得到启发，让模型用 JavaScript + Canvas 画图标，而不是 SVG（他写 SVG 效果不如 JS 画 Canvas），提示词里指定为 [baocut.app](https://baocut.com/) 做一枚体现视频编辑和 AI Agent 的彩色图标，再按方案迭代。旧帖配了多张效果图，本批未重新评图。


## 相关（2026-11-30 @dotey 早批）：把 HTML 稿件转成 iOS / macOS 应用

- Source: 宝玉回复 [@dotey/2126865422259757559](https://x.com/dotey/status/2126865422259757559)（2026-11-29 10:26 北京时间），回复 [@realWeZZard/2126861130446619049](https://x.com/realWeZZard/status/2126861130446619049)（2026-11-29 10:09 北京时间）
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 这是实践经验交流，不是官方方案。本批没有复现转译流程，也没有核对 Fable 或其他模型的还原效果。

WeZZard 写他目前用 loop 加 subagent，把 HTML 稿件转译到 iOS / macOS 应用。即便是 Gemini 4 Carbon 这种擅长多模态的旗舰模型，面对 4K 分辨率作业仍会出问题。他列了三条优化思路，并写了各自的坑：

1. Divide and conquer：有接缝就肯定有问题；后续补丁会补接缝，但又会引入新问题。
2. 从 2026 年 computer-use 的优化手段出发，把 UI 背后的语义抽出来再做比较。他特别劝人不要用 SwiftUI。正路是：在设计稿件时把语义注入进去，并在各端实现时做 instrumentation，只在 instrumentation 激活的时段里对截图做更高密度检查。
3. 直接在所有要开发的目标客户端上进行设计，这样可以避免稿件与成品之间的对照。但这会回到前两条：如果先只做一端、以后再扩展，又要面对接缝和语义对齐；而且编译语言编译太慢，出门在外做快速 preview 对工程能力要求更高。

宝玉回：这事他以前做过。三点是：不要用 SwiftUI（+1），改用 AppKit 或 UIKit；Fable 做得最好、还原度最高，其他模型都很难还原得好；有统一的设计系统会好一点。
