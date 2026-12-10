# Agent 做科普讲解视频：baocut explainer-video + Opus

- Source: [@dotey](https://x.com/dotey) ([status/2111973062442693023](https://x.com/dotey/status/2111973062442693023))（特斯拉 Roadster 讲解片，2026-10-19）；同 skill 更早示例 ([status/2111097422810169575](https://x.com/dotey/status/2111097422810169575))（Handwired / 代码变神经网络讲解片，2026-10-16）
- Skill 原文: [explainer-video/SKILL.md](https://github.com/JimLiu/baocut/blob/main/skills/baocut/built-in-skills/explainer-video/SKILL.md)（JimLiu/baocut，约 v1.9.0）
- Captured for: local Workbuddy / Loci archive


- 2026-12-03 另见字幕翻译六步工序：[2026-12-03-宝玉拆BaoCut字幕翻译：词级时间戳、整篇翻译、句子内再对齐.md](2026-12-03-宝玉拆BaoCut字幕翻译：词级时间戳、整篇翻译、句子内再对齐.md)。
## 一句话

把 baocut 的 `explainer-video` skill 交给 Agent（作者体验上配合 Opus 效果最好），就能按「讲清一个概念」的流程出成片：联网检索素材、定讲法与贯穿主体、出画面与旁白，交付成片、封面与发布稿。人定选题与发布，Agent 扛制作闭环。

## 适用场景

- 要把新闻、论文、产品机制或技术概念做成「没有背景也能看懂」的讲解短片
- 已有 Agent / Claude Code 类环境，愿意装或挂上 baocut 相关 skills
- 需要中英双版或横竖双画幅时，先做主版本再出另一版

## 怎么用（作者做法）

1. 把 skill 交给 Agent（仓库内路径）：
   `skills/baocut/built-in-skills/explainer-video/SKILL.md`
2. 用 Opus（或同等强模型）跑任务；作者注明 Opus 5.5 效果最佳。
3. 给人的约束尽量短：选题、受众、成片语言/画幅、要不要双版、资料链接；其余交给 skill 里的判断。
4. 作者示例里：素材可联网检索；发布脚本由人定；3D 建模与动画可由模型辅助完成。

## Skill 里值得记住的判断（浓缩）

1. **好不好只看三件事**：懂了没有、愿不愿看完、能不能复述给别人。
2. **先定形态再动笔**：这期是机制、新闻、误解、数据还是对比；观众看完要能做什么；贯穿全片的主体是什么；画面主要由代码图解、生成图、实拍还是原图承担。
3. **东西本身就是解释**：找一个观众认得的具体东西，它的运作方式和概念一一对应；旁白是在「操作」这个主体，不是旁边贴标签。
4. **一份事实表驱动全部**：数字、日期、引述先核实并落表；旁白、动画读数、发布正文同一出处，禁止三处各记一套。
5. **制作与讲解分工**：建视频/配旁白/导出跟 `video-production` 与 `narration`；本 skill 只管讲解判断与手法。开始前 `skills_read` 读那两份。
6. **分段做、分段改**：旁白与代码画面按段留产物；小改只重做受影响段，不整片重来。
7. **每版交付三样**：成片、封面图（第 0 帧）、发布稿（标题/简介/正文/来源）。用户说不要才省。

## 不适合

- 分步操作教程、口播剪辑（skill 写明不用这个）
- 没有事实来源、又要硬造精确数字的片子

## 本地归档备注

- 适合放入 Loci / Workbuddy 的「Agent 工作流 / 视频制作」类笔记
- 关键词：baocut, explainer-video, Opus, 科普视频, 讲解片, Skill, 事实表, 贯穿主体

## 后续补充（2026-10-22 成片工具链）

- [@dotey](https://x.com/dotey) ([status/2113177269808017726](https://x.com/dotey/status/2113177269808017726)) 答「影片基于什么做的」：
  - **DeepResearch** 搜集资料
  - **Opus 5.5** 跑模型
  - 挂上 [baocut skill](https://github.com/JimLiu/baocut/blob/main/skills/baocut/SKILL.md)
  - **Gemini TTS** 配音
  - **baocut CLI**（以及 baocut App 内置工具）做剪辑/成片
- 与本文「explainer-video + Opus」同一条线：资料检索 → 强模型 + skill → TTS → baocut 出片。

## 后续补充（2026-12-02 @dotey 早批）：工具仍是 BaoCut 或 Open Artifact，配音 Gemini TTS，模型 Neon 也能用

- Source: 有人在四层编排讲解视频下请教制作流程 [luzhang92/2127732583840780779](https://x.com/luzhang92/status/2127732583840780779)；宝玉回 [dotey/2127818243327029532](https://x.com/dotey/status/2127818243327029532)（2026-12-02 01:32 北京时间，配截图）
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批

他说这类 Explainer 视频主要用 [BaoCut](https://github.com/jimliu/baocut) 或 [Open Artifact](https://github.com/JimLiu/open-artifact/)，配音仍是 Gemini TTS。模型方面 Gemini Neon、Opus 5.5、Sonnet 5.5 都可以；相对而言 Opus 5.5 效果最好，Neon 更便宜。这是对 10 月那条「explainer-video + Opus + Gemini TTS + baocut CLI」工具链的更新：Open Artifact 成为并列选项，Neon 被明确写成可接受的低成本替代。
