# 宝玉：用 AI 处理 GitHub PR / Issue 的流程

- Source: [@dotey/2127192584267395428](https://x.com/dotey/status/2127192584267395428)（2026-11-30 08:06 北京时间；配两张流程图）
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 这是宝玉自己摸索出的工作流，不是官方规范。流程图与正文来自原帖；本批没有核对他实际仓库里的脚本或模板。

## 一句话

先让 AI 判断「这个问题值不值得解决」，再拿它自己的方案去对照 PR，分成可直接合并、先合并再 followup、或关闭后自行实现但保留 co-author 三类，并且合并前必须本地验证、给出前后对比证据。

## 流程

1. 先分析这个 PR 或 Issue 要解决什么问题。
2. 这个问题是不是值得解决？不值得就直接拒绝。
3. 如果值得解决，或只有一部分值得解决：你（AI）来做会怎么做？
4. 对照 AI 自己的方案和 PR 的修改，评估 PR 和处理方案，分成三类：
   - **A) 可以直接合并**：质量很好，比 AI 给的方案效果更好或差不多。
   - **B) 先合并再 Followup**：PR 本身没大问题，但有些细节不够好。先在一个 WorkTree 里合并 PR，再添加 followup，最后合并进 main。
   - **C) 不采用 PR，自己实现，但加 co-author**：问题确实存在，但 PR 思路不同或有其他问题，不如自己实现。关闭 PR，自己实现，并把原作者加为 co-author，以尊重其劳动。
5. **要本地验证和给证据**：合并前要本地验证，给出 PR 合并前和合并后的对比截图或报告。

## 为何值得记

这套流程把「值不值得做」放在改代码之前，又用 AI 的独立方案当对照，而不是一上来就帮投稿者圆场。WorkTree 隔离、followup 与 co-author 的处理，和既有的证据门禁、worktree 不遗留等用法是同一条线上的。可与 `dotey-agent-verification-five-practices.md`、`agent-usage-practice-checklist.md` 对照。

## 关键词

GitHub, PR review, Issue triage, co-author, worktree, verification, 宝玉

