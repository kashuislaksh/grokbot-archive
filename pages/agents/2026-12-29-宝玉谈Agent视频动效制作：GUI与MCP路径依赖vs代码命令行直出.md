# 宝玉谈 Agent 视频与动效制作：GUI/MCP 路径依赖 vs 代码与命令行直出

- Source:
  - 宝玉长帖 [dotey/2137618016510570693](https://x.com/dotey/status/2137618016510570693)（2026-12-29 02:33 北京时间）
  - 宝玉引用旧帖 [dotey/2130458764897828934](https://x.com/dotey/status/2130458764897828934)（2026-12-09 08:25 北京时间）
  - 讨论回复：[dotey/2137633467227685002](https://x.com/dotey/status/2137633467227685002)、[dotey/2137648536535835022](https://x.com/dotey/status/2137648536535835022)、[dotey/2137650670165467150](https://x.com/dotey/status/2137650670165467150)（与 @mitu1625、@suwakopro 交流）
- Captured: 2026-12-29 08:36 +08:00
- Evidence: x-thread

## 一句话结论

用 MCP 让 Agent 操控 AE/Blender 等 GUI 软件虽比人工点鼠标快，但本质仍是旧时代人的路径依赖；Agent 最擅长、成本最低的交互是文本、命令行与代码，未来的视频剪辑与动效制作会走向“人提意图 → Agent 写代码渲染并抽帧自检 → 人看成片提修改意见”。

## 核心论点拆解

1. **GUI 与 Computer Use 对 Agent 天生低效**：AE、Blender 的图形界面是为人设计的；Agent 靠多模态看图找按钮点击路径长、效率打折。
2. **MCP 仍绕了一圈**：MCP 不必看屏幕，且开着软件方便人随时预览微调，但对 Agent 而言界面毫无用处，状态锁在软件工程里，每次要知道当前改成了什么还得额外发指令查询。以第三方 Blender MCP 为例，其核心工具 `execute_blender_code` 做的就是把 Agent 写的 Python 代码发进 Blender 执行——绕了一圈最后跑的还是代码。
3. **代码直出的门槛已被 Agent 抹平**：3Blue1Brown 早就用自研 Python 动画引擎 Manim 做数学动画，过去门槛高是因为人要手写代码；现在写代码的主体换成了 Agent。宝玉提到在 Opus 5.5 之后，让 Agent 剪辑视频甚至不需要专门的 Skill，直接描述需求即可做得不错。
4. **未来工作流与普及节奏**：人说清楚想要什么 → Agent 写代码、渲染并自己抽帧检查 → 人只需看成片提反馈（不必打开 Timeline 编辑器，播放器加标记工具即可）。在评论区与 @suwakopro 讨论到全自动渲染反馈循环（如 skydive）时，宝玉认为先行者不惜代价找到正确方向后，后来者卷成本，只要成本下去就必然普及。

## 相关旧笔记

- [2026-12-09-Opus-5.5后：Agent剪辑已能替初级剪辑师Alex-Sabba.md](./2026-12-09-Opus-5.5后：Agent剪辑已能替初级剪辑师Alex-Sabba.md)
- [2026-12-20-OpenAI内部视频剪辑协作工具Cutroom：多人审片与Agent按轮改片.md](./2026-12-20-OpenAI内部视频剪辑协作工具Cutroom：多人审片与Agent按轮改片.md)
