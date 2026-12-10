# Claude Design 省 Token：导出 HTML，交给本地 Claude Code 维护

- Source: [@dotey](https://x.com/dotey) ([status/2108574361443504625](https://x.com/dotey/status/2108574361443504625)), 2026-10-09
- 背景：回复有人说 Claude Design 一版产品设计几乎烧完一周 Token
- Captured for: local Workbuddy / Loci archive

## 一句话

先在 Claude 网站把设计稿迭代到满意 → 导出 HTML 下到本地 → 之后只让 Claude Code 当本地网页维护，不再依赖 Claude Design 网站会话。

## 步骤

1. Claude Design / Artifacts 里做到完整满意版。
2. 导出为 HTML，下载到仓库或本地目录。
3. 后续提示：把该 HTML 当作本地网页更新（改布局、改文案、加交互），勿再开昂贵的 Design 长会话。

## 作者演示

- 仓库示例：[JimLiu/baocut](https://github.com/JimLiu/baocut)
- `npm i && npm run dev:designs` → `http://localhost:4331/`

## 与设计系统笔记的关系

默认 AI UI 同质化问题见 `2026-10-20-做前端时先导入设计系统，避免默认AI风（shadcn同质化）.md`；本条专讲「网站出初稿 → 本地维护」的成本路径。

## 关键词

Claude Design, HTML export, Token 节约, Claude Code, 本地原型
