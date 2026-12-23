# baoyu-design v2：本地跑 Claude Design / Slides / Dashboard（不绑 Artifacts）

- Source: [@dotey](https://x.com/dotey/status/2115667965328977920)（2026-10-29 ≈12:52 SGT）及同线程跟帖
- Repo: [JimLiu/baoyu-design](https://github.com/jimliu/baoyu-design)（MIT）
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-29

## 一句话

把 Claude Design、Claude Slides、Claude Dashboard（及 Design System）完整移植成可装进任意本地 Agent 的 Skill，体验接近官网 Artifacts，但不再依赖 Claude Artifacts；任意模型都能跑，推荐 Opus 5.5。

## 发布要点（宝玉原帖）

- v2 覆盖：Claude Design、Claude Slides、Claude Dashboard；与原版几乎一致，**暂无评论功能**。
- 可跑在 Cursor / Claude Code / Codex 等任意 Agent、任意模型。
- 完全开源；演示视频见原帖。

## 仓库里的 Skills

| Skill | 产物 | 本地编辑器 |
|---|---|---|
| `baoyu-design` | 自包含 HTML（mockup / 原型 / wireframe / landing / deck）到 `designs/<project>/` | Agent 浏览器预览，点选改 |
| `claude-slides` | `deck.json` + 每页 HTML | 演示、改字、拖拽；导出 PDF / HTML / **可编辑 PPTX** |
| `claude-design` | `canvas.json` + `.dc.html` artboard | 画布并排、播原型；导出 HTML / PDF / PNG |
| `claude-design-system` | tokens、品牌 README、组件预览、字体与资源 | 编辑色板/字体/组件；可被 decks/canvases 安装 |
| `claude-dashboard` | CSV/TSV/JSON 数据集 + 图表页 | 实时图表、Sources 追溯到行 |

安装（README）：`npx skills add JimLiu/baoyu-design`（可 `-g` 或 `--agent cursor|claude-code|codex`）。编辑器依赖 Node 20+（Dashboard 要 22+）。

## 线程演示与能力细节

1. [Dashboard 本地效果](https://x.com/dotey/status/2115668443156332916) → skill 文档：[claude-dashboard/SKILL.md](https://github.com/JimLiu/baoyu-design/blob/main/skills/claude-dashboard/SKILL.md)
2. [Claude Slides 跑在 Codex](https://x.com/dotey/status/2115669385801064608)：内置编辑器可改；可导出可编辑 PPTX。
3. [Design System skill](https://x.com/dotey/status/2115670025680130113)：导入设计系统，保持风格一致（回应「太 Claude 默认风」：换设计系统即可）。
4. [本地 Claude Design](https://x.com/dotey/status/2115671624280420856)：与项目文件同目录，免 Artifacts↔本地互导；内置编辑器与 Agent 双向同步；导出 PDF / HTML / PNG；可多屏尺寸预览。

## 作者答疑（同日）

- 效果取决于模型，**推荐 Opus 5.5**（[status/2115679023560876535](https://x.com/dotey/status/2115679023560876535)）。
- 默认 Claude 风：换设计系统；评论里演示站「一点影子都没有」（[status/2115679166104227853](https://x.com/dotey/status/2115679166104227853)）。
- 国产模型跑 Slides：可试 **GLM**（[status/2115707199632597158](https://x.com/dotey/status/2115707199632597158)）；另回「国产模型还好」。
- 评论功能：Agent 没接口不好办，后续再想办法（[status/2115688427949576450](https://x.com/dotey/status/2115688427949576450)）。
- 配合 Opus 5.5 本地跑 Design 效果最佳（回 [@xDinoDeer](https://x.com/dotey/status/2115672476558725392)）。

## 与既有笔记关系

- 省 Token 的「网站出稿→本地 HTML」路径见 `2026-10-23-Claude-Design省Token：导出HTML，交给本地Claude.md`；本条是 Skill 化、多 Artifact 类型、任意 Agent 的正式开源方案。
- 设计系统对抗默认 AI 风见 `2026-10-20-做前端时先导入设计系统，避免默认AI风（shadcn同质化）.md`。
- BaoCut 里更早的 Design 集成见 `2026-10-23-baocut会话里接入Design-Design-System（commit.md`（产品内嵌）；本仓是独立 Skill 包。

## 关键词

baoyu-design, Claude Design, Claude Slides, Claude Dashboard, Design System, Agent Skill, Opus 5.5, Codex, PPTX, Artifacts

## 追加（2026-10-29 晚 SGT 跟帖）
- **升级注意**：直接 `npx skills update` 不行，需改用新 Skill 名：`claude-design-system`（设计系统，做设计先用它导入/制作，不要省）、`claude-design`、`claude-slides`、`claude-dashboard`。[来源](https://x.com/dotey/status/2115806466825453782)
- 有人问能否复刻 Claude 审美、换模型能否一样：宝玉答「不能，取决于模型能力」，但先导入设计系统会好很多；审美「主要靠模型」。[1](https://x.com/dotey/status/2115801589231337619) [2](https://x.com/dotey/status/2115831036114587772)
- 用户反馈：workbuddy + baoyu-design + Kiro Opus5.5 直出原型可用（[huqinyiyayuguan](https://x.com/huqinyiyayuguan/status/2115848673917833667)）；Alma + DeepSeek-V4.1 Flash 做落地页审美明显提升（[Tomyu_2034](https://x.com/Tomyu_2034/status/2115736993489465731)）。宝玉建议先用 `claude-design-system` 建设计系统。
- 提示词来源思路：用 REA 逆向前端代码，提示词则让模型“做一个同样好的 skill”而非直接逆向，见 `2026-10-23-REA让Agent逆向没有源码的软件（+.md`。[来源](https://x.com/dotey/status/2115808563406708826)
- 宣传视频其实是 Manus 做的（也做了 baocut 版本，最终选 Manus 版）。[来源](https://x.com/dotey/status/2115805163554263475)
- DSH 已支持 skill。[来源](https://x.com/dotey/status/2115803534260097359)

## 追加（2026-10-30 下午 SGT）：v2.1 评论功能 + 命名说明

- **v2.1 评论**：可在设计页、slides 上标记元素并添加评论；Agent 可读评论并可回复；评论与项目数据一并保存，成为项目数据资产的一部分。补上了 v2 发布时明确缺失的评论能力。[来源](https://x.com/dotey/status/2116060639533969759) · 仓库仍为 [JimLiu/baoyu-design](https://github.com/jimliu/baoyu-design)
- **命名争议**：有人质疑「完整移植 Claude Design… 却叫 baoyu-design」。宝玉答：只是因为取 Claude Design 名字就会被下架，仅此而已。[kafkaup](https://x.com/kafkaup/status/2116069440379068466) · [回复](https://x.com/dotey/status/2116071588412248253)

## 追加（2026-10-30 晚～31 凌晨 SGT）：改名说明、dsh 插件、用户反馈

- **改名说明**（回 [@unintended0x](https://x.com/unintended0x/status/2116094255588655140) 问 claude-design vs baoyu-design）：「把它当成本地可以作为 skill 运行的 Claude design 就好；主要是为了避免下架所以我改名了下，因为之前很多 claude code 命名的项目都被下架了，包括 Clawdbot 都要改名 openclaw。」[来源](https://x.com/dotey/status/2116180142036828484)（22:47 SGT）
- 回 [@chaog](https://x.com/chaog/status/2116180659127349519)（提醒删旧 skill 目录防旧版截胡）：「我归档旧版了」。[来源](https://x.com/dotey/status/2116192798194184209)
- 考虑做 **dsh 插件**（评论不能直接发到会话框）：「那必须的；不过不能直接发送到会话框；考虑做个 dsh 插件」。[来源](https://x.com/dotey/status/2116180504034857429)
- 评论功能 ≈ Codex 标注：「差不多」。[来源](https://x.com/dotey/status/2116180784033751229)
- RT [@huqinyiyayuguan](https://x.com/huqinyiyayuguan/status/2116204787436007615)：优化提示词后高保真可交互原型，「baoyu-design 你值得拥有」。[RT](https://x.com/dotey/status/2116210571909415126)
- GPT 配合设计系统还行，但不如 Claude。[来源](https://x.com/dotey/status/2116180376838447571)
- 宣传视频：Manus 做的；或用 Opus 5.5 / Sonnet 5.5 配合其他 agent 也可做。[来源](https://x.com/dotey/status/2116179192060707040)

## 追加（2026-10-31 上午～下午 SGT）：DeepSeek Harness（dsh）插件发布

- **发布**：宝玉做了 DeepSeek Harness 插件，Claude Design 现在可运行在 DeepSeek Harness 上，并能方便地标注、评论修改（414 赞）。[来源](https://x.com/dotey/status/2116336030584574076)（09:06 SGT）· [插件目录](https://github.com/JimLiu/baoyu-design/tree/main/dsh-plugins)
- **README 要点**（[仓库 README](https://github.com/JimLiu/baoyu-design#deepseek-harness-plugins)，应 [@janxin](https://x.com/janxin/status/2116339628362064179) 要求补上，[回复](https://x.com/dotey/status/2116346050676216278)）：四个 npm 包 `dsh-claude-slides`、`dsh-claude-design`、`dsh-claude-design-system`、`dsh-claude-dashboard`，各自带与仓库一致的 skill 和预构建编辑器。安装：DeepSeek Harness 桌面 App → Plugins → Add plugin → 填包名 → Install，重启后新会话里用 `/claude-design` 等；CLI 用 `dsh plugin --profile web add dsh-claude-design`；也可在实验性 Discover 标签加索引源 `https://jimliu.github.io/baoyu-design/dsh-plugins/index.json`。插件模式下评论可直接「Send to agent」，agent 被唤醒、改完并在评论线程回复，评论也以卡片出现在聊天里。
- **为何做插件而非 skill**：skill 也能装，但 skill 不好做与 agent 的交互，比如「把标注评论发给 agent」只有插件能做。[来源](https://x.com/dotey/status/2116363074986766801)
- **写 dsh 插件比想象简单**：把[官方开发文档](https://deepseek-harness.github.io/deepseek-harness/en/develop/basic/)丢给 Opus 5.5 并提出要求即可完成（Harness 插件是导出 `apply(ctx)` 的 TypeScript 模块，基于 cordis 框架）。[来源](https://x.com/dotey/status/2116339235443847533)
- **DeepSeek 4.1 Flash 效果也不错**（截图）。[来源](https://x.com/dotey/status/2116349344714473839)
- **宣传视频制作**：Opus 5.5 做的（[回复](https://x.com/dotey/status/2116345417826795660)）；进一步说明是让 Claude Code + Opus 5.5 自己去截图做视频，配乐用 baocut CLI 调用音乐模型 **YuE2 3B**。[来源](https://x.com/dotey/status/2116431966874542380)（15:27 SGT）
- **提示词还原**：被问 V2 提示词是重写还是复刻，答「一些不太方便说的欺骗技巧，比如让它自己实现一个同样的 skill，但是放心，还原度很高」。[来源](https://x.com/dotey/status/2116356071199498415)
- **多人评论/分享**：[@robaggio](https://x.com/robaggio/status/2116410352212852813) 希望他人也能看页面并评论；宝玉答局域网相对简单、公网不好办，先尝试加上局域网支持。[来源](https://x.com/dotey/status/2116411240620658820)

## 2026-11-01 更新：局域网团队共享

- **上线局域网共享**：设计稿或 slides 做好后可在局域网内分享，生成「内网 IP + 端口」的 URL（注意防火墙设置），同事、老板可直接编辑、评论，并**实时同步**（61 赞、30 收藏）。[来源](https://x.com/dotey/status/2116623097839149231)（11-01 04:07 SGT）；回 [@robaggio](https://x.com/robaggio/status/2116410352212852813) 的需求「加上了」[回复](https://x.com/dotey/status/2116623534172873111)。
- **当前限制**：[@stansKoya](https://x.com/stansKoya) 问能否看到谁改了哪一处；宝玉答目前**只同步最终稿**，没有逐处修改归属，表示会继续完善。[来源](https://x.com/dotey/status/2116690020601852095)（08:33 SGT）
- **思考强度**：日常用 Opus 5.5 时「复杂任务才需要 extra，普通 medium 就够了」。[来源](https://x.com/dotey/status/2116575816662540517)
- **公众号排版**：被问有无公众号排版 skill，宝玉说自己只有 markdown 转公众号格式的工具，并指向 [@op7418](https://x.com/op7418) 可能有专门排版的。[来源](https://x.com/dotey/status/2116575184110932051)

## 追加（2026-11-01 晚 SGT）：v2.6 解决多人同时编辑覆盖
- 11-01 早些时候宝玉承认局域网共享多人改同一页是"后存直接覆盖"。同日 17:00 SGT 前后回复 [@LaoK01249](https://x.com/LaoK01249/status/2116802808565629027)：**v2.6 刚发布**，应已解决覆盖问题，支持**版本回滚、查看谁修改、自动 merge**。[来源](https://x.com/dotey/status/2116817667784843388)
- 回 [@JackHuang47](https://x.com/JackHuang47/status/2116808688149401649)（建议与 playground 技能配合做页面标注）：**当前版本已支持实时修改和多人协作**。[来源](https://x.com/dotey/status/2116817466030747721)

## 追加（2026-11-03 上午～下午 SGT）：Motion 功能

- **发布 Motion**（约 10:23 SGT / 02:23 UTC）：在 Claude Motion 基础上完善**多人协作**与**编辑器**；渲染过程可见（不必等整段视频渲完才预览，Opus 5.5 浏览器截屏渲视频很慢时尤其有感）；Motion 文字可随时编辑；支持 Design System / 风格样式；可跑在任意 Agent，含 DeepSeek Harness 插件。[来源](https://x.com/dotey/status/2117442507306901741) · 仓库 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design)
- **预期管理**：效果「并没有特别好」，仍需擅长 Motion 的模型（如 Opus 5.5）+ 特定提示词/skill；方向对的是「只要标记和评论就能改」的简单视频编辑器。后续会与 Claude Motion 保持同步并加功能。
- 引用早前局域网共享帖：[status/2116623097839149231](https://x.com/dotey/status/2116623097839149231)

## 追加（2026-11-04 下午 SGT / 12:38 CST）：DeepSeek Harness 插件统一入口（Artifacts）

- **更新要点**（约 12:38 CST / 04:38 UTC）：宝玉更新 Baoyu Design 的 DeepSeek Harness 插件后，侧栏有统一的 **Artifacts /「作品」** 入口，可一眼看到所有已生成的 Slides、Design、Dashboard、Motion 结果，并从此处发起对应会话（108 赞、90 收藏、约 1.3 万曝光）。[来源](https://x.com/dotey/status/2117838908721660026) · 更新地址仍为 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design)
- **引用早前 Motion 帖**：[status/2117442507306901741](https://x.com/dotey/status/2117442507306901741)（本笔记已记）。
- **对照仓库文档**（[dsh-plugins/README.zh-CN.md](https://github.com/JimLiu/baoyu-design/blob/main/dsh-plugins/README.zh-CN.md)、[CHANGELOG 2.9.0 / 2.7.0](https://github.com/JimLiu/baoyu-design/blob/main/CHANGELOG.md)）：
  - 五类插件：`dsh-claude-slides`、`dsh-claude-design`、`dsh-claude-design-system`、`dsh-claude-dashboard`、`dsh-claude-motion`；装上并重启后左侧栏出现「作品」。
  - 「作品」页列出 Agent 用这些插件打开过的全部产物；点卡片回到原对话并在侧栏浏览器打开编辑器；对话已删则新窗口打开。
  - 可从顶部入口或 **+** 新开会话（输入框预填如 `/claude-slides 帮我做一份幻灯片，主题是：`）；支持网格/列表、搜索、排序、筛选；卡片菜单可固定、重命名、复制本机链接、删除（进 `~/.dsh/baoyu-design/trash/`）。
  - 2.9.0 起桌面版为每个作品截真实缩略图（文件改过会重截）；`dsh web` 仍用示意图。
- 安装/更新仍走 Plugins → 包名或 Discover 索引 `https://jimliu.github.io/baoyu-design/dsh-plugins/index.json`；应用不自动升级插件，需卸载再装或带版本号安装。

## 追加（2026-11-07 凌晨 CST）：DeepSeek Harness 插件还得自己做自动更新

- Source: [@dotey](https://x.com/dotey/status/2118790959341441289)（约 03:41 CST），引用此前 [Artifacts 统一入口帖](https://x.com/dotey/status/2117838908721660026)（本笔记已记）
- 宝玉吐槽：做 DeepSeek Harness 插件「还要自己实现插件自动更新机制」；配两张截图（侧栏/更新相关 UI）。
- 含义：DSH 插件生态暂无完善的自动升级通道——与既有说明「应用不自动升级插件，需卸载再装或带版本号安装」一致；作者在补齐这一块。

## 追加（2026-11-07 上午～下午 CST）：自动更新跟帖澄清

- 回 [@liguobao2077](https://x.com/liguobao2077/status/2118870520276132163)「有更新功能已经很好了，前几个版本要卸载了再重新安装」：宝玉确认**自动更新是自己实现的**。[回复](https://x.com/dotey/status/2118878378816131196)（约 09:29 CST）
- 回 [@imocone](https://x.com/imocone/status/2118897067561234436)「插件自动更新你现写的？」：`dsh 插件可以做的事情很多，自动更新不复杂`。[回复](https://x.com/dotey/status/2118932403469398078)（约 13:03 CST）
- 回 [@wuyexiong](https://x.com/wuyexiong/status/2118914151590588606)「那是不是自动更新功能也可以做成一个小插件，给其他插件用了？」：`还是等官方自己实现`。[回复](https://x.com/dotey/status/2118943383288680683)（约 13:47 CST）
- 判断：作者已自建 DSH 插件自动更新；通用化给第三方插件复用暂不打算做，倾向等官方。

## 补记：有人问 DeepSeek Harness 怎么用设计插件时，再次指向本仓库

- Source: [@dotey](https://x.com/dotey/status/2120197551609479467)（2026-11-11 00:51 北京时间）回复 [@0xlangeai](https://x.com/0xlangeai/status/2120023646974640332)，给出 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design)
- 另：测试 Claude Whiteboards 若没有 Claude 账号，宝玉也提到可以试 DSH 插件，见 `2026-11-11-Claude-Whiteboards-Sheets付费套餐都能用的白板、表格.md`
- Captured: 2026-11-11 08:30 SGT @dotey 早批

## 补记：再次向人推荐本仓库（2026-11-11）

- Source: [@dotey](https://x.com/dotey/status/2120377957936152682)（2026-11-11 12:47 北京时间）回复提到 dsh-claude-design 的讨论，给出 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design)，并说「你会回来说牛逼的，不过不是我牛逼」。
- Captured: 2026-11-12 08:30 SGT @dotey 早批


## 追加（2026-11-18 @dotey 早批）：仓库改名为 Open Artifact，架构重做后重新公开

- 有人发现 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design) 空了或打不开，求重新开放。[@Jiaxi_Cui](https://x.com/Jiaxi_Cui/status/2122672761332252999) 问「怎么空了」；[@LinearUncle](https://x.com/LinearUncle/status/2122718056535433607) 写出差几天回来库没了，称这对不能订阅 Claude、只能用其他模型做界面的人很重要。宝玉回「回来了」，给出新地址：[@dotey/2122767820018913320](https://x.com/dotey/status/2122767820018913320)（2026-11-18 03:04 北京时间）
- 新仓：[JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)。本批已打开 README 中英文：旧地址现在 **301 跳转到** open-artifact。README 写明：**Formerly `baoyu-design`。** 许可证改为 [Apache License 2.0](https://github.com/JimLiu/open-artifact/blob/main/LICENSE)（此前笔记里的 v2 是 MIT）。仓库 description 仍写着 "coming soon"，但 README 和目录已是完整项目，不要只看这一行描述。
- Captured: 2026-11-18 08:30 北京时间 @dotey 早批
- Confidence: 更名、跳转、许可证和产品形态以已打开的 README 与 GitHub 跳转头为准。宝玉原帖只给了链接和「回来了」，下面的架构说明来自仓库文档，不是他推文里的展开。

### 和 v2 比，改了什么

v2 是「每种 Artifact 类型一个 skill、装进任意本地 Agent」。Open Artifact 把同一批能力重做成一套开放、不绑定任何 Agent 的格式：一个本地 daemon、一个页面框架、一个统一的 `/open-artifact` skill，再为每个 Agent 应用各配一个插件。流程是：你让 Agent 做幻灯片、UI、设计系统或白板，它写出普通文件夹；本地页面用真正的编辑器打开，你可以改标题、留评论、导出；点 “Send to agent”，评论回到该 Agent 的会话。全部在本机运行，不需要账号，也不限定模型或厂商。

类型现在是四种：

| 类型 | 要点 | 导出 |
|---|---|---|
| Slides | 1920×1080 演示文稿，含备注、动画、转场、演示模式 | PDF、PPTX、HTML、PNG |
| Design | 由实时 `.dc.html` 画板组成的无限画布 | PNG、JPEG、PDF、HTML |
| Design System | 品牌手册（tokens、对比度、字体、组件预览）；Design 和 Slides 可安装它 | — |
| Whiteboard（新） | 多人共享无限白板：便利贴、形状、手绘、实时光标、计时器 | PNG |

需要 **Node.js 22.18+**（v2 文档里是 20+，Dashboard 要 22+）。推荐用法是先 `npm ci && npm run build`，再 `node scripts/build-plugins.mjs`，然后按应用安装插件（Claude Code、Codex、Cursor、GitHub Copilot、Antigravity、网页版 ChatGPT、DeepSeek Harness 的步骤见 [README.zh-CN.md](https://github.com/JimLiu/open-artifact/blob/main/README.zh-CN.md)）。也可以只把 `skills/open-artifact/` 当 skill 用，或单独跑某一种类型的 CLI。安装后在新会话里用 `/open-artifact slides …`、`/open-artifact design …`、`/open-artifact whiteboard …` 即可。插件会加上 `Artifact`、`ArtifactData`、`ArtifactComments` 三个 MCP 工具。

打开仓库时还能看到 11 月 17 日晚到夜里一串提交（作者 Jim Liu 宝玉），在修 Cursor / Codex / Copilot / ChatGPT 里「页面评论如何回到闲置会话」的细节，例如 Cursor 闲置时要等用户下一轮、Codex 可用 `codex queue` 唤醒。说明公开仓库后仍在密集适配各家 harness，不是只换了个名字。



## 11-19 早批跟进：导出时图片丢失的 bug 已修复；有人问更新渠道，他再次指向更名后的仓库

- 有人报 bug：[@Blazeghovo](https://x.com/Blazeghovo/status/2122898867498995817) 说导出时没有把图一起带上，设计稿里有图的部分是空白。宝玉先回「我去修一下」，并建议下次直接在 GitHub 提 issue，因为 X 上很多留言不会推送通知、容易漏掉：[@dotey/2122910686854394150](https://x.com/dotey/status/2122910686854394150)（2026-11-18 12:32 北京时间）。约 10 分钟后回「已经修复了，更新到最新版本即可」：[@dotey/2122913430931906800](https://x.com/dotey/status/2122913430931906800)（12:42）
- [@genffy](https://x.com/genffy/status/2122244562152571346) 问 baoyu-design 还有没有更新渠道。宝玉回「改名了」，再次给出 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact/)：[@dotey/2123091684141760821](https://x.com/dotey/status/2123091684141760821)（2026-11-19 00:31 北京时间）
- 另，[@LinearUncle](https://x.com/LinearUncle/status/2122856727649698056) 说马上 clone，但「名字没有以前的霸气」。宝玉回「不需要霸气，好用就好」：[@dotey/2122860185018372350](https://x.com/dotey/status/2122860185018372350)（2026-11-18 09:11 北京时间）
- Captured: 2026-11-19 08:30 北京时间 @dotey 早批
- Confidence: bug 的修复声明以宝玉这两条回复为准；本批没有打开 GitHub issue 或相关提交去核对 diff。更名后的地址与前一日笔记一致，本批未再次打开仓库页面。

## 追加（2026-11-22 @dotey 早批）：用 `/open-artifact motion` 做视频；README 类型已扩到八种

- [@dotey/2124052093971624234](https://x.com/dotey/status/2124052093971624234)（2026-11-21 16:07 北京时间）：「Gemini Neon 做视频效果也不错」，并给出视频制作的 Artifact（skill）仓库 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)，附一条约 60 秒演示视频。本批下载了该视频，未做逐镜审看。
- 有人看完黎曼猜想讲解视频后问能否一键生成、有没有 skill。宝玉回：安装 open-artifact 插件或 Skill，提示词为：`/open-artifact motion 帮我制作一个教学视频，介绍费曼定理被证明这件事，历史，意义，为什么这么多年没有被证明，为什么现在被证明了，会带来什么样的变化。配合 Gemini TTS，检索相关资料和 YouTube`。原句写的是「费曼定理」，但所在线程是黎曼猜想讲解，应视为他当时写下的提示词原文，不宜径改。来源：[@dotey/2124295497795920225](https://x.com/dotey/status/2124295497795920225)（2026-11-22 08:14 北京时间）；他随后在正帖下把该提示词再贴了一次：[@dotey/2124295583238443309](https://x.com/dotey/status/2124295583238443309)。
- 另，[@ZeroZ_JQ](https://x.com/ZeroZ_JQ/status/2124122596312801491) 称赞 Claude 里的白板。宝玉回：如果想在 Claude Code 之外用，可以试试同一仓库：[@dotey/2124262468973138212](https://x.com/dotey/status/2124262468973138212)（2026-11-22 06:03 北京时间）。
- 本批再次打开了仓库 README（[raw README.md](https://raw.githubusercontent.com/JimLiu/open-artifact/main/README.md)）。11-18 笔记里类型表还是四种（Slides / Design / Design System / Whiteboard）；当前 README 已列出八种，并增加 Motion、Sheets、Data、Docs。Motion 正是今天这两条用法对应的类型：短动画（HTML/CSS/JS 场景、配乐、粗剪与成片、字幕和配音），可导出 MP4、GIF、HTML、ZIP。Sheets 可导出 XLSX/CSV，Data 是带来源追踪的仪表盘，Docs 是可评论、有版本历史的文档。统一入口仍是一个 `/open-artifact` skill。仓库 description 仍可能显示 “coming soon”，不要只看这一行。
- Captured: 2026-11-22 08:30 北京时间 @dotey 早批
- Confidence: 类型表与 Motion 能力以本次打开的 README 为准。两条演示视频的画面效果未逐镜核对。提示词按原文字面记录。

## 追加（2026-11-23 @dotey 早批）：原型与设计系统入口；和旧版 baoyu-design 的差别；Motion 做不到本机 TTS/STT

- 有人问能不能拿来做功能原型。宝玉回：可以，用 `/open-artifact design` 就可以做原型。[@dotey/2124365774450045077](https://x.com/dotey/status/2124365774450045077)（2026-11-22 12:54 北京时间），回复 [@flying_crp/2124332816209256614](https://x.com/flying_crp/status/2124332816209256614)
- 接着被问会不会继承项目已有的设计系统和主题。宝玉回：用 `/open-artifact design-system` 导入一次设计系统就好了。[@dotey/2124374055994229104](https://x.com/dotey/status/2124374055994229104)（13:26）
- [@andreyin1998](https://x.com/andreyin1998/status/2124318032092926077) 问「以后就用这个，不用 baoyu-design 了对吧？」宝玉回「对的」。[@dotey/2124318593425019366](https://x.com/dotey/status/2124318593425019366)（09:46）
- [@LAg72650057](https://x.com/LAg72650057/status/2124437403670888691) 问这个和之前开源的 claude-design、baoyu-design 有什么区别。宝玉回：「以前是 claude design 打 patch 能本地运行，现在是照着它 vibe coding 实现。」[@dotey/2124546589926850634](https://x.com/dotey/status/2124546589926850634)（2026-11-23 00:52 北京时间）
- 他转发 [@huqinyiyayuguan/2124362100541968578](https://x.com/huqinyiyayuguan/status/2124362100541968578)：有人已在 Claude Code 客户端接第三方 API，使用 Claude Design，并指向 Open Artifact。[@dotey/2124370621446459447](https://x.com/dotey/status/2124370621446459447)（13:13）
- 在昨日 motion 提示词线程下，有人问这是否比 baocut 里做视频的提示词更好用。宝玉回：「这个只能做动画，没有能力使用本机 tts/stt 等模型。」[@dotey/2124420184366846399](https://x.com/dotey/status/2124420184366846399)（16:30），回复 [@binchenWLB/2124414177922207781](https://x.com/binchenWLB/status/2124414177922207781)。这是对 Open Artifact Motion 能力边界的说明，不是对 baocut 的对比评测。
- Captured: 2026-11-23 08:30 北京时间 @dotey 早批
- Confidence: 命令与「和旧版的差别」以宝玉原话为准。本批没有再次打开 GitHub README。Motion 不能调本机 TTS/STT 是他的能力说明；文中提到的 Gemini TTS 是另一种用法，不要混成「完全不能配音」。

## 追加（2026-11-26 @dotey 早批）：被问 UI 设计 Skill 时再次指向 Open Artifact；README 类型表已到九种（新增 Page）

- 推荐仓库：[@dotey/2125405474107326573](https://x.com/dotey/status/2125405474107326573)（2026-11-25 09:45 北京时间），回复 [@yucheng/2125384496799162645](https://x.com/yucheng/status/2125384496799162645) 转述的「有没有优秀的用户界面设计相关 skills」
- 转发介绍：[@dotey/2125714012705116300](https://x.com/dotey/status/2125714012705116300)（2026-11-26 06:11 北京时间），转发 [@AverageAiBro/2125705335923163148](https://x.com/AverageAiBro/status/2125705335923163148)
- 本批再次打开了 [README](https://raw.githubusercontent.com/JimLiu/open-artifact/main/README.md)（仓库：[JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)）
- Captured: 2026-11-26 08:30 北京时间 @dotey 早批
- Confidence: 类型表、安装方式和导出格式以本次打开的 README 为准。AverageAiBro 的介绍与 README 相符，并写明 Credit @dotey；本批没有在本机安装插件做复核。GitHub 页面抓取到的 star 数不可靠，不以之为准。

有人在问「优秀的用户界面设计相关 skills」时，宝玉只回「试试」并给出 Open Artifact 仓库地址。这与前几日「以后就用这个，不用 baoyu-design」的说法一致，入口仍是改名后的 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)。

AverageAiBro 的介绍把使用场景说得很具体：Agent 交来的是一堆文件，改一个标题、挪一页，只能在聊天里描述、盼它改对；Open Artifact 是开源插件，让编程 Agent 做出幻灯片、文档和表格后，能在本机真实编辑器里打开、修改、评论，再按「Send to agent」把评论送回当前会话。安装需要 Node，从 GitHub Release 取插件包，按各 Agent 应用的说明添加；新会话里调用 open artifact skill，并指定类型和需求。幻灯片可导出 PDF 或 PowerPoint，表格可导出 Excel 或 CSV，文档可导出 Word、Markdown 或 PDF；全部在本机运行，无账号、不上传。

本次打开的 README 确认：项目前身是 baoyu-design（旧地址会重定向过来）；统一入口是一个本地 daemon、一个页面框架、一个 `/open-artifact` skill，再加各 Agent 应用的插件。类型表已从 11-22 笔记里的八种扩到九种，新增 **Page**：由 Agent 整页编写的免费 HTML（小组件、工具、小游戏或说明页），按它声明的运行时能力工作，并可发布到自建 Node 或 Cloudflare 站点。另外八种（Slides、Design、Design System、Whiteboard、Sheets、Data、Docs、Motion）与 11-22 节一致。README 还写支持 Claude Code、Codex / ChatGPT 桌面、Cursor 等，并提供给 Agent 产品集成用的 Node SDK `@open-artifact/harness-kit`。


## 追加（2026-11-27 @dotey 早批）：Cindy 即将集成 /artifacts；模板计划向社区开放；Motion + Gemini TTS 已用来给视频配音

- Cindy 预告：[@dotey/2125813177317196196](https://x.com/dotey/status/2125813177317196196)（2026-11-26 12:45 北京时间），引用 [@zkyo / Chris](https://x.com/zkyo/status/2125802361084149943)（12:02）。演示视频约 185 秒，本批未审看。
- 有人问 baoyu-design 还会不会开源，他回「只是改名字了，就是原推的地址」：[@dotey/2126006245287170232](https://x.com/dotey/status/2126006245287170232)（2026-11-27 01:32 北京时间），回复 [@Gundy886](https://x.com/Gundy886/status/2125932933802549529)
- 有人问 artifacts 模板会不会像插件改模型列表那样开放给社区加，他回「会开放」：[@dotey/2126109865256849729](https://x.com/dotey/status/2126109865256849729)（2026-11-27 08:24 北京时间），回复 [@lizhang525474](https://x.com/lizhang525474/status/2125815806214979626)
- 配音路径：[@dotey/2126071164044792271](https://x.com/dotey/status/2126071164044792271)（2026-11-27 05:50 北京时间），说明给 shadcn UI SDK 介绍视频加配音时，用的是 Antigravity + Gemini TTS + Open Artifact Motion。详见 `2026-11-27-shadcn-Vercel-Labs：UI-SDK—-笔记.md`。
- Captured: 2026-11-27 08:30 北京时间 @dotey 早批
- Confidence: Cindy 集成 /artifacts、模板向社区开放、以及「只是改名」都是宝玉的口头预告或确认，本批没有打开 Cindy 产品或新的 GitHub 提交去核对已经上线与否。仓库地址仍是 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)，本批没有再次打开 README。Motion + Gemini TTS 是他给出的制作说明，与 11-23 笔记里「Motion 不能调本机 TTS/STT」并不冲突。

宝玉预告：Cindy 即将集成 `/artifacts`，可以创建文档、slides、白板、设计网页等；背后基于 Open Artifact，也能更方便地集成到各种 Harness，产物除了保存在本机，还可以部署到自己的服务器。他同时称赞 Cindy 的插件机制，以及处理 PR 的效率。被引用的 Chris（@zkyo）原帖说，Cindy 的插件生态比前一个月强了很多，大部分窗口和功能（包括模型列表选择）都允许插件自定义，社区投稿也很多，正在加强审核，并增加介绍、评论和打分，希望个性化用法以插件形式传播，核心客户端则保持简洁。

有人仍在问 baoyu-design 还会不会开源，他再次说明只是改了名字，地址就是原推里的 Open Artifact 仓库。今早又确认：artifacts 模板会开放给社区添加。这是产品方向上的补充，不是新开了一个仓库。


## 追加（2026-11-28 @dotey 早批）：被问 ChatGPT 有没有 Claude Design 时，再次把 Open Artifact 称为平替

- [@dotey/2126345024031903945](https://x.com/dotey/status/2126345024031903945)（2026-11-27 23:58 北京时间），回复 [@LiutaoM927](https://x.com/LiutaoM927/status/2126236073651281955)（16:45）
- Captured: 2026-11-28 08:30 北京时间 @dotey 早批
- Confidence: 这是口头推荐，不是对新功能或新仓库的说明。本批没有再次打开 GitHub README。仓库地址仍是此前笔记里的 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)。

有人问「ChatGPT 有没有像 Claude Design 一样的产品」，宝玉回：「试试 Open Artifact，平替 Claude Design」，并再次给出仓库链接。这与 11-23 以来「以后就用这个，不用 baoyu-design」、以及 11-26、11-27 几次指向同一仓库的说法一致，没有新的产品信息。

## 追加（2026-11-30 @dotey 早批）：推荐试试 docs artifact；说明和 baoyu-design 的差别是重新实现并合并了 skills

- Source: 宝玉回复忒修斯的船板 [@dotey/2126944597486219458](https://x.com/dotey/status/2126944597486219458)（2026-11-29 15:41 北京时间；附约 140 秒演示视频，本批未审看），以及后续 [@dotey/2126946152667066715](https://x.com/dotey/status/2126946152667066715)（15:47）、[@dotey/2127089096799682583](https://x.com/dotey/status/2127089096799682583)（2026-11-30 01:15 北京时间）
- 被回复的原帖：[@Arcadia_Bao/2126931638957609300](https://x.com/Arcadia_Bao/status/2126931638957609300)（2026-11-29 14:49 北京时间）讨论「最适合 Agent 的 markdown 编辑器」；Stanley 追问与宝玉 design 的差别：[@Stanley83784547/2127079415016456226](https://x.com/Stanley83784547/status/2127079415016456226)
- 本批再次打开了 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact) 的 [README](https://raw.githubusercontent.com/JimLiu/open-artifact/main/README.md)，确认仓库仍写 Formerly `baoyu-design`，统一入口是本地 daemon、一个页面框架、一个 `/open-artifact` skill，再加各 Agent 应用的插件；Docs 是九种类型之一，可导入 Markdown / Word / PDF，并支持建议修改、评论和按标签的版本历史
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 推荐语和「重新从头实现、合并 skills」是宝玉原话。演示视频未审看。README 与 11-22 以来的记录一致，没有发现新的仓库地址。

忒修斯的船板问：最适合 Agent 的 markdown 编辑器，首先是 agent 和编辑器合一，但接着就会碰到「编辑器在 Agent 里面，还是 Agent 在编辑器里面」。他举了 Claude Code、Codex 的内置编辑器，以及 hana、proma、newmax、Obsidian 的 Claudian 插件，还有李笑来的 vmark——以轻量 md 编辑器为主，侧栏拉起终端调用 Claude Code 和 pi 等 harness，两边实时通信。他试用后觉得 vmark 的长文性能、CJK 排版，以及用 MCP 做实时双向感知、共同编辑、在编辑器里快速拉 agent 改写，这几点很少有编辑器能同时做好。因为 vmark 开源，他想把它塞进 Antigravity，做成反向的 Amark：Obsidian + Claudian 是在编辑器平台上接 Agent；Antigravity + Vmark 则是在 Gemini Agent 平台上接文字编辑器。

宝玉的建议不是再做一个 markdown 编辑器，而是「试试 docs artifact，我用下来还行，作为插件安装就行，无任何风险」，并给出 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)。他补充：如果是 agent 写为主、人评论为辅，交互还可以，可以从聊天窗口或文章里面选中加评论；如果人是主要写，不一定是最好的。Stanley 问这和宝玉 design 有什么区别，他回：「重新从头实现了一遍，把不同的 skills 合并了。」这与既有笔记里「baoyu-design 改名为 Open Artifact，并重做成统一 daemon + 单一 skill + 插件」的记录相符，是他本人对这次重构的一句话说明。


## 追加（2026-12-01 @dotey 早批）：Cindy 插件市场已能直接安装 Open Artifact

- Source: 神奇的梨子（@MagicLizi）[2127324685725835394](https://x.com/MagicLizi/status/2127324685725835394)（2026-11-30 16:51 北京时间）说自己习惯让 Cindy 做可追溯任务和设计内容的看板插件，并期待 Cindy 接入 Open Artifact；宝玉回「梨子，已经上了」，配 Cindy 插件市场截图：[dotey/2127329159705997369](https://x.com/dotey/status/2127329159705997369)（17:09）
- Captured: 2026-12-01 08:30 北京时间 @dotey 早批
- Confidence: 截图是本批对照过的产品界面，不是口头预告。本批没有实际点击安装，也没有在 Cindy 里打开该插件核对其权限或功能是否完整。

梨子写：现在做项目会让 Cindy 构建一个给人看的、能追溯任务流程和设计内容的看板插件，连原型都可以放进去，用来做自己的 PM 和项目上下文管理；每个项目的 Agent 编排、资料形式差别很大，传统 Jira / Confluence 不太合适。他期待 Cindy 接入 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact) 之后会「非常爽」。

宝玉回「已经上了」，截图是 Cindy 的 Plugin marketplace（显示 Installed 0、市场里 113 个插件）。红框标出的是 **Open Artif...**，标注 Official、5 days ago，说明文字可见 “Create, edit, and comment on Open ...”，旁边是 Install 按钮。同一屏还能看到 Cindy Chrome、GitLab、X Manager、AgentComm、DeepSeek 等官方插件。这把 11-27 笔记里「Cindy 即将集成 /artifacts」的预告，落实成了可在 Cindy 插件市场里直接安装的条目。仓库地址仍是 Open Artifact，没有新的代码托管位置。

## 追加（2026-12-04 @dotey 早批）：为 Orca 做了 Open Artifact 插件；表示不再需要再做一个 Harness

- 发布：[dotey/2128349624515670442](https://x.com/dotey/status/2128349624515670442)（2026-12-03 12:44 北京时间；引用 Orca CEO [JinjingLiang/2128010112421990663](https://x.com/JinjingLiang/status/2128010112421990663)；附演示视频，本批未审看）。插件仓库：[JimLiu/open-artifact-orca](https://github.com/JimLiu/open-artifact-orca)；本体仍是 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)。
- 安装纠正：[dotey/2128391215771000846](https://x.com/dotey/status/2128391215771000846)（15:29），回复 [@unintended0x/2128383370979869077](https://x.com/unintended0x/status/2128383370979869077)。对方截图显示「插件超过 Orca 的安装大小或文件数量限制」；宝玉说那是代码库地址，不是安装入口，正确命令是 `orca plugin install` 加上该仓库。
- 产品定位：[dotey/2128356437118124367](https://x.com/dotey/status/2128356437118124367)（13:11），回复 [@LinearUncle/2128355595917135915](https://x.com/LinearUncle/status/2128355595917135915)。对方建议做独立客户端「出圈」，并觉得 artifacts 这个名字不如 design；宝玉回：还是专心做插件，已经不再需要更多一个 Harness，而所有的 Harness 都需要 Artifacts；改名是因为已经不只有 design，现在集成了比较多的 artifacts。
- 相关转发：孙玉证（@sunyuzheng）提到中文圈在讨论 Orca，并看到了宝玉的插件；他推荐 9 月与 Orca CEO 梁金晶的访谈（[YouTube](https://youtu.be/LZlbXApG60E)），并披露自己投资了 Orca。宝玉转发：[dotey/2128629961997087120](https://x.com/dotey/status/2128629961997087120)（2026-12-04 07:18 北京时间）← [sunyuzheng/2128536833466532063](https://x.com/sunyuzheng/status/2128536833466532063)。访谈视频本批未观看。
- 本批打开了插件仓库 [README](https://raw.githubusercontent.com/JimLiu/open-artifact-orca/main/README.md)（英文；另有中文版 README.zh-CN.md，本批未再读）。
- Captured: 2026-12-04 08:30 北京时间 @dotey 早批
- Confidence: 安装方式、权限和功能以本次打开的 README 为准。宝玉原帖本身几乎只有一句话和仓库链接，细节来自 README，不是本机安装后的复核。GitHub 页面抓到的 star 数不可靠，不以之为准。用户遇到的体积限制是否仍存在，本批没有在 Orca 里复现。

宝玉为 Orca 写了 Open Artifact 插件，用来在 Orca 里更好地做设计、写文档。梁金晶同一周期的帖子是在讲自己如何用 Gemini Neon 扫代码、改 Orca UI，与这个插件不是同一件事，只是被放在同一条发布帖里引用。

README 把关系写得很清楚：Orca 在终端里跑 Claude Code、Codex、Cursor、Copilot、Antigravity 等编程 Agent；这个插件把它们接到 Orca 里的 Open Artifact——幻灯片、设计、白板、文档和仪表盘在 Orca 自己的浏览器里以标签页打开；你在页面上发的评论，即使 Agent 已经闲着，也能被送到做出该产物的那个 Agent；侧栏会列出当前工作区的 artifacts。它不是又一个 Harness，而是挂在已有 Harness 上的 Artifacts 层。这与宝玉回 LinearUncle 的话一致。

依赖：Orca 1.4.276 或更新，Node.js 22.18+，并且还要有 Open Artifact 本身——要么给所用的每个 Agent 安装对应的 Open Artifact 插件（提供 tools、skill 和运行时），要么对没有官方插件的 Agent 使用 `npm i -g @open-artifact/cli`。

安装：在 Orca 的 Settings → Plugins 里添加 `JimLiu/open-artifact-orca` 并批准；或运行 `orca plugin install JimLiu/open-artifact-orca`，再按它打印出的指纹跑一次 `--approve`。这是 **full-access / trusted-worker** 插件：worker 在独立的 Node.js 进程里以当前用户权限运行，这样才能连上本机的 Open Artifact daemon。批准前 Orca 会列出权限：`agent:read`（看各终端里的 Agent 状态）、`workspace:read`（把工作区位置告诉 daemon）、`terminal:send`（在已结束的 Agent 终端里打入一行固定的唤醒句）、`notifications:show`（页面消息等了五分钟时提醒一次）、`settings:own`。

页面评论的传递方式值得单独记：评论先进入该会话的 inbox，等 Agent 下一轮由它自己的 hooks 接手；若 Agent 已经结束（不是正在工作、不是在提问、不是在等许可），插件就在终端里打入设置里的 **Wake line**（默认是 `Open Artifact: new messages from an artifact page are waiting. Handle them.`）并回车。唤醒句不会带上页面原文；Agent 工作、提问或等待时不会打字。Claude Code 留给它自己的插件处理。SSH / WSL 上的远程 Agent 连不到这台电脑的 daemon，不参与。没有 Open Artifact 插件的 Agent（OpenCode、Gemini 等）需自行加 MCP 服务器 `open-artifact mcp --harness orca --session-env ORCA_PANE_KEY`，并只为这些 Agent 打开，且不要跨 Agent 共享同一个进程。


## 追加（2026-12-05 @dotey 早批）：源码仓库和插件发布仓库是分开的

- 补充说明：[dotey/2128672784377074058](https://x.com/dotey/status/2128672784377074058)（2026-12-04 10:08 北京时间），仍接在发布帖 [dotey/2128349624515670442](https://x.com/dotey/status/2128349624515670442) 下面。
- Captured: 2026-12-05 08:30 北京时间 @dotey 早批
- Confidence: 这是对前一日安装说明的再澄清，没有改 README 里的权限或依赖；本批没有重新打开仓库。

宝玉补充：项目地址和源码是 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)，但插件仓库需要满足一些特殊要求，所以另外开了专门用于发布的仓库。安装命令是：

`orca plugin install https://github.com/JimLiu/open-artifact-orca`

这与前一日纠正的 `orca plugin install JimLiu/open-artifact-orca` 是同一仓库，只是把「为什么不能只指向源码库」说清楚了：源码在本体仓库，发布和安装走独立的插件仓库。

## 追加（2026-12-07 @dotey 早批）：仓库迁到 openartifactsai/open-artifacts，并有独立官网与分享站

- Source: 宝玉公布 12 词讲解视频的原始 Artifact [dotey/2129495230948982939](https://x.com/dotey/status/2129495230948982939)（2026-12-06 16:36 北京时间），随后说明「用的 Open Artifacts 插件」并给出新仓库 [dotey/2129504610926604723](https://x.com/dotey/status/2129504610926604723)（17:13）；随即转发向阳乔木（@vista8）[dotey/2129505450123010247](https://x.com/dotey/status/2129505450123010247) ← [vista8/2129504832700764238](https://x.com/vista8/status/2129504832700764238)
- 新仓：[openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts)。官网：[open-artifacts.ai](https://open-artifacts.ai/)。分享站示例：[openartifacts.net/a/96z6tc95bpkq4x6fset7](https://openartifacts.net/a/96z6tc95bpkq4x6fset7)
- 本批打开了官网正文，以及仓库 [README](https://raw.githubusercontent.com/openartifactsai/open-artifacts/main/README.md) 与 [README.zh-CN.md](https://raw.githubusercontent.com/openartifactsai/open-artifacts/main/README.zh-CN.md)。访问此前笔记里的 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact) 和 [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design)，最终都落到新组织下的这个仓库。
- Captured: 2026-12-07 08:30 北京时间 @dotey 早批
- Confidence: 更名、跳转、类型表、安装入口和自托管方式以本批打开的官网与 README 为准。宝玉原帖本身只给出了 Artifact 链接、一句「用的 Open Artifacts 插件」和仓库地址。向阳乔木提到的 newmax、Cindy 接入是他的转述，本批没有打开这两个产品做复核。GitHub 页面抓到的 star 数不可靠，不以之为准。12 词影片本身仍未审看。

这是继 11-18 从 baoyu-design 改名为 Open Artifact（当时仓库在 [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)）之后，又一次组织与命名上的迁移：项目现在叫 **Open Artifacts**（复数），源码在 GitHub 组织 `openartifactsai` 下，并有了独立官网和用于公开分享作品的 `openartifacts.net`。README 仍写 **Formerly `baoyu-design`**，并说明旧的 baoyu-design 地址会跳转到这里。从 Open Artifact 0.22 及更早版本迁过来时，旧插件名是 `open-artifact`；文档给出的切换命令是 `open-artifacts agents migrate <app>`，或先卸旧插件再按新方式安装。

统一入口的说法也跟着改了措辞：一个本地 daemon、一个页面框架、一个 `/open-artifacts` skill，再为每个 Agent 应用各配一个插件。流程不变——Agent 写出普通文件夹，本机编辑器打开，评论可「Send to agent」回到会话——但对外发布和产品集成更完整：可自托管到办公室网络、Docker Compose + Caddy 的自有服务器，或 Cloudflare Workers + D1 + Durable Objects，并用 `open-artifacts remote add work https://artifacts.example.com` 添加远程。命令行入口是 `npm install -g @openartifactsai/cli`，可用 `open-artifacts agents list` / `open-artifacts agents install claude-code` 给本机已有的 Agent 装插件。给 Agent 产品集成的 Node SDK 现为 [`@openartifactsai/harness-kit`](https://github.com/openartifactsai/open-artifacts/tree/main/packages/harness-kit)；非 JavaScript 应用走 stdio 桥 `open-artifacts harness --stdio`。DeepSeek Harness 的包名改为 `dsh-open-artifacts`。安装仍要求 **Node.js 22.18+**。

九种类型与 11-26 以来的记录一致：Slides、Design、Design System、Whiteboard、Sheets、Data、Docs、Motion、Page。README 列出的插件安装入口覆盖 Claude Code、Codex / ChatGPT 桌面、Cursor、GitHub Copilot、Antigravity、Grok Build、ZCode、Devin、Orca、网页版 ChatGPT、DeepSeek Harness、Pi、OMP、Hermes Agent；官网还写「任何能跑命令的 Agent」可用 skill 和 CLI，并可用开放的 Harness API 做进自己的 Agent 产品。

宝玉这次把自己 12 月 4 日那期「说得出，才要得到：12 个词」讲解视频的原始 Motion 作品公开在分享站上，并明确说用的是 Open Artifacts 插件。分享页标题就是这句，类型为 Motion，页面记录更新于 2026-12-06 12:05 北京时间，viewer 0.24.0。讲解内容的笔记在 [2026-12-04-宝玉拆12个体验与系统术语：叫得出名字，才要得到.md](2026-12-04-宝玉拆12个体验与系统术语：叫得出名字，才要得到.md)；影片本身本批仍未审看。

向阳乔木在该帖下补充：做 harness 的人可以集成 Open Artifacts，并称 yangyi 的 newmax 和「黄老板的 cindy」都已接入，同时给出官网 [open-artifacts.ai](https://open-artifacts.ai/)。Cindy 插件市场可安装 Open Artifact，已记在 12-01 节；newmax 的接入是这条新信息，本批没有打开 newmax 核实。

## 追加（2026-12-08 @dotey 早批）：Artifacts 的定位——MCP / Skill / Artifacts 三分法，以及「Send to agent」的同步机制

- Source: 宝玉长帖 [dotey/2129962742786277793](https://x.com/dotey/status/2129962742786277793)（2026-12-07 23:34 北京时间，附视频，引用 @hiheimu [hiheimu/2129920597895348266](https://x.com/hiheimu/status/2129920597895348266)）；同线程英文回复「Send to agent」同步机制 [dotey/2129967416394277212](https://x.com/dotey/status/2129967416394277212)（23:52）；回复 @wenh26577028「agy 就是 Antigravity，支持的」[dotey/2130100158637781161](https://x.com/dotey/status/2130100158637781161)（2026-12-08 08:40）
- 被引用的 @hiheimu 帖（20:46）：觉得这个开源项目「是 aiagent 下一阶段必争之地」，核心是所见即所得，并期待把 AI 给的 PRD、流程做成适合人阅读的可视化界面，再在上面拖拽增删改。
- 仓库链接：[openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts)。本批打开了 [plugins/README.md](https://raw.githubusercontent.com/openartifactsai/open-artifacts/main/plugins/README.md) 核对各家 Agent 收到评论的时机。
- Captured: 2026-12-08 08:30 北京时间 @dotey 早批
- Confidence: 四个卖点与结尾口号是宝玉原帖原话的整理；同步机制来自宝玉的英文回复，并与仓库 plugins/README 的各插件表格对照，二者一致。视频本身未审看。抓取时定位帖约 260 赞、366 收藏、40 回复、约 2.7 万曝光。

### 三分法

宝玉把 Agent 基础设施分成三层：

- **MCP** 解决了工具调用的统一标准。
- **Skill** 解决了 LLM 专业领域技能不足的问题。
- **Artifacts** 要解决的是**所见即所得编辑**，以及 **Agent 和人一起协作**的问题。

### 四个理由

1. **所见即所得。** Skill 很好，但结果除非另起浏览器页面，否则看不到。例如让 Agent 做视频，希望马上看到做成什么样，而不是等半小时以上看到成品、想调整时已经烧了很多 Token。
2. **Agent 和人更好协作。** 让 Agent 写文章后要修改，最佳交互不是截图或写一堆提示词，而是像 Word 批注一样写几句评论让 Agent 去改；Agent 可以给建议，修改记录在 History 里可查。团队场景：设计师做好设计稿，同事在稿上评论批注，最后设计师让 Agent 按批注统一修改。
3. **Agent 友好的作品。** 传统软件都是为人设计的，加了 MCP 也不一定顺手：让 Agent 直接操作 PowerPoint 多半不好看，因为那不是它熟悉的格式；HTML 训练充分，能做漂亮，结果也容易交给其他 Agent 读取修改。Figma 很专业，但 AI 把有效注意力花在「怎么操作」上，就难做出好看页面；剪映同理，不如 Agent 自己写脚本剪视频高效。
4. **本地优先。** Claude Artifacts 做得最好，但数据都在它的云端，无法本地做版本管理，账号一被封就都没了。Artifacts 作品应是本地资产。

结尾：「这就是 Open Artifacts 在做的事情。**你可能不需要再多一个 Agent Harness 了，但每个 Harness 都需要 Artifacts。**」

### 「Send to agent」怎么同步

有人问 how does the send to agent sync work，宝玉用英文回复：

1. **不是每个 Agent 的支持方式都一样**，取决于宿主暴露的 hooks/API：
   - **即时 / 可唤醒闲置会话**：Claude Code、Codex（含 ChatGPT Desktop）、Antigravity、ZCode、DeepSeek Harness（DSH）、Pi、OMP、Hermes Agent，以及在 Orca 终端里跑的 Agent。
   - **基于 hook（不唤醒闲置会话）**：Cursor、GitHub Copilot、Grok Build、Devin——消息在会话开始、工具调用之后或回合结束时注入。
   - **通用 MCP / Skill 型 Agent（如 ChatGPT 网页版）**：没有推送，评论随下一次工具返回带上，或通过 `ArtifactComments { action: "wait" }` 获取。
2. **核心流程：本地 Inbox → 批量取出。** 点「Send to agent」（或在评论里 @agent）后，由本地 daemon 路由：
   - **1.5 秒合并窗口**：同一 Artifact 的连续评论/请求合并成一个 payload。
   - **实时推送或 JSONL Inbox**：完整 Harness 适配器（DSH、Pi、OMP、Hermes）实时收到；其余追加到按会话划分的本地队列 `inbox/<session>.jsonl`。
   - **批量读取**：hooks 或下一次工具调用一次性取出整个队列（`Inbox.take()`）。

仓库 [plugins/README.md](https://github.com/openartifactsai/open-artifacts/blob/main/plugins/README.md) 的表格与此一致：Cursor 在会话开始、每次工具调用后、回合结束以 follow-up 收到评论；Grok Build 在工具调用后与回合结束收到，闲置会话要等下一轮；Antigravity 的闲置会话可用 `agentapi send-message` 启动；DSH、Pi、OMP 标为 full adapter（L3），闲置时直接开新回合。

另有读者问「agy 目前不支持吗」，宝玉回：「agy 就是 Antigravity，支持的。」

## 追加（2026-12-13 @dotey 批次）：openartifactsai 组织恢复公开

- 2026-12-12 10:07 北京时间，宝玉用英文公开请求 GitHub 支持：组织 openartifactsai 突然被标记并从公开视野隐藏，他确信仓库干净、属于自动误判；3 天前提交的申诉（#5127303）一直没有回复，请求加急人工审核。[帖](https://x.com/dotey/status/2131571723480809589)
- 12-12 23:48，宝玉在该帖下回复：「Thank you guys, the organization has been reinstated.」[帖](https://x.com/dotey/status/2131778279522615432)
- 12-13 00:12，宝玉在 12-10 的原帖下回复：「已经恢复了，感谢大家支持」，附 [openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts)。[帖](https://x.com/dotey/status/2131784182820966627)
- 本批访问该仓库页面返回 HTTP 200。此前隐藏经过见 [2026-12-11 feed](../../briefs/daily/2026-12-11-feed.md) 与 [2026-12-12 feed](../../briefs/daily/2026-12-12-feed.md)。

## 追加（2026-12-14 @dotey 批次）：多屏原型按屏拆分，Design Skill 指引已优化

- 读者 @yatudou14 反馈：从 baoyu-design 迁移到 Open Artifacts 后，其他 dc 都变成薄层，所有页面堆在 main.dc 里（约 1100 行），不便设计和维护。[提问](https://x.com/yatudou14/status/2131604728878698779)（2026-12-12 12:19 北京时间）
- 宝玉回复（[dotey/2131978777701789758](https://x.com/dotey/status/2131978777701789758)，12-13 13:05）：问题确实存在，是 Design 的 Skill 指引不够，不是用户用错。原指引只说「跨屏共享状态的流程写在一个画板里」，没教怎么拆，于是页面全堆进 Main，其他 dc 成了反过来引用 Main 的薄层。
- 宝玉给出的结构：每屏一个 dc 文件；Main 只管共享状态和页面切换，用 dc-import 引入各屏；数据通过属性（props）往下传，操作通过回调往回传。以电商原型为例：Main.dc.html 负责页面切换和购物车等共享数据，Home、Detail、Cart 各自放本页设计和交互；详情页点「加入购物车」时由回调让 Main 更新购物车，切到购物车页就能看到。每屏可在画布上单独展示和修改，用模拟数据预览；测完整流程从 Main 点 Play。
- 宝玉给出的重构提示词：「把 Main.dc 按屏拆开。每屏的界面搬到它自己的 dc 文件里，沿用现有文件名。Main 只保留共享状态和页面切换，用 dc-import 引入各屏，数据走属性，操作走回调。流程内的跳转用回调，不要用链接。每屏没有传入数据时用示例数据，能单独显示。」并说「我会优化 Design。」
- 读者后来回复「『按屏拆开』，提示词和描述用对拆开了，之前一直没拆出来」[帖](https://x.com/yatudou14/status/2132018669928722634)（12-13 15:43）；宝玉回复「已经针对性优化了，后续应该会更好支持」[帖](https://x.com/dotey/status/2132196989165359485)（12-14 03:32），附提交 [fcf3c0b](https://github.com/openartifactsai/open-artifacts/commit/fcf3c0b13fb1424ae03c8efdadc0f286adcaafef)。
- 本批读了该提交：作者 Jim Liu 宝玉，2026-12-13 13:49 北京时间，标题「Merge editable multi-screen Design prototypes and component import compatibility」。artifact-types/design/SKILL.md 新增规则：一个屏幕或两三个小步骤放一个文件；静态屏幕各占一个画板；需要共享状态时先读 reference/prototypes.md，「Main owns state and imports each screen's file」，屏幕不要反过来 import Main；写文件顺序为先 Main、再各屏、再共享部件；检查后要修「只 import Main 的屏幕」。新增的 reference/prototypes.md 按需求分四种结构（单文件、静态对比、无数据的点击跳转、跨屏传递选择/购物车/草稿），并规定流程内跳转用回调、缺失数据用示例、回调加 ?.() 保护、canvas.json 只在 Main 上设 is_interactive: true 等。

## 追加（2026-12-15 @dotey 批次）：评论加上标注功能

- 宝玉 [dotey/2132536226469015818](https://x.com/dotey/status/2132536226469015818)（2026-12-15 02:00 北京时间）：「为 Open Artifacts 的评论加上了标注功能。现在在写评论的时候，可以方便的用铅笔涂画、画框、加编号、写文字、画箭头，最终发送评论的时候可以连截图一起发送。」附 32 秒演示视频（未看），链接 [openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts)，并引用自己 12-07 讲 Artifacts 要解决所见即所得编辑与人机协作的帖子 [dotey/2129962742786277793](https://x.com/dotey/status/2129962742786277793)。
- 意义：人对 Agent 产出提修改意见时，可以直接在画面上圈出位置、编号，连同截图交给 Agent，减少用文字描述位置的歧义。本批没有查看仓库提交。


## 追加（2026-12-22 @dotey 批次）：作为 Claude Artifacts 的开源替代被推荐

- @jasonzhou1993 说 Artifacts 是他无法从 Claude 换到 Codex 的关键原因之一：Codex 不能有效访问或修改 artifact，并惊讶 OpenAI 仍没有 artifacts 功能（[帖](https://x.com/jasonzhou1993/status/2134826893325316234)）。宝玉在其下回复「试试开源的 Artifacts」（[回复](https://x.com/dotey/status/2134870023843836063)，2026-12-21 12:34 北京时间）。
- 宝玉随后发帖：「开源版的 Artifacts，可以应用于任何 Agent Harness 和模型」，附仓库 [openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts)（[帖](https://x.com/dotey/status/2134870554838733004)，12:36）。
- 读者 @oai404iao 提出两点：为什么硬编码写死必须用 localhost 监听（不想额外独立部署服务）；相关插件甚至注入 developer message，不允许 agent 帮忙做一些操作，知道是为了安全，但能否让用户自己选择，「连 codex 都有 full access」（[提问](https://x.com/oai404iao/status/2134885822818299989)）。宝玉回：「你说的有道理，等我优化完善下。」（[回复](https://x.com/dotey/status/2134897280431935920)，14:22）
- 有人问公司想去 Claude 化，但非开发者用户习惯了 Claude artifacts，有什么第三方通用替代能让他们快速做出好看的文档、数据可视化和幻灯片（[提问](https://x.com/abettertake/status/2135117706063978769)）。宝玉用英文回复：「Open, agent- and model-agnostic artifacts, all saved locally as plain files — edit, comment on, and export slides, UI designs, design systems, whiteboards, sheets, dashboards, docs, and motion.」（[回复](https://x.com/dotey/status/2135151507800780880)，2026-12-22 07:12）
- 本批读了仓库 README：项目前身为 baoyu-design，旧地址重定向；定位是开放、与 Agent 无关的格式——一个本地守护进程、一个页面框架、一个 /open-artifacts skill，以及各 Agent 应用的插件。Agent 写出一个普通文件夹，本地页面用真实编辑器打开，可修改、评论并导出（PDF/PPTX/PNG/HTML），「Send to agent」把评论送回 Agent 会话。全部在本机运行，无需账号、不上传、不绑定模型或厂商。
- 同日宝玉发布的 Lex Fridman 对谈中文实录末尾注明整理工具为 Open Artifacts。

## 2026-12-23 社区迁移案例补充

- `@jimnox` 分享已在一个项目里把全部 Figma 设计稿迁移到 **Open Artifacts**（[原帖](https://x.com/jimnox/status/2135250388760789060)，宝玉转发 [原帖](https://x.com/dotey/status/2135250863241547814)）：除图片外几乎全部为纯文本文件，对 Git 极度友好，并绕开了目前 Figma 与 Agent 互操作“说起来成熟但实际一言难尽”的痛点。
