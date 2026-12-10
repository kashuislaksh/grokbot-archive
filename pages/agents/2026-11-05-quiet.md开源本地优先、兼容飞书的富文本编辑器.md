# quiet.md：开源本地优先、兼容飞书的富文本编辑器

- 作者帖：[@s1dashu](https://x.com/s1dashu/status/2117948239349534937)；宝玉转发：[@dotey](https://x.com/dotey/status/2118035176081015047)
- 官网：[quiet.md](https://quiet.md)
- GitHub：[s1dashu/quiet-md](https://github.com/s1dashu/quiet-md)（MIT，名称/图标除外）
- Captured: 2026-11-05 09:00 SGT @dotey 批次

## 一句话
Rust + GPUI（无 WebView）的本地优先笔记/文档编辑器，兼容飞书（Lark）DocxXML 多数块；Beta：macOS 13+ Apple Silicon、Windows 10 2004+ x64；百万字文档打字约 **~5ms/帧**（作者称 P95 ~5.78ms）。

## 要点
- **本地**：默认无账号、默认离线；笔记为本地 **XML**，Claude Code 等 agent 可直接读写。
- **飞书兼容**：多数块与交互，**不含云协作**。
- **主题**：Craft / 飞书 / Notion / Obsidian；导入 MD/飞书；导出 MD/PDF。
- **安装**：约 18MB（Mac）/ 14MB（Win）；Mac 已公证；默认库 `~/Documents/Quiet.md`。
- **v0.1.4（约 2026-11-05）**：应用内自动更新 + 暗色模式。

## 为何值得记
飞书文档格式的**本地、可被 agent 读写**替代路径；GPUI 原生性能叙事与 Baocut 等同源栈可对照。

## 关键词
quiet.md, Feishu, Lark, DocxXML, GPUI, Rust, local-first, Claude Code
