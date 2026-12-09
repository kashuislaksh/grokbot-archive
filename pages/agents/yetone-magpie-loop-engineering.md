# yetone / Magpie：三条 /loop 自动化维护开源项目

- Source: [@dotey](https://x.com/dotey) ([status/2110084393255514268](https://x.com/dotey/status/2110084393255514268))；上游 [@yetone](https://x.com/yetone) ([status/2109855710444237018](https://x.com/yetone/status/2109855710444237018)), 2026-10-13
- Captured for: local Workbuddy / Loci archive

## 一句话

用 Claude Code + Opus 5.5 并行开 3 个 `/loop`：分别盯 GitHub/Discord、盯 X 反馈、清理屎山并写经验；人每晚只处理 UI/UX「铲屎」。作者自称「没有魔法，甚至简陋」。

## 三条流水线

1. **GitHub + Discord**：判 issue 值不值得修；修完发版并回复；广告类中转站用统一话术；PR 要逐行看、拉下来跑过再合（防「无脑 Coding Agent PR」）；Discord 全频道盯，且要真 @ 到人。
2. **X/推特反馈**：有价值建议或可复现 bug 就做，上线后回复原推。先用便宜「决策模型」（如 Jev）过滤是否在说本产品；产品名常见词时尤其必要（magpie=喜鹊）。
3. **清理与总结**：定期清屎山/恶意代码；把「不该合的 PR」「验证不严」写成经验给下一轮 AI；低质量贡献者进黑名单。

## `/loop` 要点

- Claude Code 自带（Codex 也支持）：同一段提示词反复执行；不写间隔时模型自定，作者在 Codex 上测默认约 1 小时。

## 作者补充的两个前提

1. **真环境复现**：Mac + Windows + Windows 上 Linux VM，三端都要能跑 bug 再修。
2. **偏好进记忆与设计文档**：早期与 Claude Code 头脑风暴写入记忆；审美与拍板靠这些记录对齐。

## 可复用注意点

1. 先搭验证环境，再让 AI 干活；「修好了」要以目标系统跑过为准。
2. 提示词里写清例外话术（广告、不值得修也要回、Discord 真 @）。
3. 便宜分类模型挡在贵模型前面。
4. 让 AI 自己总结教训，形成自我迭代。
5. 项目早期多聊设计，少让后期反复问人。

## 关键词

Loop Engineering, /loop, Magpie, yetone, Claude Code, Opus 5.5, Jev, Discord, 开源维护自动化


## 2026-10-31 更新：Claude Code Provider 改用 TUI

yetone [宣布](https://x.com/yetone/status/2116525328390823955)（宝玉 [转发](https://x.com/dotey/status/2116576592843661319)）：Magpie 的 Claude Code Provider 从 `claude -p` 改为**直接驱动 Claude Code TUI**（可配置切回旧方案）。

- **动机**：有人发现在 5 小时窗口下 `claude -p` 比 TUI **多耗约 2 倍 token**；虽然 Claude 已取消 5h 窗口，但担心 Anthropic 未来仍区别对待。
- **收益**：额度消耗与直接用 TUI 完全一致；第三方调用与用户手动用 TUI 外观一致，几乎没有被识别为第三方使用而封号的风险。
- **代价**：实现工作量大，streaming 难以完美实现，yetone 起初并不情愿。
- 参考 Claude Code 仓库相关 issue 评论（未读）：https://github.com/anthropics/claude-code/issues/97074#issuecomment-6426128541
