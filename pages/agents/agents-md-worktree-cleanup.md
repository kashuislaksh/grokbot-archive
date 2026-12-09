# AGENTS.md 规则：Agent worktree 用完必须清掉

- Source: [@dotey](https://x.com/dotey/status/2115314783503196605)（2026-10-28 ≈13:28 SGT），引用 [@marcoscamara01](https://x.com/marcoscamara01/status/2114766888651858085)（41 个 worktree / 约 45GB 残留吐槽）
- 规则示例出处：[JimLiu/baocut AGENTS.md](https://github.com/JimLiu/baocut/blob/main/AGENTS.md)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-28

## 一句话

别靠人手清 git worktree：在 AGENTS.md 写死「任务结束必须删 worktree/分支（及专用 target）」，让 Agent 自己收尾。

## 规则要点（宝玉摘录）

- 范围：含 subagent 的 `.claude/worktrees/agent-*` 等。
- 完成时必须删除该 worktree 及其分支；专用 cargo target 一并删。
- 删除前二选一：合并进 main；或不合并则先提交未提交改动到该分支，打 `archive/<worktree名>` tag，再 `git worktree remove` + `git branch -D`。
- 编排 subagent 的会话负责收尾它派生的 worktree。
- 确需保留（待用户裁决、冲突待解）须在最终回复点名路径与原因，不得默默留下。

## 关键词

AGENTS.md, git worktree, Claude Code, Codex, 磁盘清理, BaoCut

## 追加 2026-10-28 夜：推广到所有「干完活不收拾」的地方

网友 [@randy102488](https://x.com/randy102488/status/2115452572052140481)：临时文件、测试分支、后台进程等都可写成 AGENTS.md 收尾规则，比事后手动清理靠谱；宝玉回「对，很多类似的事情都可以」（[status/2115461953946861974](https://x.com/dotey/status/2115461953946861974)）。

## 追加 2026-10-29 上午：并行一多还是绕不开 worktree

- Source: [@dotey](https://x.com/dotey/status/2115618084044349828)（≈09:33 SGT），引用 [@whileGreatHair](https://x.com/whileGreatHair/status/2115604264177500358)「请不要使用 worktree」
- 宝玉：以前也想能不用就不用；但并行任务一多、又要不互相干扰，还是绕不开。
- 云端并行替代不了本机：环境不全、很多功能验不了；云端成本也高。
- 与上文「用完必须清」不矛盾：该用时用，收尾仍按 AGENTS.md 删干净。

## 追加 2026-11-22 上午：不同模型不必拆成多个 AGENTS.md 文件，先在同一文件里分流

- Source: [@gantrols](https://x.com/gantrols/status/2123742014802169858) 问，不同模型是否需要不同的 Agents.md，有没有类似 `Agents.gpt-6-2-astra.md`、`Agents.claude-opus-5-5.md`、`Agents.gemini-4-neon.md` 的机制。宝玉回「AGETNS.md 里面分流一下」（原文如此，当是 AGENTS.md 的笔误）：[@dotey/2123996375117627865](https://x.com/dotey/status/2123996375117627865)（2026-11-21 12:26 北京时间）。
- 只是一句实践建议，没有展开分流写法。
- Captured: 2026-11-22 08:30 北京时间 @dotey 早批
