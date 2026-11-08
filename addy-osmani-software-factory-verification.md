# Addy Osmani：一天 3 万次合并，人看的是 AI 交上来的证据

- 视频：[AI Engineer · Who verifies the software factory?](https://www.youtube.com/watch?v=AnsXWH2_EBU)（约 18 分钟台上对谈）
- 中文长帖：[@dotey](https://x.com/dotey/status/2118164405594595702)（2026-11-05 10:12 北京时间）
- 嘉宾：Addy Osmani（Anthropic，Claude Code 开发者体验；前 Google Chrome ~14 年）× Manish Kapur（Sonar，产品与开发者关系）
- 相关既有笔记：addy-osmani-critical-thinking-agents.md（批判性思维/三种债）
- Captured: 2026-11-05 17:00 SGT @dotey 批次

## 一句话
Anthropic 日合并从 2026-05 约 **2500** 次涨到 9 月超 **3 万**；人不再逐行读代码，而是审 AI 交上的证据（端到端跑通、浏览器录屏、截图）。瓶颈从写码转到**验证**；给 AI 自检办法，产出质量可好 **2–3 倍**。

## Anthropic 审查流程（Addy）
1. **Claude 先审 + 像真用户试用**：E2E、浏览器打开、lint/工具检查；Hook 在每次改动后自动跑、尽快修 PR。自用代码审查产品，尽量自动化 review。
2. **把品味写进 CLAUDE.md / AGENTS.md**，审码时参考。
3. **人看证据**：UI 要浏览器实测录屏；手机/桌面要截图或录屏。目标是 AI 尽可能多交验证证据。

Claude.ai 网页重做：性能约 **3×**，短时间合并约 **3000** PR，工程师 + 设计师等多职能参与。

## 行业数字（对谈引用）
- CircleCI：分析约 **2800 万**次流水线，代码产出 **+59%**，但每 10 次往生产合并尝试有 **3** 次失败。
- Sonar 即将发布调查：用 AI 写码的开发者中 **76%** 说产出快到来不及验证；软件工厂采用率现约 **5%**，预计升至 **34%**（金融 **39%**）。

## 亮灯 vs 熄灯工厂
- **亮灯**：AI 规划/写/查/上线，人仍用判断与品味把关。
- **熄灯**：人退到定意图，只处理极端例外。
- Addy 对 2027 年底多数团队：**亮灯为主，带一些熄灯角落**。更多验证证据 → 越能往熄灯走。

## 企业三担心 + 标注
控制、权限、沙箱（智能体不越界）。AI 写的代码应在 PR 标注（审计 + 决定额外检查）；责任仍在发起人——「Claude 干的活，出事还是我修」。

## 验证偏好与建议
- Anthropic 多用：端到端、属性测试（规则 + 随机输入）、视觉回归。
- Manish 三层（零信任）：确定性扫描（SQL 注入等）→ AI 审逻辑/意图 → 供应链/CVE。注意 Sonar 卖检查工具。
- 宝玉建议：想少看代码先别关 Review，先要求 AI 交证据；从易出问题的界面开始要浏览器操作录屏。模型侧他点名 Opus 5.5 / Fable 后才更放心少 Review；Anthropic 还换过自研版本管理（见工程博客，未在本条展开）。

## 为何值得记
与「批判性思维」文互补：这篇给的是大厂实操——合并量级、证据类型、工厂光谱。对日常 Agent 工程：验收要端到端证据，而不是只看 diff。

## 关键词
Addy Osmani, software factory, verification, Claude Code, 30000 merges, lights-on, dark factory, AGENTS.md, Sonar

## 续：宝玉把「PR 必带截图」套到 Agent（2026-11-06）

- 原帖：[@dotey](https://x.com/dotey/status/2118569598379229219)（北京时间 13:02，引用上文 Addy 长帖）
- 做法：以前要求员工提交 PR 必须带功能修改截屏——至少截图前得测一遍；现在每次 Agent 任务完成，先让它自测验证，再生成效果截图给人看。很多时候 Agent **在截图过程中自己发现问题并顺手修**。
- 跟帖补充（[@dotey 回 @LiuGods](https://x.com/dotey/status/2118570828711276765)）：Codex 验证做得不错，但其截图常是**给自己看的中间结果**，有时仍需要人过一眼。
- 为何值得记：把 Addy「人看证据」落到个人可执行的门禁——截图既是交付物，也是逼 Agent 真跑一遍的强制点；和 checklist 里「验收要端到端证据」同向。

## 续 2：截图/录屏是给验收的人看的「证据」（2026-11-08）

- 原帖：[@dotey](https://x.com/dotey/status/2119261146364391846)（北京时间 10:50，引用上条「PR 必带截图」帖）
- 补充说明：截图或录屏重点是**给人看的**——Agent 要向验收的人类证明活干完、干好了。例：有人报 Issue 说评论有问题，直接把 Issue 丢给 Agent 修；它修的过程中也许自己截过图，但对人仍是黑盒，所以要它交出「证据」截图，看到就基本能确定真修好、没骗人。
- 与续 1 的区别：续 1 强调截图逼 Agent 自测（给自己看的中间结果），这里强调**交付给人的验收证据**。

## 相关后续长文（2026-11-08）

- [@addyosmani](https://x.com/addyosmani/status/2119332146485891501)《Your coding agents made you a manager》——把管 Agent 写成管理习惯清单（自检、上下文、CLAUDE.md 复利、计划/重置、不委派判断、编排税等）。见 [addy-osmani-coding-agents-made-you-manager.md](addy-osmani-coding-agents-made-you-manager.md)。
