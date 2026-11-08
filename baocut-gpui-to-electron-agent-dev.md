# baocut：GPUI 踩坑后换回 Electron（给 Agent 友好开发）

- Source: [@dotey](https://x.com/dotey) ([status/2112552063640997984](https://x.com/dotey/status/2112552063640997984))；背景讨论 [@HiTw93](https://x.com/HiTw93) ([status/2112526198807183766](https://x.com/HiTw93/status/2112526198807183766))；代码 [jimliu/baocut](https://github.com/jimliu/baocut)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-20
- 相关本地笔记：`baocut-explainer-video-agent-skill.md`

## 一句话

宝玉在上一版 baocut 用 GPUI 后换回 Electron：性能/跨平台/对 AI 友好是真的，但编译慢、无热更新、Agent 难验证 UI，会拖垮人和 Agent 的迭代速度。

## GPUI 的坑（作者实测）

1. UI 稍复杂往往要 fork 改；有些能力原生不够。
2. Accessibility / 键盘操作支持偏弱。
3. Rust 编译吃 CPU 和磁盘极狠（作者环境：Mac Mini M4 16G + 1T）；不敢并行多开编译，后来把编译产物放到移动硬盘才缓解。
4. 编译时间长且无热更新：改一点 UI 要等几分钟到十几分钟，对人与 Agent 都是大成本。
5. Agent 验 UI 不友好：可用 computer use 看结果，但慢且贵。

## 为什么换回 Electron（可复用选型）

1. **编译快 + 热更新**：UI 改动能马上看到，迭代循环短。
2. **能跑进 Agent 内置浏览器**：验证不必每次开 computer use 去点桌面 App。
3. **重渲染用 Rust 编译成 wasm**：在浏览器里也能保住性能。
4. **转录、TTS 等仍用 Rust worker 进程**：Electron 需要时拉起，后台比纯 TypeScript + Node 更强（作者类比 Codex 做法）。

## 给本地 Agent / 桌面选型的判断

- 做「Agent 要频繁改 UI、并自己验收」的桌面工具时，优先看：**热更新是否存在、能否在内置浏览器里验、编译是否允许并行多任务**。
- GPUI / 纯原生 Rust UI 在性能与跨平台上有魅力，但可能把瓶颈从「写代码」挪到「等编译 + 验 UI」。
- 混合路线可记一笔：Electron 管壳与热循环，重活 wasm / Rust worker。

## 不适合当作

- 「永远不要用 GPUI」的绝对禁令（场景、团队、机器资源不同）
- 对 HiTw93 全文技术栈综述的完整摘要（那篇是另一条线）

## 本地归档备注

- 关键词：baocut, GPUI, Electron, 热更新, Agent 验证 UI, wasm, Rust worker, AI Coding 桌面选型

## 跟进（2026-11-07）

- 宝玉再次引用本帖提醒「如果你打算用 GPUI 之前可以看看这篇」([status/2119108669392720336](https://x.com/dotey/status/2119108669392720336))；回 @chunxiangai「GPUI 除了 webview 没有任何缺点，比原生更原生」的说法：「其实坑挺多的，不是适合所有场景」([status/2119108285316153572](https://x.com/dotey/status/2119108285316153572)，对方原帖 [status/2119056820467896372](https://x.com/chunxiangai/status/2119056820467896372))。
