# 用 Tailscale + SSH 连上 Grok Bot 电脑（蓝哥AI 保姆级教程）

- 原文：[@0xlangeai / 蓝哥AI](https://x.com/0xlangeai/status/2093192039051489662)（2026-08-28 12:20 北京时间）；X Article 标题《用 SSH 连上 Grok Bot 服务器, 保姆级教程》
- 账号自述：连续创业者、前独角兽架构师；Grok Bot / Muse / Hermes 重度用户；核对时约 1.2 万粉
- 热度（2026-11-05 09:27 北京时间读取）：约 6.7 万浏览、139 赞、283 收藏、19 转发、16 回复、10 引用
- 全文存档：clippings/2026-11-05-蓝哥AI：用SSH连上Grok-Bot服务器,保姆级教程.article.md
- 官方文档（文中引用，未打开）：[Computer and apps](https://docs.x.ai/grok-bot/computer-and-apps)
- 性质：第三方实操教程；**非官方一等功能说明**。作者也写明「官方没有把 SSH 写成一等功能，这算曲线用上 SSH」。步骤与界面随产品迭代可能变化，未在本环境实测。

## 核心观点
Grok Bot 不只是聊天框，背后有一台真 Linux；可用 **Tailscale 组私有网**，从自己电脑 `ssh box@100.x.x.x` 进去。用户名固定 **`box`**（不是 root、也不是助手昵称）；文件主要在 `/home/box` 与 `/workspace`。

## 准备
| 边 | 要做什么 |
|---|---|
| 自己的电脑（Mac / Windows / Linux） | 装 Tailscale App，登录**自己的**账号，状态 Connected |
| Grok Bot 电脑 | 让 Bot 安装 Tailscale，弹出登录页由人点授权，**同一账号** |

个人免费套餐通常够用。两边必须同一账号（不是互加好友式组网）。

## 步骤（作者「四步」，文中一度写成「三步」）
1. 本机装 Tailscale（[tailscale.com/download](https://tailscale.com/download)）
2. Bot 侧装并登录同一 Tailscale 账号（授权页需人手）
3. 在 Bot 里查 Tailscale 状态（原文拼写 `tailsclae`），确认两台都在，拿到 `100.x` 地址；或看 Tailscale 控制台两台绿灯
4. 本机终端：`ssh box@100.x.x.x`（地址用 `tailscale status` / 控制台里的；本机有 App 即可，不必装 CLI）

## 两个坑与不要做的事
- Bot **自己连自己的名字**有时会失败；从你自己电脑连一般没问题
- **不要**把 22 端口暴露到公网
- **不要**把内部通道地址和 token 写进对话

## 对用户的启发
- 与 [grokbot-box-restore-repos.md](../../.agents/memory/box-restore-repos.md) 互补：恢复仓库 checklist 管「电脑重置后怎么把仓拉回来」；本篇管「本机终端如何 SSH 进 box」。
- 与 [2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md](2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md) 对照：卡兹克用内网长轮询中台**刻意避开** Tailscale；若需要本机 IDE/终端直连 Bot 电脑，Tailscale SSH 是另一条路。
- 安全：只走 Tailscale 私网；密钥与 `100.x` 地址勿贴进聊天；Update/Reset 后可能要重装或重登 Tailscale。

## 相关笔记
- [grokbot-box-restore-repos.md](../../.agents/memory/box-restore-repos.md)
- [2026-11-01-Grok-Bot建bot与管团队短指南@poteto.md](2026-11-01-Grok-Bot建bot与管团队短指南@poteto.md)
- [2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md](2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md)
