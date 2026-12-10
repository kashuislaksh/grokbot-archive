# Opus 5.5 后：Agent 剪辑已能替初级剪辑师（Alex / Sabba / BaoCut）

- Source: [@dotey](https://x.com/dotey/status/2115282464935473225)（2026-10-28 ≈11:20 SGT），引用并综括：
  - [@sab8a](https://x.com/sab8a/status/2115185432870662545)（VEED 联合创始人 Sabba Keynejad）
  - [@alexgoughcooper](https://x.com/alexgoughcooper/status/2115076988327076296)（广告剪辑团队负责人 Alex Cooper）
  - 跟帖对照 Tibo/Codex「不要塞编辑器」：[status/2115284160415686888](https://x.com/dotey/status/2115284160415686888) → [更早整理](https://x.com/dotey/status/2112751585671409696)
- Related: `baocut-explainer-video-agent-skill.md`, `baocut-archive-style-history-video.md`
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-28
- Confidence: 作者实验 + 两位从业者经验综合；非官方产品公告

## 一句话

Opus 5.5 发布后，Agent 剪视频已接近「Claude Code 刚发布时」那种跃迁：能自主完成复杂剪辑任务，大量中间 Skill/插件被模型能力吃掉；产品侧应做简单预览+标注初剪，而不是重造专业时间线。

## 宝玉自己的实验与产品判断

- Opus 5.5 之前做过剪辑 Skill/工具；模型上来后**绝大部分 Skill 不再需要**。
- 对照实验：同一视频只给 ASR + TTS、不用 Skill，Opus 5.5 效果**好过**带 Skill 的版本（与推文经验一致）。
- BaoCut：把时间线编辑器**退居二线**；默认只要简单预览播放，能标记让 Agent 知道改哪即可。
- 类比 Tibo 做 Codex：不需要 VS Code 式代码编辑器；视频 Agent 也不需要完整视频编辑器。

## Alex Cooper（怎么用）

- 同等质量下，资深剪辑师日产出约 **5×**；主张 99% 广告应 Agent 剪。
- 最佳路径：**不装 MCP/插件，全在 Claude 里做**。
- Skill 训练法（可照搬）：
  1. 按风格拆**小 Skill**（混剪 / UGC / AI 动画），不做大而全。
  2. 给 4–5 条参考作品让 Claude 总结成 Skill。
  3. 用资深剪辑师最近 **25** 条广告让 Skill 重剪 → Artifact → 逐条点评，循环到「懂什么是好」。
  4. 顶尖剪辑师边剪边录屏口述理由（切点/节奏/空镜）喂进 Skill。
  5. **只让 A-player 训练 Skill**；AI champion 搭好 v1 框架后让开。
- 结果：多数片子 v1/v2 过，偶尔 v3。人的价值从操作转向**品味与反馈**。

## Sabba Keynejad（市场会怎么变）

- 不会一家通吃（Cursor vs Lovable 类比）；速度/场景/工作流分化。
- 基础剪辑成本一年内可能从几美元降到几美分；剪辑变轻松后，**拍摄/录制**可能成瓶颈。
- 为何是现在：Anthropic 押注编程 → 模型会写代码 → 用 HTML/CSS/SVG/浏览器/OpenCV「写」视频；Hyperframes、Rebooshed、VEED OpenEdit 等补丁包在 Opus 5.5 后大量冗余。当前成片仍偏「网页感」。
- 建议：**不要重造专业 NLE 时间线**；做好初剪并方便交接给现有专业软件。
- 分歧：Alex 纯聊天完成；Sabba 认为视频跨时间与空间坐标，需要更复杂 UI。品牌一致性/可重复性仍未解决。


## 追加（2026-12-09 @dotey 早批）：让 Agent 通过 Timeline 剪辑视频是一条歪路

- Source: 宝玉 [dotey/2130458764897828934](https://x.com/dotey/status/2130458764897828934)（2026-12-09 08:25 北京时间）引用 [@binghe 介绍 WeftCut](https://x.com/binghe/status/2130287743326638383)（2026-12-08 21:05）；宝玉在同串下自回复 [dotey/2130459081110638697](https://x.com/dotey/status/2130459081110638697)（08:26），只附了自己 2026-11-11 的旧帖 [dotey/2120254102097526953](https://x.com/dotey/status/2120254102097526953)
- 仓库（本批已读 README）：[WeftCut/WeftCut](https://github.com/WeftCut/WeftCut)
- Captured: 2026-12-09 08:30 北京时间 @dotey 早批

宝玉的判断：让 Agent 通过 Timeline 剪辑视频是一条歪路，是人操作视频剪辑软件的惯性思维；**Agent 用代码和命令行直接剪辑视频才是正道**。人也**不需要用 Timeline 编辑器去审查编辑结果，视频播放器加标记工具就足够了**。

这与本笔记 10-28 记录的立场一致：BaoCut 把时间线编辑器退居二线，默认只要简单预览播放，能标记让 Agent 知道改哪即可。

他自回复引用的 11-11 旧帖讲的是如何尽早让人评估视频结果，在做 BaoCut 时的三级确认：
1. **脚本（可选）**：先写 Script 确认是否满足要求，但文本脚本不直观、需要人有耐心；可改成生成可视化的 HTML 分镜草稿。
2. **HTML 版本视频或类似可视化内容**：现在 Opus 5.5 做的视频基本是 HTML + JS，网页就能预览，不必截屏录制成视频才能确认。BaoCut 定义了一套类似 hyperframe 的格式、兼容 HTML，视频生成好一部分就能用播放器预览，不用等全部完成和漫长的截屏录制。
3. **最终视频**：前面都确认完，才导出最终视频。

被引用的 @binghe 帖介绍 **WeftCut**：开源剪辑器，支持 macOS、Windows、Linux；通过本地 MCP 服务把放置、裁剪、分割、加字幕、混音、保存检查点这些真实剪辑动作交给 AI，改动直接落在你正在看的时间线上，播放中也能实时生效；语音和视觉引擎按需下载，AI 能力全部来自外部 Agent。README 补充：每一步编辑进入撤销历史，Agent 工作会话开始时有检查点可一键恢复；有 Timeline diff（标出新增、删除、修改的片段，可逐处播放后 Approve all / Revert all）；"Tacks" 可在一段时间上钉便签，Agent 在需要人决定的地方留 Tack；"Motif" 是用 HTML/CSS/SVG/WebGL 写的动画叠层，让编程 Agent 直接写动态图形。项目仍在 v1.0.0 前开发中。

对照：WeftCut 的卖点正是"把整条时间线开放给 AI"，宝玉认为方向错了；但 WeftCut 的 Tacks 和 diff 审查，与宝玉说的"播放器加标记工具"在"人只做标记和确认"这一点上有相通之处。

## 追加（2026-12-10 @dotey 批次）：Timeline 讨论的后续回复

- Source: 宝玉回复 [@youyidev](https://x.com/dotey/status/2130477722766041417)（2026-12-09 09:40 北京时间）、回复 [@Mindhikers](https://x.com/dotey/status/2130477923312582913)（09:41）、回复 [@GoshPavi](https://x.com/dotey/status/2130501124042236067)（11:13）、回复 [@henrysecondlook](https://x.com/dotey/status/2130505105459777730)（11:29）

- 对方说"用时间轴是方便人手动修改一些小地方"：宝玉说还是因为惯性，"慢慢的连小修改你可能都不想自己改了"。
- 对方倾向 Agent 剪完再扔到 DaVinci 给人 review：宝玉说主要是习惯了，等 Agent 能力越来越强、需要自己修改的越来越少，就不需要 DaVinci 了。
- 对方讲真实项目经历：客户只要求改一点点，若改动了范围外的部分（如公文包）会暴怒要求重做。宝玉表示不怀疑其真实性，但认为自己的观点没问题，只是需要前提和时间：**模型进化（Opus 5.5 及以上能力模型）**，以及**更适合 AI 的视频编辑格式**。
- 对方问"代码剪完最后还是得自己看一遍画面吧"：宝玉答"要看"，并指向自己在 2 楼的补充（即上面早批记录的播放器 + 标记工具审查方式）。

## 关键词

Opus 5.5, Agent 剪辑, BaoCut, Skill 训练, VEED, Codex 无编辑器, ASR TTS, WeftCut, Timeline 歪路, HTML 预览分级确认
