# Stageshow：让 Agent 做“假产品 UI”插图/动效的 Skill（Benji Taylor）

- 来源：@dotey 2026-11-01 10:29 SGT 转推 [@op7418](https://x.com/op7418/status/2116711094622593292)（“Twitter 设计师的一个 skill 可以帮你制作更好的 UI 元素”），原帖 [@benjitaylor](https://x.com/benjitaylor/status/2116593247854453244)（2026-11-01 02:08 SGT，约 45 万浏览 / 1.18 万收藏 / 7.5k 赞，24s 演示视频）。
- 仓库：[benjitaylor/skills](https://github.com/benjitaylor/skills)（抓取时 189★，API 未标注 license，最近 push 2026-10-31）；安装：`npx skills add benjitaylor/skills --skill stageshow`。
- 技术栈：React + 纯 CSS；配套 `scripts/film.mjs` 录制静帧/动画做自查。

## 它做什么
为营销页 hero、功能卡片、文档头图生成“像真产品”的**伪 UI**：浏览器/应用窗口、仪表盘、手机、通知、终端、bento 网格、带光标的操作演示动画。是“画出来的插图”，不是浏览器自动化（`a.click()` 只是画光标按下）。

## SKILL.md 里的核心设计规则（摘要）
- 一句话原则：看起来是真产品、只保留观众需要的信息、有意图地构图、每个动作都有原因。
- 五种失败：信息过多（越满越像 AI 生成）、线框化、整窗缩进卡片（“贴截图”）、扁平无焦点、风格平淡。
- 修法：结构完整的灰调界面，只在故事相关处放真文字（通常 3–7 个真字符串），其余用占位条；裁切让视线落在故事发生处；窗口至少占舞台 2/3 并出血到一边，不要“漂浮的窗”。
- 工作流：先写计划（位置/焦点对象/动作/结果）→ 定外观（light/dark/blueprint/glass；minimal/standard/realistic 保真度）→ 3–5 个节拍、10–16 秒的故事 → **从最接近的 gold 示例复制起步**而不是从零写 → 构图 → 编排（Act API）→ 先定 poster 帧再整段录制自查，`film.mjs --gate` 通过只是必要条件，还要做“挑剔设计师”式复审并写 REHEARSAL.md。
- 常见回归问题清单：内容替换而非移动、焦点处是灰条、窗口后垫底板、无原因的长停顿/重置、手画状态栏、AI 风格图标（紫色/闪光/方块字母 logo）等。
- 尺寸参考：hero 旁约 720×340，全宽 hero 900–1100，卡片 400×300；手机栏另做 358 宽 compact 版（重设计而非压缩）。

## 为什么值得记
这是把“设计师品味”写成可执行检查表的 Skill 范例：用 gold 示例当质量基线 + 录像自检 + 失败模式清单，和 baoyu-design、Claude Design 系统那套思路可互相参照（见 [2026-10-29-baoyu-design-v2本地跑Claude-Design-Slides.md](2026-10-29-baoyu-design-v2本地跑Claude-Design-Slides.md)、[2026-10-20-做前端时先导入设计系统，避免默认AI风shadcn同质化.md](2026-10-20-做前端时先导入设计系统，避免默认AI风shadcn同质化.md)）。
