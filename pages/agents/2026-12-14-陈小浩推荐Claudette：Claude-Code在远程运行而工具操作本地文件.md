# 陈小浩推荐开源项目 Claudette：Claude Code 在远程机器上运行，工具操作本地文件

- Source: [@haoge6699/2132058950698680583](https://x.com/haoge6699/status/2132058950698680583)（陈小浩，2026-12-13 18:24 北京时间）。长帖全文取自 X API 的 `note_tweet.text`；附一张图片，未单独解读
- 互动数据（2026-12-14 01:07 北京时间读取）：932 浏览、6 赞、6 收藏、0 转发、5 回复、0 引用
- 作者：简介「AI探索｜分享AI碎碎念｜价值自辨」，约 1.76 万粉，未认证
- 帖中链接：[oshinop/claudette](https://github.com/oshinop/claudette)（已打开 README、`docs/limitations.md`，以及 `docs/design.md` 的开头部分）
- Captured: 2026-12-14 01:08 北京时间（用户手动归档；同一链接重复粘贴，只处理一次）
- Evidence: 帖子全文 + 仓库 README、限制说明、设计文档开头

## 帖子原文

> 有人捣鼓出个开源好物，Claude Code 搁在远端电脑上跑，可操作的手却能伸进本地文件里！
>
> 这项目名叫 Claudette，借 SSH 把 Claude Code 安在远程主机那边，本地这台机器既无需装 Claude Code，也不必另开账号登录。
>
> 代码、Git、编译环境全留在本机，AI 在远处运行，但文件读写和终端操作，落点依旧是你这台电脑！
>
> 本地机器休眠、网络掉线，远程那边的会话也照样挂着不断。
>
> 项目地址：https://github.com/oshinop/claudette

## 仓库概况

- 描述：一个可直接替代 `claude` 的启动器，通过 ssh 在远程机器上运行 Claude Code，而它的工具作用于本地文件。文件、构建和 git 留在本地，登录状态保存在远程机器上。
- 仓库创建于 2026-11-10，最近推送 2026-12-11 17:26 北京时间；读取时 165 star、31 fork；MIT 许可证；支持 macOS 和 Linux。
- README 致谢：在远程运行 Claude Code、同时把它的文件和 shell 工具替换为同名、同输入的本地工具，这一思路来自 AkaraChen 的 [cc-remote](https://github.com/AkaraChen/cc-remote)（未打开）。

## 工作方式（README 与设计文档）

- 任何启动 Claude Code 的方式都可以启动 claudette；本地的设置、权限规则、hooks、skills、插件和 MCP 服务器照常生效。
- Claude Code 本体在远程运行，本地机器不需要安装或登录 Claude Code，配置一般的本地机器也能同时维持多个 Agent。
- 设计文档：每次运行通过 SFTP 和 `sshfs` 把项目挂载到远程机器，远程 claude 在挂载的项目中运行；挂载基本只读，项目文件的读写和 shell 操作通过本地工具完成。远程 claude 被限制在沙箱中（Linux 用 bubblewrap，macOS 用 sandbox-exec），只能看到工作区、Claude Code 自身状态和安装目录。
- 提供 `claudette +browser`，在本地打开一个经由远程机器上网的浏览器；README 称该浏览器向网站呈现的是另一台电脑的指纹。
- claudette 自身不发送遥测；Claude Code 自身的遥测从远程机器发出。
- 会话在本地机器休眠或网络断开后仍会保留，与帖子说法一致。
- 适用场景：T3 Code、Paseo 同时运行多个 Claude 线程时，可让它们都跑在家中的 Mac mini 上；magpie 可把远程机器上登录的 Claude 订阅提供给本地的 Codex、OpenCode 等 Agent；Zed、JetBrains AI Assistant 等支持 ACP 的客户端也可接入。

## 限制（`docs/limitations.md`）

- 本地机器可为 macOS 或 Linux，不支持 Windows；远程机器支持 Linux，macOS 应可用但未测试；远程需要 Claude Code 2.1.319 或更高版本。
- LSP、Monitor、worktree 工具和 agent teams 不可用；后台会话（`claude agents`、`--bg` 等）会被拒绝。
- 在终端界面中，界面绘制在远程机器上，每次按键和重绘都要经过网络；`/rewind` 无法撤销本地工具的修改，需要用 git。
- 本地的设置、快捷键、权限规则、hooks、skills 等来自本地，但 `~/.claude` 的其余部分和 `~/.claude.json` 中的偏好不会使用；远程机器自己的插件和 MCP 服务器不会加载。
- claude.ai 连接器不会加载；本地机器的组织级 MCP 策略不会生效。

## 对用户的启发

- 适合「算力和登录放在远程、代码和构建留在本地」的场景，例如本地是 Windows 以外的轻量设备、远程有常开的机器。用户本地是 Windows，而该项目明确不支持 Windows 作为本地机器。
- 帖子是推荐帖，本次没有实际安装或测试。

## 相关笔记

- 无直接相关笔记。
