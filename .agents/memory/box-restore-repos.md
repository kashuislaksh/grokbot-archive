# Grok Bot 电脑更新/重置后：恢复本地仓库

- Purpose: 本机（本 bot）在 Update Bot's Computer / Reset 之后，把远程归档仓与周边状态恢复到可 push/pull 的 checklist
- Primary remote: `https://github.com/kashuislaksh/grokbot-archive.git`
- Local clone: `/workspace/repos/local-archive`
- Companion skill: 「Restore repos after box update」（聊天里用 / 或 @ 调用；更新后优先跑该 skill）
- Date: 2026-10-28
- Confidence: 本环境运维 runbook（非推文归档）

## Update vs Reset

| | Update Bot's Computer | Reset |
|---|---|---|
| 意图 | 换到新实例，尽量保留文件与登录 | 回到上次快照 |
| apt / 已装 CLI | **不保留**——`gh` 等需重装 | 视快照而定 |
| 未同步工作 | 通常还在 workspace | **可能丢失**近期未 push 内容 |
| 建议 | 恢复场景优先用 Update | 勿在 Update 够用时劝用户 Reset |

持久 agent **stores**（`/cursor/stores/...`）与 `/workspace` 分离；两边都要核对。

## 恢复步骤

### 1. 盘点

```bash
ls -la /workspace/repos
ls -la /workspace/repos/local-archive 2>/dev/null
gh auth status
```

记下：克隆是否在、是不是 git 仓、是 auth 挂了还是目录没了。

### 2. 认证

- `gh` 缺失：先安装，再 `gh auth login`
- 已装但登出：同样走 login
- 设备码 / 浏览器一步：用 `request_box_help` 把桌面交给用户；**绝不**让用户把 token 贴进聊天

### 3. 克隆或刷新（本仓默认）

```bash
mkdir -p /workspace/repos
```

- **目录缺失或不是 git 仓**：

  ```bash
  gh repo clone kashuislaksh/grokbot-archive /workspace/repos/local-archive
  ```

- **克隆已在**：

  ```bash
  git -C /workspace/repos/local-archive fetch origin
  git -C /workspace/repos/local-archive status
  ```

  仅在 working tree 干净且跟踪 `origin` 时 fast-forward `main`；**有未 push 提交时先问用户**，不要丢。

### 4. 校验

```bash
git -C /workspace/repos/local-archive remote -v
git -C /workspace/repos/local-archive status
git -C /workspace/repos/local-archive log -1 --oneline
ls -la /workspace/repos/local-archive
ls -la /workspace/repos/local-archive/briefs /workspace/repos/local-archive/pages /workspace/repos/local-archive/clippings /workspace/repos/local-archive/assets /workspace/repos/local-archive/.agents
```

- remote 应为 `https://github.com/kashuislaksh/grokbot-archive.git`
- 根目录应见 `AGENTS.md`、`README.md`、`briefs/`、`pages/`、`clippings/`、`assets/`、`.agents/`（Canon 架构）；不应再出现旧的 `inbox/`、`sources/`、`quant/`、外层 `transcripts/`
- 用 `gh auth status` + remote URL 确认可推；**不要**为了试推而造空 commit

### 5. 重装缺失 CLI

只装工作流缺的：`gh`、`git`、用户点名的 runtime。Update 后 apt 包默认没了。

### 6. 周边状态（本 bot）

检查 store（勿臆造 schema，只确认文件还在）：

```bash
ls -la /cursor/stores/store-f1e0b15b-4443-408f-aaa9-86522fd2ee8a/x-watch/
```

当前可见示例（以当时目录为准）：`vpszdm-restock-alerts.json`、`tibo-codex-alerts.json`。缺失时：**不要**自行发明字段重写；告知用户，仅在用户要求且已知 schema 时再种子化空状态。

### 7. 回报用户

一句话说明：哪些路径已 clone / pull、auth 是否 OK、还缺什么。

## 禁止

- 未经确认：`git push --force`、`git reset --hard`、删掉脏克隆
- Update 够用时推荐 Reset
- 把 token / `gho_` 写进聊天或笔记

## 与实践清单的关系

仓库内容恢复后，日常跑 Agent 仍对照 `pages/agent-usage-practice-checklist.md`（粒度、并行窗、AGENTS.md 清 worktree 等）。本文件只负责「机器换新后仓还在不在」。

## 关键词

Update Bot's Computer, Reset, gh auth, grokbot-archive, local-archive, store, x-watch
