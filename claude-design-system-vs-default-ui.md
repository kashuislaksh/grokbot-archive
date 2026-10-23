# 做前端时先导入设计系统，避免默认 AI 风（shadcn 同质化）

- Source: [@dotey](https://x.com/dotey) ([status/2112598829870575718](https://x.com/dotey/status/2112598829870575718))；上游提示词讨论 [@jakevin7](https://x.com/jakevin7) ([status/2112244985156481059](https://x.com/jakevin7/status/2112244985156481059))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-20

## 一句话

前沿模型（如 Claude）不指定时，默认就会走一套常见组件栈（常含 shadcn/ui），做出来千篇一律；要有辨识度，先建立或导入设计系统，再让 PPT、网页、视频都沿用同一套。

## 可复用做法

1. **不必硬提示「请用 shadcn」**：作者经验是这类默认已经训得很足，刻意指定反而容易更同质。
2. **先搞设计系统（Design System）**：导入现成的，或自己做一版；Claude Design 也强调这一步，用来对抗默认审美疲劳。
3. **跨载体复用同一套**：网页、PPT、甚至视频都绑同一设计系统，风格才能一致，而不是每一件都像「AI 默认站」。
4. **开源设计系统可直接用**：作者举例直接用 Adobe 的设计系统，至少不算难看。

## 和上游「指定库」提示词的关系

上游有人推荐统一指定 UI/图标/动画/布局/拖拽/状态库来 oneshot 前端。这条笔记补的是另一面：统一指定成熟库能出活，但全市场都这么做时会审美疲劳；用设计系统拉开风格，比再堆一层「请用某某库」更有效。

## 给本地 Agent 的提示

- 接到「做个网页 / 演示 / 视频」时，先问或先落：用哪套设计系统 / 品牌色与组件约定？
- 若用户没指定，优先提案导入一套现成设计系统，而不是默认 shadcn 皮肤再交差。

## 关键词

Claude Design, 设计系统, Design System, shadcn/ui, AI 默认 UI, 审美疲劳, Adobe 设计系统, 前端提示词

## 相关笔记

- `claude-design-export-html-local.md`：Design 出满意稿后导出 HTML，本地 Claude Code 维护以省 Token
- `baocut-design-and-design-system-sessions.md`：baocut 会话内嵌 Design / Design System
