# REA：让 Agent 逆向没有源码的软件（+ baocut/Codex/CapCut 案例）

- Source: [@dotey](https://x.com/dotey)
  - 介绍帖 ([status/2108794629172682783](https://x.com/dotey/status/2108794629172682783)), 2026-10-10
  - Codex 注解 API ([status/2109417222724600172](https://x.com/dotey/status/2109417222724600172)), 2026-10-11
  - Computer Use 学 CapCut 字幕 ([status/2109470081776283941](https://x.com/dotey/status/2109470081776283941)), 2026-10-12
- 项目: [github.com/morluto/rea](https://github.com/morluto/rea)
- Captured for: local Workbuddy / Loci archive

## 一句话

REA（Reverse Engineer Anything）是 MCP：接到 Claude Code / Codex / Cursor 等后，可对无源码程序做本机逆向分析，给出证据链，再在你项目里复刻类似能力。安装：`npx rea-agents setup`（改配置前会备份并确认）。

## 能分析什么

- 原生程序：Hopper / Ghidra / IDA → 汇编与近似 C
- Electron：拆 ASAR，理模块与 IPC（常无需额外反汇编器）
- 另有 .NET、APK、固件、网站、抓包、合约字节码、Linux/macOS 运行时行为

分析在本机；目标程序不上传，但结果会进模型服务商（看各家政策）。

## 合规

仅合法逆向；授权与合规由使用者自负。项目声明与任何加密货币无关。

## 案例 A：Codex 内置浏览器「标记 → 评论 → 写入 composer」

提示模板：

```
Use REA 帮我分析下，Codex/ChatGPT App 中，浏览器的标记，然后附加标记内容到 composer 是如何实现的？发送的消息是什么？
告诉我需要怎么配合
```

「告诉我需要怎么配合」便于人辅助一次。分析后可让 Agent 做测试页验证。结论之一：OpenAI 提供 `document.oai.annotation.request()`（见 [annotations extensibility](https://learn.chatgpt.com/docs/annotations-extensibility#open-an-annotation-from-your-website)）；Cursor / Claude Code 当时不支持同类 API。

旁路解法（[@LinearUncle](https://x.com/LinearUncle)）：录屏走一遍流程，把录屏交给 Fable/Opus 复刻。

## 案例 B：Computer Use + REA 学 CapCut 动态字幕

不知道格式落盘与渲染路径时，让 Agent 用 Computer Use 点下载 Templates，同时监控网络与磁盘；点太慢后 Agent 自己拼 URL，最终下了约 2291 个 Templates。录屏复刻与 Computer Use 探路径可互补。

## 相关：用 REA 逆向 Claude Slides（同作者线）

先下载核心脚本/样式 → 装 REA → Skill 拆混淆 → 再用强模型重写成干净类型完整代码；也可「我要做一个同等好的 slides skill」间接还原提示词与行为，而不是硬抄原文。

## 关键词

REA, reverse engineering, MCP, Electron ASAR, Codex annotations, CapCut templates, Computer Use, Claude Slides
