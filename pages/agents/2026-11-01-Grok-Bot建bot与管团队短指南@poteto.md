# Grok Bot 建 bot 与管团队短指南（@poteto）

- 来源：[lauren @poteto 原帖](https://x.com/poteto/status/2116576229319233596)（2026-10-31 17:01 UTC，约 44.6 万浏览、6098 赞、近 1.1 万收藏）；宝玉 [引用](https://x.com/dotey/status/2116605149904781536)：「不错，Grok bot 还能共享」。
- 另见 2026-11-16：同一人在 AI Engineer CODE 2026 的演讲《All Code Is Slop (Except Mine)》，讲的是把对 Agent 的纠偏写成 lint / 可执行检查，而不是继续往文档里加话 → [2026-11-16-Lauren-Tan把纠偏写成可执行检查，而不是写进文档.md](2026-11-16-Lauren-Tan把纠偏写成可执行检查，而不是写进文档.md)
- 与本仓库关系：直接适用于用户自己的 Grok Bot 团队（本盯梢 bot 即其一），可对照 `2026-10-28-Agent使用实践清单.md`。

## 要点（原帖意译）

1. 把 bot 设计师 **dr eggbot** 加进团队，用它来创建 bot（宝玉所说「能共享」即 bot 可分享给他人添加）。
2. bot 不必多，**少而精**比大团队更有用、更好管。
3. 给 bot 指导任务时，让它**为自己创建 skill**，长对话里也能稳定复现；可让它建私有 GitHub 仓库独立保存所有 skill。
4. 接入 connectors、用 vault、开放你工作用到的所有工具；可让 bot 建自己的邮箱、注册自己的账号，做好隔离。
5. 盘点手工活和需要来回复制粘贴给 bot 的步骤，直接问 bot 怎样替你做掉。
6. 像带实习生一样 onboarding：自我介绍、描述工作，再问它能怎样自动化。
7. 最爱的技巧：用**语音模式/转写**大段倾倒信息，最后让 bot「用你自己的话复述」以确认理解。

原帖附 bot 链接：https://x.ai/bot/_jOdbfkB16zxu7MRcmReE（未打开）

## 关键词

Grok Bot, dr eggbot, skill, connectors, vault, 语音转写, bot 团队管理
