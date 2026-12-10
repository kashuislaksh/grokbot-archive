# learn-from-materials：把 PDF/EPUB 等材料变成可溯源互动学习页（Agent Skill）

- 原文：[@0xGky / Gk](https://x.com/0xGky/status/2117500019003535529)（2026-11-03 14:12 北京时间）；账号自述「资深玩家」，核对时约 1.35 万粉
- 热度（2026-11-04 05:08 北京时间读取）：约 2.2k 浏览、38 赞、31 收藏、4 转发、4 回复
- 仓库（文中链接，**未打开页核实星数/README**）：[dmoshehun-prog/learn-from-materials](https://github.com/dmoshehun-prog/learn-from-materials)
- 配图：README 中文头图截屏——标题「从材料中学习」；徽章约 **v1.1.0 / Agent Skills / Python 3.10+ / MIT**；强调系统精读、快速浏览、**可溯源**、事实与模型补充严格分离、优先离线、最小权限；预览「六大固定模块 · 每条主张可回源」
- 性质：安利帖 + README 截图转述；安装命令、真实能力边界以仓库为准，本笔记未克隆核实

## 一句话
把 PDF / EPUB / Word / PPT / 网页等丢给 Agent Skill，先通读建知识库，再生成可互动学习页；**AI 每句话可溯源**（PDF 到页、PPT 到页、EPUB 到章），解决「总结完找不到出处」。

## 帖文要点
- 输入：PDF、EPUB、Word、PPT、网页（配图还写 DOCX/PPTX/HTML/Markdown/TXT/RTF）
- 流程：通读材料 → 搭知识库 → 吐出学习页面
- 输出（配图）：单文件离线 HTML + 同步 Markdown
- 兼容（帖文）：Claude Code、Codex、Copilot CLI；配图还提 WorkBuddy 等能读文件、跑本地命令的 SKILL.md 环境；**纯聊天、无文件系统/无 Python 的环境只能部分 prompt 流程，做不了抽取/覆盖校验/HTML 渲染**
- 金句：AI 做总结不吓人，吓人的是总结完了翻不到原出处

## 六大模块（配图 UI）
核心框架 · 引导内容 · 术语表 · 行动规则 · 自检 · 我的笔记

## 对用户的启发
- 与 [2026-11-04-Understand-Anything把任意代码库变成可交互知识图谱.md](2026-11-04-Understand-Anything把任意代码库变成可交互知识图谱.md) 同属「材料 → 可探索结构」：那边偏**代码库知识图谱**，这边偏**文档学习页 + 句级溯源**。
- 与 [2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md](2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md) 互补：Addy 强调验证与意图债；本 Skill 把「主张 → 出处」产品化，降低总结幻觉难查的问题。
- 与 [2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md](2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md)、[2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md](2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md) 同属 Agent Skills / `SKILL.md` 生态；若本机 Claude Code / Codex / WorkBuddy 要「啃长 PDF」，可试此仓（先核 MIT、依赖与是否需 `npx skills add`）。
- 与 [2026-10-21-NotebookLM-Video-Overview系统提示词里的共创工作流.md](2026-10-21-NotebookLM-Video-Overview系统提示词里的共创工作流.md) 对照：NotebookLM 偏云端多模态概览；learn-from-materials 宣称**优先离线、本地 Agent 跑**。

## 相关笔记
- [2026-11-04-Understand-Anything把任意代码库变成可交互知识图谱.md](2026-11-04-Understand-Anything把任意代码库变成可交互知识图谱.md)
- [2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md](2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md)
- [2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md](2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md)
- [2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md](2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md)
- [2026-10-21-NotebookLM-Video-Overview系统提示词里的共创工作流.md](2026-10-21-NotebookLM-Video-Overview系统提示词里的共创工作流.md)
