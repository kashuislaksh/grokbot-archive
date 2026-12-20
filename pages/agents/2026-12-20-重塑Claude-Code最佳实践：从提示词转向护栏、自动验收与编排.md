# 重塑 Claude Code 最佳实践：从提示词转向护栏、自动验收与编排

- **Source**: [Rethinking Claude Code best practices（claude.dev 博客，Lydia Hallie，2026-12-16）](https://claude.dev/blog/rethinking-claude-code-best-practices/) · [@dotey 中文拆解](https://x.com/dotey/status/2134211770386407852) · [@ClaudeDevs 发布帖](https://x.com/ClaudeDevs/status/2133677663692947473) · [演讲视频](https://youtu.be/vlfCjWuv4es)
- **Captured**: 2026-12-20（北京时间）
- **Evidence**: `fulltext-verified`（已读 claude.dev 原文全文；全文备份见 [clippings/2026-12-20-Lydia-Hallie：重塑Claude-Code最佳实践.article.md](../../clippings/2026-12-20-Lydia-Hallie：重塑Claude-Code最佳实践.article.md)）

## 一句话结论

模型能连续跑数小时、一个人同时开很多会话之后，Claude Code 的最佳实践从「怎么写提示词」变成「怎么搭环境」：凡是人退出回路的地方，都要由模型、Harness（Claude Code 本身）或运行环境接手。人的精力集中在两头——开工前定清验收标准和边界，完工后按风险分级验收。

## 四部分框架：引导、审批、检查、编排

| 过去由人做的事 | 现在由谁接手 |
| --- | --- |
| 引导（steering） | 模型 |
| 审批（approving） | Auto mode |
| 说「不」 | deny 规则与运行环境 |
| 检查（checking） | 测试、Hooks、CI 与全新会话的审阅者 |
| 启动会话 | 人或一个主会话 |

### 1. 删掉多余指令
- CLAUDE.md 只留代码里看不出来的信息（例如某处仍在用旧数据源）和测试命令；目录结构、技术栈说明、「想得很深入」、全大写 IMPORTANT/MUST、逐步操作说明、几个月前为旧模型写的修补、格式这类工具能检查的东西都可以删。原文称，过时的「IMPORTANT: always use the auth helper」会让模型在不该用的地方也用它。
- 用 `/doctor prompt-audit` 对照当前模型找出不再需要的指令；`/context` 看 CLAUDE.md 占多少空间。保留的规则最好写明原因。
- 真正不能破的规则不要只写在 CLAUDE.md，改成 deny 规则、Hook 或 CI 检查。

### 2. 让 Auto mode 审批命令
- Auto mode 用单独的分类器（第二个模型）审查读写文件以外的操作；8 月起逐步成为默认权限模式。连续拦截 3 次（或累计 20 次）会回头问人。
- 原文引用 8 月的研究：1,053 名付费测试者在会话中途遇到一条明显危险的命令，只有约 **14%** 的人发现；同样的命令 Auto mode 拦截了 **89%**。原文提醒这只说明谁更擅长发现，不代表日常会话中这类命令出现或漏过的频率。
- 清理旧的 allow 规则：宽泛规则如 `Bash(*)` 会被忽略，但 `Bash(git push *)` 也会匹配 `git push --force`，从而绕过分类器。
- 在 `~/.claude/settings.json` 的 `autoMode` 里用自然语言写明信任的仓库/域名（`environment`）、允许（`allow`）、除非明确要求否则拦截（`soft_deny`）、即使要求也拦截（`hard_deny`），并保留 `"$defaults"`。`/auto-mode-setup` 生成初稿，`claude auto-mode critique` 找含糊或重复的规则。`claude -p` 需显式传 `--permission-mode auto`。

### 3. 对不可撤回的操作设 deny 规则
- 判断标准：错一次能不能撤回？写错代码能回退；丢掉未提交改动、读到密钥并进入会话记录则不能。
- deny 规则先于 Auto mode 分类器检查。示例在仓库根目录 `.claude/settings.json` 禁止 `Read(/.env)`、`Bash(git * --hard*)`、`Bash(git clean *)`、`Bash(gh pr merge *)` 等。
- 局限：必须从仓库根目录启动；Bash 规则只匹配命令文本（`git checkout .`、`sh -c '...'` 可绕过）；Read 规则只拦点名文件的读取（`grep -r` 或脚本仍可能打印）；已安装的 mod 在某些设置下可能压过 deny 规则。

### 4. 在沙箱中运行命令
- deny 规则看不到命令运行后做了什么：`npm test` 看似无害，但被攻陷的依赖可能读取 `.env` 并外发。
- `/sandbox` 由操作系统强制限制文件读写和网络；同一条 `.env` deny 规则在沙箱中也会在系统层生效。原文明确说沙箱擅长拦截失误，但**不是安全边界**。
- 建议设置 `autoAllowBashIfSandboxed: false`、`allowUnsandboxedCommands: false`、`failIfUnavailable: true`，并用 `credentials.envVars` 去掉令牌。仓库自带的 `.claude/settings.json` 可能放松甚至关闭沙箱，克隆后先看。Linux/WSL2 需先装 bubblewrap 与 socat；原生 Windows 没有沙箱。

### 5. 长任务放云端
- 沙箱只覆盖 shell 命令及其子进程；Read、Edit、WebFetch、MCP 服务器和 Hooks 都在沙箱外。云端会话在独立机器上跑仓库的新副本，关掉笔记本也继续。
- `.env`（若从未提交）、SSH 密钥默认不在云端；GitHub 令牌在请求离开机器后才加入；其他 API 密钥可作为 network secret，让 Claude 能用但看不到明文；默认网络只开放包仓库和 GitHub 等。
- 终端用 `/remote-env` 选环境后执行 `claude --cloud "..."`。需要 Pro、Max、Ultra、Team 或 Enterprise 套餐；API key、云厂商、零数据保留或客户自管密钥不可用。deny 规则和 Hooks 只在会话只有一个仓库时带过去，也不覆盖内置 GitHub 工具，真正阻止合并的是分支规则。

### 6. 先写验收测试，再让 Claude 跑应用
- 改代码前，让 Claude 从用户视角写验收测试；人审完后提交，并用 `Edit(/tests/acceptance/**)` 之类的 deny 规则禁止 Claude 改测试。原文建议优先用不易被糊弄的测试：端到端、性质测试、差分测试（迁移场景把同一输入分别送旧代码和新代码比较）。
- 写一个 `verify` Skill（`.claude/skills/verify/SKILL.md`），说明如何真正启动项目、按用户方式检查改动；`/verify` 可直接调用。verify 仍是指令，Claude 可能跳过。

### 7. 用 Hook 在收工前跑检查
- Stop Hook 退出码：0 表示通过可以停；2 表示检查失败，Claude 读 stderr 后继续改；1 或其他值会被当作 Hook 本身坏了，Claude 直接结束。测试失败常返回 1，需要自己转成 2。
- 云端专用示例只在 `CLAUDE_CODE_REMOTE=true` 时运行 `scripts/check.sh`，因为 Hooks 在沙箱外执行。团队做法是最多重试 3 次后放行，所以失败的代码仍可能越过 Hook，合并前值得再跑一次。Hook 十分钟会被取消。
- 把 `Edit(/.claude/hooks/**)`、`Edit(/.claude/settings*.json)`、`Edit(/scripts/check.sh)` 加入 deny。

### 8. CI 与 CODEOWNERS 保护检查本身
- 每个 PR 跑 `scripts/check.sh`；`.github/CODEOWNERS` 覆盖 `/.github/`、`/.claude/`、`/scripts/check.sh`、`/tests/acceptance/`、`/package.json` 等决定「什么算通过」的文件。只有分支规则要求 code owner 审阅时才真正阻止合并。
- CI 能访问仓库密钥，部署密钥应移到只有默认分支可用的 GitHub environment。

### 9. 先让 Claude 审每个 PR，人按风险分级
- Anthropic 团队每个 PR 先由 Claude 审，且是写代码之外的另一个会话；另有一组 Agent 复核它找到的每个 bug。
- 仓库放简短 `REVIEW.md`：写明最严重的故障（始终算 Important）、行为判断要给文件和行号、跳过 lockfile 和 CI 已查的内容、风格命名算 Nit 且最多报 5 条。原文提到他们有一个 PR 一夜之间经历了五十多轮审阅和修复。
- 人工审阅按风险分级（针对可信作者）：文档文案类小改动在自动审阅和安全检查全绿后无需人工；普通产品改动 1 人；风险最高的 2 人。风险路径也写进 CODEOWNERS，避免作者自己决定风险等级。

### 10. 一个主会话负责编排
- Claude Code Projects（beta，仍在推出）中，主会话叫 coordinator，为每个任务开一个 thread；thread 默认在云端独立机器运行，完成后回报并持续关注自己的 PR，主会话只看报告。
- 之后只需说明要做什么、怎样算完成、哪些不能碰，例如「把 web 应用从 v1 API 迁走……完成标准是……移动端路由先不动」。上下文管理自动完成。
- 没有 Projects 时可以对每个任务跑一次 `claude --cloud`。定时任务可按计划或事件启动会话（research preview）；Slack 线程里的工作可用 Claude Tag（Team/Enterprise）。
- 注意：Projects 中 deny 规则不生效，只给所有 thread 都能用的密钥和域名；默认 thread 用 Opus，消耗套餐较快；「最多同时三个」只是请求，没有对应设置。

## 原文附带的一键配置提示词
文末给出一段长提示词，粘贴到本地仓库根目录的 Claude Code 中，会检查现有设置、逐步补齐缺失的护栏并提问；还附完整的 `on-stop.sh`（含三次重试上限）。详见剪藏全文。

## 相关讨论
- [宝玉回复 @realWeZZard](https://x.com/dotey/status/2134364956665508219)：对方认为「必须」仍有用，例如用它强迫偏懒的 Gemini 4 穷尽手段搜信息；宝玉回应这篇文章是针对 Claude Code 写的，应该和 Claude 新模型的特点有关。
