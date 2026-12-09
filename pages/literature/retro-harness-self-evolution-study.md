# /retro 复盘式 Skill 自我进化靠谱吗？——Coding-Agent Harness 自我演化实证研究

- 论文：[How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation](https://arxiv.org/abs/2610.34938)（[PDF](https://arxiv.org/pdf/2610.34938)），arXiv 2026-10-26；作者 Christoph Treude（新加坡管理大学）、Sebastian Baltes（海德堡大学）
- 转述：[@dotey 中文长帖](https://x.com/dotey/status/2117706197797114009)（2026-11-04 03:51 北京时间），引用其 5 月旧帖 [「只有可程序验收的 Skill 才能自我进化」](https://x.com/dotey/status/2059434459783389397)

## 一句话
让 Claude Code（Opus 5.5）每修完一个 issue 跑 `/retro` 复盘并改 harness（CLAUDE.md、清单、配置），**7 次有效评估里只有 2 项彻底消除目标问题**，1 项部分减少，4 项无效，还有改动在无关任务上增加工作量；成功率看不出提升。

## 方法
- SWE-bench Verified 选 30 题（Django、SymPy、Astropy 等）；10 题随机 + 20 题来自已知有环境问题的仓库。
- 每题后跑 `/retro`，共 **125 条建议** → 实施 24 条 → 可测 11 条 + 作者对照 1 条 = 12 项。
- 评估：同仓库找一个确认会复现同类问题的新任务，原设置 vs 改后设置各跑 5 次，看 AI 是否还做那个想避免的动作。

## 发现
1. **大多有依据**：101/125 针对会话中真实事件；19 条与本次无关，其中 18 条是「加 lint/格式检查」（摘要口径：43 条 lint 相关建议中 18 条与发生的事无关），源于 `/retro` 指令本身把「没有提交前检查」算作发现。作者配好「提交前自动跑格式检查」后，5 次里 AI 一次都没读也没跑。
2. **13 次评估只有 7 次在原设置下真遇到目标问题**。有效的两项：
   - CLAUDE.md 写明 SymPy 用 `bin/test`、没装 pytest：先试 pytest 失败从 5/5 → 0/5。
   - Astropy「本来就会失败的测试清单」：在原始代码上重跑对比从 3/5 → 0/5。
3. 其余 5 项没覆盖下个任务的实际情况（清单里的失败测试和下次遇到的不是同一批）；只有 1 项从 5 → 2，4 项无变化。
4. **副作用**：Sphinx 清单写「不在清单里的失败都当成你自己造成的」，无关任务上额外对比 0/5 → 4/5，用时中位数 82s → 245s；有效那份 CLAUDE.md 顺带的「完成前跑格式检查」每次照做，88s → 156s。
- 各组成功次数最多差 1 次。

## 结论 / 可复用的做法
- **项目级通用事实**（用什么命令跑测试、依赖缺什么）写进 AGENTS.md / CLAUDE.md 长期有用；**环境快照类事实**（哪几个测试当前失败）换任务就过时。
- 评估一条 harness 改动要看三件事：问题有没有出现、AI 有没有读到这条改动、行为有没有变。保留的改动也要持续复评，过时说明可能无效甚至加活。
- 局限：每组仅 5 次、任务是特意挑的复现任务（可能高估效果）、只测一个工具和一个版本的 `/retro`、只涉及环境类问题。
- 与宝玉一贯观点一致：没有可自动验收标准的 Skill 很难靠 AI 自评进化；人指方向、AI 执行、做好版本管理可回退。

## 为何值得记
直接关系到「持续优化知识库/Skill/AGENTS.md」实践（见 agent-usage-practice-checklist.md）：复盘建议要筛，只沉淀通用事实，并给每条改动留评估与回滚。

## 关键词
/retro, harness self-evolution, retrospective adaptation, CLAUDE.md, AGENTS.md, Claude Code, SWE-bench Verified, skill self-improvement
