# OpenAI 介绍 Codex sandbox：在本机用权限配置限制 Agent 命令

- Source: [Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox)（2026-11-18，Michael Bolin）
- Captured: 2026-11-19 每日科研简报
- Confidence: 默认策略、权限模型和跨平台实现要点已与正文核对。文中的代码与 TOML 示例是说明性的；本批未打开文内链出的 Codex security cookbook，也未核验各操作系统上的实际强制效果。

## 一句话

Codex 没有把命令搬进虚拟机或容器，而是调用各平台自己的沙箱机制，按「权限配置（permission profile）」限制文件系统与网络，并让 harness 在执行 `exec_command` 时决定是否批准临时提权。

## 默认边界（内置 `:workspace`）

在以 Git 仓库为工作区根目录时，内置 `:workspace` 配置：

- 允许在工作区内写入，但把 `.git` 和 `.codex` 保持只读，避免直接改 `config.toml` 或 `.git/hooks`。
- 允许较宽的文件系统读取（仍受操作系统原有权限约束），以免编译器和 SDK 在仓库外找不到文件；代价是机器上其他敏感文件（例如含密钥的配置）也可能仍可读。
- 默认关闭网络，以挡住直接外传，同时也会挡住下载依赖等合法操作，需要额外授权。

文章明确提醒：沙箱仍挡不住一类攻击，例如向常被 Git 忽略的 `node_modules/prettier` 写入恶意代码，用户保存文件时由编辑器在沙箱外执行。因此它被写成 defense in depth 的一层，而不是唯一防线。

## Harness 如何用它

说明性 API 是 `spawn_command_under_sandbox()`，用来替换 `subprocess.Popen()`。子进程继承父进程约束，对整棵进程树有效。模型可以通过 `sandbox_permissions` 为单条命令请求 `use_default`、`with_additional_permissions` 或 `require_escalated`（在沙箱外执行）；harness 按用户偏好决定是直接提示、走自动审核，还是拒绝。

用户可在 `config.toml` 的 `[permissions]` 下定义命名配置，并可 `extends = ":workspace"`。规则包括 `read` / `write` / `deny`，以及相对于各 workspace root 的 `:workspace_roots`。网络可用本地代理按域名限制；若本地与托管配置都未启用代理，示例显示该配置会允许直连，域名规则也就不会生效。

`codex sandbox` 命令可把同一套限制复用到自己的工具，文中给了给 MCP 服务器加沙箱的例子。后半部分分别说明 macOS、Linux、Windows（包括 MXC）上的强制实现，以及网络代理如何接入。本批把这些当作实现说明记录，未做逐段复述或验证。

## 相关归档

- 本批日报：[research-daily-2026-11-19.md](../../briefs/daily/2026-11-19-research.md)
- 一次性产品/治理对照见 [inbox/2026-11-19.md](../../briefs/daily/2026-11-19-feed.md) 中的 Microsoft Agent Controls
