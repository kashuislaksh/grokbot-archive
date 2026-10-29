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
