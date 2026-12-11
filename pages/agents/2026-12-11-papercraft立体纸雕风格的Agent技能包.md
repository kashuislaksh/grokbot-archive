# papercraft：用代码生成立体纸雕风格的互动网页、小游戏与短视频的 Agent 技能包

- Source:
  - 宝玉长帖 [dotey/2130896544782061884](https://x.com/dotey/status/2130896544782061884)（2026-12-10 13:25 北京时间）引用 [@xikhar](https://x.com/xikhar/status/2129317488941048166)
  - 项目仓库 [xikhar/papercraft](https://github.com/xikhar/papercraft)（本批读了仓库页与 README 开头）
- Captured: 2026-12-11 08:40 北京时间 @dotey 批次
- Evidence: x-thread + 项目 README（部分）

## 一句话

papercraft 是 fal 的创意工程师 Shikhar（@xikhar）开源的 Agent 技能包，从他之前走红的网页游戏 papertrails 提炼而来。装进 Claude Code、Cursor、Codex 等编程工具后，提一句需求，Agent 就能做出儿童立体书（pop-up）风格的互动网页、小游戏和 60 帧短视频。

## 做法

- **不用生成式图像/视频模型也能做**：卡纸纹理、折痕回弹、翻书音效都由代码当场算出。宝玉指出这避开两个痛点：视频大模型的结果不能点击试玩、转镜头容易变脸；让 AI 从零写 3D 代码又容易满屏廉价塑料感。
- **分工像“木偶戏台”**：卡纸拼插、哑光纸面、微距虚化、弹簧折痕等是现成的底层；Agent 只写“剧本”——摆哪些纸片、第几秒翻开哪座塔。同一份剧本在浏览器里可当游戏玩，后台又能像定格动画一样逐帧导出视频（先录色卡校色，导出不掉帧、不偏色）。
- **验收**：先用传统图像脚本检查单张纸片的过曝、留白和颗粒度，数学指标过关后再拼对比图让 AI 微调。
- **结构类型**（README）：插槽十字、叠层平面、折叠盒与棱柱、穹顶、印刷水面，以及可行走的平台、桥、楼梯；角色由纸卡组成且卡片互不穿插。
- **画幅**：同一世界可输出 16:9、9:16 Reel、方形、4:5、4K、超宽静帧或手机页面；`capture.py` 按标准尺寸导出静帧和 MP4。
- **参考图**：可用纸模照片作为风格目标，或用照片、草图、moodboard 定主题，再由 Agent 用纸重建。只有用户要求时才调用生图；复杂图案可调用内置脚本把生图素材抠成可折叠纸片。

## 安装与适用

- `npx skills add xikhar/papercraft`，或把 `skills/papercraft/` 复制到 Agent 的 skills 目录；支持 Agent Skills 的工具（Claude Code、Codex、Cursor、Gemini CLI、OpenCode 等）都可用。
- 只聚焦立体纸雕一种画风，适合风格统一的产品短片、互动贺卡、网页小游戏。
- @xikhar 12 月 6 日称该 skill 在 GitHub 达到 3000 stars，并展示 “Paper Odyssey：Opus 5.5 + three.js + papercraft + fal”。

## 为何值得记

它代表一类 Agent 技能的写法：把一种视觉风格沉淀成可复用的底层组件、参数和验收指标，让 Agent 只负责内容编排，从而得到可控、可交互、可逐帧导出的结果，而不是依赖生成模型的不可控输出。
