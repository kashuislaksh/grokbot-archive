# baocut：GPUI 踩坑后换回 Electron（给 Agent 友好开发）

- Source: [@dotey](https://x.com/dotey) ([status/2112552063640997984](https://x.com/dotey/status/2112552063640997984))；背景讨论 [@HiTw93](https://x.com/HiTw93) ([status/2112526198807183766](https://x.com/HiTw93/status/2112526198807183766))；代码 [jimliu/baocut](https://github.com/jimliu/baocut)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-20
- 相关本地笔记：`2026-12-02-Agent做科普讲解视频：baocut-explainer-video-+.md`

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

## 续：Conductor 改为 Electron + Rust 本地服务；宝玉认为这是适合跨平台 Agent 应用的选型（2026-11-26 早批）

- Source: [@dotey/2125407527366185075](https://x.com/dotey/status/2125407527366185075)（2026-11-25 09:53 北京时间），引用 [@charlieholtz/2125351294965805147](https://x.com/charlieholtz/status/2125351294965805147)（Charlie Holtz，2026-11-25 06:10 北京时间）
- 自引旧帖说明原因：[@dotey/2125407697759547603](https://x.com/dotey/status/2125407697759547603)（09:54），引用 10 月 20 日本笔记所记的 [@dotey/2112552063640997984](https://x.com/dotey/status/2112552063640997984)
- 同线程：[@wwwgoubuli/2125432736399966287](https://x.com/wwwgoubuli/status/2125432736399966287) 主张 Electron + Go 本地进程（Go 同时支持 stdio 与 HTTP，重活再调 Rust）；宝玉问「Go 写 wasm 感觉如何？」[@dotey/2125433885127553487](https://x.com/dotey/status/2125433885127553487)（11:38）。[@rubychen2001/2125411015919845499](https://x.com/rubychen2001/status/2125411015919845499) 问能否用 Electron 做开发、再让 Agent 1:1 出一个高性能发布候选，宝玉回「可以试试看」[@dotey/2125411989862105234](https://x.com/dotey/status/2125411989862105234)
- Captured: 2026-11-26 08:30 北京时间 @dotey 早批
- Confidence: Conductor 的三项加速数字和安装包变大，来自 Charlie Holtz 原帖，本批未打开 Conductor 产品页或独立跑分。宝玉的判断是对这种技术选型的经验性评论，依据仍是他此前在 baocut 上从 GPUI 换回 Electron 的体验。wwwgoubuli 的 Electron + Go 方案是个人推荐，不是对照评测。本批未观看 Conductor 原帖里的短视频。

Charlie Holtz 宣布 Conductor 前端已改成 Electron，本地服务仍用 Rust。他写：打开 workspace 快了 **71%**，从启动到渲染快了 **4.6 倍**，内存少了 **35%**；唯一缺点是安装包变大（约 **500MB**，以前约 **200MB**）。他说这件事讨论了几个月，现在可以「直接 prompt 完成」。

宝玉的判断是：Electron + Rust 本地进程服务能兼顾性能和开发效率，尤其适合跨平台的 Agent 应用。他马上又引用了 10 月 20 日那条 GPUI 踩坑帖，说明自己换回 Electron 的原因：编译快、有热更新、Agent 能在内置浏览器里验 UI，重渲染用 Rust 编成 wasm，转录/TTS 仍以 Rust worker 进程保留。这与本文前面的结论一致，只是多了一个可对照的产品案例。
