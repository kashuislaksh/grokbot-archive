# 宝玉谈 AI Coding 工程实践：SDD 取舍、Plan Mode 退潮与模型 vs Harness

- Source:
  - SDD 与 Plan Mode 长帖：[@dotey 2135673800440127872](https://x.com/dotey/status/2135673800440127872)（2026-12-23 17:48 北京时间）及回复 [@dotey 2135872320128315513](https://x.com/dotey/status/2135872320128315513)（回应 [@chenzhao1593](https://x.com/chenzhao1593/status/2135708896203575771)）
  - 延伸引文：Ayman Nadeem [`Plan mode is dead`](https://www.aymannadeem.com/artificial/intelligence,/developer/tools/2026/09/24/plan-mode-is-dead.html)（2026-09-24，Boris Cherny 评论认同）
  - 模型 vs Harness 讨论：[@dotey 2135676036016669092](https://x.com/dotey/status/2135676036016669092)（448 赞 / 10.6 万浏览）及后续回复 [@dotey 2135772464202621329](https://x.com/dotey/status/2135772464202621329)、[@dotey 2135764541774684648](https://x.com/dotey/status/2135764541774684648)
  - 附：AI 时代招聘考核 [@dotey 2135576013321179363](https://x.com/dotey/status/2135576013321179363)（回应 [@youngcnhe](https://x.com/youngcnhe/status/2135565900602577232)）
- Captured: 2026-12-24（北京时间）
- Evidence: x-thread（外部作者观点与社区讨论）

## 一、SDD（Spec-Driven Development，规范驱动开发）的取舍

- **核心原则**：不要为了 SDD 而搞 SDD。管理者推 SDD 的初衷往往是怕团队不动脑子、生成几千行看不懂也难维护的代码。
- **何时有用**：用于复杂新功能或多人协作对齐，借助写文档帮**人自己**理清业务逻辑与边界条件。
- **为何不必重度化**：
  1. **代码才是唯一真相**：需求一改代码一动，文档立刻过期；要么持续同步，要么把规范文档当**一次性草稿用完即扔**，不要变成维护负担。
  2. **给 Agent 写提示词只抓三件事**：① 问题定义清楚；② 验收标准写明白；③ 告诉它如何验证并交付**可视化验收报告**（图片、视频、测试脚本结果）。
  3. **日常改动与小 Bug 无需走 SDD**，直接讲清现象与预期让 Agent 动手；推荐**小步快跑 + 持续集成**（每次一个小功能/一个 Bug，保证每版可独立运行，便于人机快速验收）。
  4. **原型先行**：[@chenzhao1593](https://x.com/chenzhao1593/status/2135708896203575771) 指出给传统企业做小工具时，先把可操作原型放到老板面前比提前写需求管用得多，涉及报价和业务规则再落书面验收条件；宝玉高度认同（“+1，尤其是现在做原型成本大幅下降”）。

## 二、Plan Mode 退潮（引 Ayman Nadeem《Plan mode is dead》）

- 一线 AI 编程趋势正在变轻，连专门的 Plan Mode 也不再被普遍推荐；Nuanced 开发者 Ayman Nadeem 撰文 [`Plan mode is dead`](https://www.aymannadeem.com/artificial/intelligence,/developer/tools/2026/09/24/plan-mode-is-dead.html)，Claude Code 创建者 Boris Cherny 在评论区直言认同：“Plan Mode 过去很有用，现在已经没用了”。
- 重度规范/规划先行的三个坑：
  1. **“做规划”≠“写规划文档”**：AI 生成的大而全规范文档又长又工整，人看几眼就走神，反而抓不住重点。
  2. **僵化线性流程违背真实思考**：很多问题要等 AI 先跑出一版才能暴露没想周全之处。
  3. **规划融入连续执行循环**：早期模型弱、返工贵才需要“列计划 → 审批 → 执行”；如今 Agent 能自查代码库、跑测试改错，已演变为“理解 → 试做 → 检查 → 澄清调整 → 继续执行”的连续循环。

## 三、模型重要还是 Harness 重要？

- **宝玉原观点**（448 赞 / 10.6 万浏览）：当然是**模型更重要**。
  - 反例 1：Codex 的 Harness 极好（很多 Harness 抄其 UI 和交互），但 GPT 模型弱的时候也没啥人用。
  - 反例 2：Antigravity（AGY）的 Harness 做得很烂，但 Gemini 模型好用后也不是不能忍受。
- **社区纠偏与补充**：
  - [@SuperKZinnia](https://x.com/SuperKZinnia/status/2135756302882398564) 指出“可是 harness 不是 ui 和交互呀”；宝玉坦承回复：“你说的对，是我说的不严谨”。
  - [@ai_pmer](https://x.com/ai_pmer/status/2135756916659990790) 认为 AGY 的 Harness 没那么烂、只是体验不太友好和主流；宝玉回复“是的，越来越好了”。

## 附：AI 时代研发招聘怎么考

- 针对 [@youngcnhe](https://x.com/youngcnhe/status/2135565900602577232) 提到很多公司仍偏传统代码考核、AI Native 考察浮于表面，宝玉建议：**传统能力与 AI 能力两者都应考**，综合评估；其中**现场用 AI 写点东西、修复 Bug** 是很好的实战考察方式。
