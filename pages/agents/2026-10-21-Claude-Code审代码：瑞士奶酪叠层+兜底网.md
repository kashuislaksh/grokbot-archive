# Claude Code 审代码：瑞士奶酪叠层 + 兜底网

- Source: [@dotey](https://x.com/dotey) ([status/2111384189656252712](https://x.com/dotey/status/2111384189656252712)) + 文稿帖 ([status/2111384193141727261](https://x.com/dotey/status/2111384193141727261)), 2026-10-17
- Follow-up irony: [status/2111974893676060990](https://x.com/dotey/status/2111974893676060990) (视频讲 50+ 轮 AI 互审，评论区又停不下来)
- Upstream: Addy Osmani / Anthropic 公开做法；文稿内链 [claude.dev/blog/solving-code-review-at-anthropic](https://claude.dev/blog/solving-code-review-at-anthropic)、[anthropic.com/engineering/redesigning-source-control](https://www.anthropic.com/engineering/redesigning-source-control)
- Captured for: local Workbuddy / Loci archive

## 一句话

九成代码由 AI 写时，不要问「有没有人读过」，而要问「这次可能出什么错、哪一道检查最适合拦住它」。每道检查是一片带洞的奶酪，叠起来洞很难对齐；底下再铺撤回/开关网，漏下去也能几分钟捞回。

## 关键数字（团队自报）

- Anthropic 全库九月约每天合并 3 万+ 次修改（五月约 2500）
- Claude Code 团队六月到九月：合并量翻倍多，撤回比例降四成多
- AI 审查刚上线：实质意见覆盖从约 16/100 PR 升到约 54/100
- 限制互审轮次后：一轮通过 65% → 78%；五轮以上 8.9% → 1.5%

## 流水线奶酪片（从前到后）

1. **提交前自验**：写完的 Claude 跑测试/编译/规范；再派一个没看过过程的新 Claude 单独审一遍。
2. **CI 自动检查**：规范、类型、多平台测试、编译打包；红一项不能合。
3. **AI 审查 + 投票**：多模型找问题，另一组投票够票才算真问题；每条意见须改掉或写清理由关掉。
4. **安全审查**：与 AI 审查任一条未处理都不能合。
5. **按风险要人批**：分类器定档，与谁写的无关。低风险（文档/文案/开关后新功能）可无人批；普通或敏感要一人；最高风险两人。**AI 的批准不算人的批准**；让 AI 写的人算一名审查人，要负责。
6. **合并队列再查一遍**：放进最新主干后全量重跑（两份各自 OK 合在一起也可能坏）。
7. **CD + feature flag**：先员工内测再分批发；出问题关开关或整版回滚。
8. **兜底网**：小改动、撤回也走同一流水线，多数问题几分钟撤掉。

## AI 审 AI 别无限循环（硬规则）

曾有 PR 一夜互审 50+ 轮才被人叫停；约 59% 反复意见其实是第一轮就在的老代码。

1. 最多审三轮。
2. 三轮后请作者退一步想思路。
3. 过了头几轮只审新改部分。

## 审查漏了怎么办

- 把闯过祸的修改做成「错题本」，熟悉该块的人标错行，审查 AI 每天做一遍。
- 改提示词/换模型分数涨了才留下。
- 同一毛病反复出现 → 写进给 AI 的说明文件，或加自动检查，从源头堵洞。

## 人不逐行读了还怎么懂代码

不必把全库装进脑子。马上要动的那块，让 Claude 按「现在的样子」写一份讲解。文案类小改逐行看学不到什么。

## 出了事算谁的

- 规矩：你合并的，你负责（中小改动通常合并人修，因为最熟、最快）。
- 复盘不问「谁犯错」，问「本该被哪片奶酪拦住」；补那个洞。
- 出错代价小（改动切小 + 快速撤回）才敢少让人看。

## 你现在就能做的两件事

1. 给 AI 一份短说明（如 `CLAUDE.md`）：怎么跑测试、有哪些规则。
2. 交代码前在 Claude Code 里跑 `/code-review`。

## 可复用检查清单

```
提交前：自测 + 新会话独立 code-review
CI：规范/类型/测试必须绿
AI 审查：每条意见改或写理由关掉；互审不超过 3 轮
人批：按风险档位，AI 批准≠人批准；作者算审查人之一
合并后：feature flag 分发；事故关开关或回滚
事后：错题本补洞，不追责个人
```

## 本地归档备注

- 适合 Loci / Workbuddy「Agent 工作流 / 代码审查」笔记
- 关键词：Claude Code, Swiss cheese, code review, AI 审 AI, feature flag, CLAUDE.md, /code-review

## 归档备忘

- 2026-10-22 OneTab 导出复查：主帖已在本文，无需新建。

## 后续（2026-10-26）

- Addy Osmani 发 X Article「How the Claude Code team does code review」([status/2114604912520921136](https://x.com/addyosmani/status/2114604912520921136) → article)；[@dotey](https://x.com/dotey) FYI 回链自有讲解视频 ([status/2114615121523933414](https://x.com/dotey/status/2114615121523933414)，视频同源自 10-17 文稿帖)。机制与本文瑞士奶酪叠层一致，无需另建笔记。
