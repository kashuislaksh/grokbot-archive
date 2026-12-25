# Boris Cherny 如今如何使用 Claude Code：Projects、云端、Auto Mode 与 12 条实战习惯

- Source: [宝玉 X Article 译文](https://x.com/dotey/status/2135871874693206425)（[X Article](https://x.com/i/article/2135868270469070848)）；原文：Boris Cherny（@bcherny）[`This is how I use Claude Code today`](https://x.com/bcherny/status/2135821781680509089)（2026-12-23，14 条 X 长帖）
- Captured: 2026-12-24（北京时间）
- Evidence: x-article / x-thread（完整译文已归档至 [clippings](../../clippings/2026-12-24-宝玉译：Boris-Cherny如今如何使用Claude-Code.article.md)）

## 一句话

Claude Code 创建者 Boris Cherny 系统复盘了自己在 2026 年底的全新工作流：相比一年前，**5 处核心用法彻底改变**（从多终端标签页迁至 Projects 与云端无人值守、默认开启 Auto Mode、改用高层次目标提示词、把 PR 审查/托管/审批交给 Claude），**唯一没变的是端到端自我验证**。

## 过去 vs 现在（5 变 1 不变）

| 维度 | 过去 | 现在 |
| --- | --- | --- |
| 在哪里写代码 | 开一堆终端标签页，在多本地检出目录间切换 | 95% 用 Projects，5% 用 Slack 里的 Tag（极少用 CLI） |
| 在哪里运行 | 自己的笔记本（不能合盖、维护 worktree、tsc 跑崩） | 全云端无人值守（几小时到几周），仅本地杂活用本地会话 |
| 执行命令 | 一遍遍点“同意” | Auto Mode（第二个 Claude 自动判行，`/permissions` 调教） |
| 怎么交代任务 | 一步步写清步骤并紧盯进度 | 给高层次目标与数据入口，不规定执行细节 |
| 审查和审批 PR | 由人来做 | 绝大多数代码审查、PR 托管跟进（stewarding）与审批交给 Claude |
| 怎么保证质量 | 让 Claude 自己检查成果 | **没变，依然是最关键的护城河** |

## 12 条实战习惯提炼

1. **95% Projects + 5% Slack Tag**：同时开多个 Projects 处理大块任务，由 Claude 自主编排子智能体，仅在需要协助时主动冒泡，避免人类注意力在多终端标签页间被切碎。
2. **全面迁往云端**：约半年前彻底迁至云端，摆脱本地多份检出目录、旧 git worktree 清理和并行 `tsc` 卡死笔记本的问题。
3. **默认全场景 Auto Mode**：Pro/Max/Ultra/Team 免费内置，由第二个 Claude 评估工具调用风险并放行；误拦时用 `/permissions` 放行一次或永久放行。
4. **给 Claude 端到端自验闭环（唯一不变的核心）**：接入内置 iOS 模拟器、Chrome 扩展或 Docker 容器，最佳落地是在 `.claude/skills/` 下建 `verify` 技能（支持按目录层级嵌套）。
5. **高频使用 Routines（例行任务）**：每周自动清理死代码、Fuzz 测试、固化已上线实验代码、修偶发失败测试（flaky tests）、优化 CI、减包体、同步文档。
6. **高层次目标提示词**：不再要求“跑 5 遍记到 `results.txt` 再另起 Agent 检查”，而是直接要求“用 CI 数据从根因修掉所有偶发失败测试，查彻底，每周做一次”。
7. **把日常工具与 MCP 全接给 Claude**：每个会话默认接入 GitHub、Datadog、Slack、BigQuery、Google Docs 等内部工具，让模型与人拥有完全一致的上下文。
8. **把产品/设计原则与威胁模型写进仓库**：在仓库中维护 `docs/PRODUCT.md`、`docs/DESIGN.md`、`docs/SECURITY.md`；其中**威胁模型**尤其关键，能避免模型因缺少边界定义而按最坏情况过度保守。
9. **PR 审查、托管跟进与审批全面自动化**：Anthropic 内部绝大多数审查、修复测试/构建失败、处理评审意见直至合入的 stewarding 与审批由 Claude 完成；可按需选 `/code-review low/medium` 等思考力度或在 CI 自动跑。
10. **用 Claude 优化一切**：从 Opus 4.8 起性能优化能力突飞猛进，配合自验闭环用于压缩 P90 CI 耗时（如压到 5 分钟内并每周持续调优）、减小打包体积、把页面加载压到 500ms 以内。
11. **生成交互式制品（interactive artifacts）与讲解视频**：接手新仓库或评审复杂系统时，让 Claude 生成可交互制品或约 15 秒带语音旁白的架构讲解视频，附在 PR 或团队方案讨论中。
12. **把“觉得太难的事”放大一个量级交给新模型**：模型每 1–2 个月显著升级，Opus 5.6 能接的活远超 Opus 4；别只修一个测试或一个 Bug，直接让它接管全量测试、反馈队列或整套系统设计，现在搞不定就一两个月后再试。

## 延伸链接

- 原文长帖：[Boris Cherny @bcherny](https://x.com/bcherny/status/2135821781680509089)
- 完整中文译文：[clippings/2026-12-24-宝玉译：Boris-Cherny如今如何使用Claude-Code.article.md](../../clippings/2026-12-24-宝玉译：Boris-Cherny如今如何使用Claude-Code.article.md)
- Auto Mode 默认化：[Auto mode is now the default in Claude Code](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
- Anthropic 代码审查实践：[How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/) · [Claude Code Review](https://claude.com/product/code-review)

## 2026-12-25 补充：宝玉摘录第 11 条“15 秒架构讲解视频”提示词

- 宝玉单独转发点赞第 11 条（[@dotey](https://x.com/dotey/status/2135993548679827766) / [@bcherny 原帖](https://x.com/bcherny/status/2135821803000156538)），称自己也常用 AI 做视频解释代码库或概念，但 Boris 的提示词更精简：
  > `Make an explanatory video with audio narration explaining how the architecture of this repo works. Aim for 15 seconds or so.`
