# baocut：会话里接入 Design / Design System（commit 7aa049e8）

- Source: [@dotey](https://x.com/dotey) ([status/2109482425722057154](https://x.com/dotey/status/2109482425722057154))；commit [7aa049e8](https://github.com/JimLiu/baocut/commit/7aa049e8), 2026-10-11～12
- 产品: [baocut.com](https://baocut.com) / [JimLiu/baocut](https://github.com/JimLiu/baocut)
- Captured for: local Workbuddy / Loci archive

## 一句话

把 Claude Design（canvas）与 Design System 编辑器 1:1 迁进 BaoCut 会话：工作区 Tab 里打开设计/设计系统，批注随下一条消息发出；并提供 design / design-system 内置 Skill 与 Agent 工具。

## Commit 要点（7aa049e8）

- **Design canvases**：`packages/design-runtime`、`packages/design`、`apps/design-editor`；Web 编辑器走独立 loopback 主机名。
- **Design systems**：`packages/design-system-runtime` 等；可批注 tokens、type styles、components、assets、sections。
- **导出**：整设计 HTML 或 PDF（桌面另存 / Web 下载）；artboard 同路径；导出上限约 256 MB。
- **Agent**：中英混排的 design / design-system skills 与 tools；会话线程、工作区 Tab、Space 都能出设计产物。

## 作者动机与注意

- 逆向最新 Claude Design 后，发现 GPT-6.1 Sol + Claude Design Skill（默认带 Design System Skill）设计能力明显提升。
- 本想只做视频剪辑 Agent，忍不住加了 Claude Slides 与 Claude Design。
- 理论上可只当 Skill；但 Skill  alone 难支持编辑/标记，故先集成进 App。
- 试用：本机跑 baocut，会话选 design skill；强项仍是视频（本地转录、字幕翻译、切片等）。

## 试原型相关

见 `2026-10-23-Claude-Design省Token：导出HTML，交给本地Claude.md`：Claude 网站做好设计 → 导出 HTML → 本地用 Claude Code 维护，省 Token。

```
npm i && npm run dev:designs
# http://localhost:4331/
```

## 关键词

baocut, Claude Design, Design System, design-runtime, Skill, 7aa049e8, GPT-6.1 Sol
