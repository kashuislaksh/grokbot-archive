# Claude：Fable 出方案 + Opus 执行 + Advisor 验收闭环

- Source: [@dotey](https://x.com/dotey) ([status/2102433483834503425](https://x.com/dotey/status/2102433483834503425)), 2026-09-22
- Related earlier pattern: [status/2084361778377404715](https://x.com/dotey/status/2084361778377404715) (Fable 写方案 → Codex 执行 → Fable 验收)
- Captured for: local Workbuddy / Loci archive

## 一句话

复杂任务先让 Fable 写设计方案，再用 Opus（或 Codex）按方案执行，并在执行会话里强制 Advisor（Fable）反复验收，直到通过。目标是少烧贵 Token，又少让人来回当“验收中转”。

## 适用场景

- Token 成本高，不想全程用最贵模型
- 任务复杂，需要方案文档可批注、可交接给其他 Agent
- 希望 Agent 自己闭环验收，而不是人去开第二个会话找 Fable 确认

## 操作步骤（当前帖）

1. 在 Claude 里设置 advisor 为 Fable：
   ```
   /advisor fable
   ```
   之后 Opus / Sonnet 遇事不决会请教 Fable（会有额外 Fable 消耗，通常可接受）。

2. 复杂问题先让 Fable 出方案，最大化利用顾问能力。类比：高级工程师写技术方案，普通工程师执行。

3. 方案确认后，让 Opus 执行，并加上提示（可配合 `/goal`）：
   > 完成后让你的 advisor 验收一下，如果验收有问题就按 advisor 的反馈修复，修复完成后再让 advisor 验收，直到通过 advisor 的验收为止。

效果：Opus 做完会找 Advisor；Advisor 给反馈；Opus 继续改，直到通过。人不用再手动把结果贴回 Fable 会话。

## 更早的变体（被引用帖）

1. Fable 5 产出技术方案文档（方便批注，也方便其他 Agent 上手）
2. 文档确认后在当前会话 `/compact`（Prompt Caching 还在时更便宜）
3. 把文档交给 Codex（如 GPT-5.6 Sol xhigh）执行；复杂任务加 `/goal`
4. Codex 完成后让 Fable 验证；有遗漏则把反馈发回同一 Codex 会话继续改

作者备注：也可用 Opus 替代 Codex，或让 Fable 开 SubAgent 指定 Opus；其体验上 Opus 不如 GPT-5.6 Sol 稳定与耐用。

## 可复用模板（提示词）

```
请严格按已确认的设计方案执行。
完成后让你的 advisor 验收；若有问题，按 advisor 反馈修复，再提交验收，直到通过为止。
不要跳过验收闭环。
```

配合：`/advisor fable`、`/goal`（复杂长任务）、方案先文档化再执行。

## 后续补充（2026-10-16）

- [@dotey](https://x.com/dotey) ([status/2111134693743861870](https://x.com/dotey/status/2111134693743861870))：除了把 Opus 5.5 当调度大脑，还可以 `/advisor fable`，让 Fable 给 Opus 当顾问；杂活可用 GPT 6.1 Sol。
- 被引用搭配思路 [@wquguru](https://x.com/wquguru) ([status/2110778345877344599](https://x.com/wquguru/status/2110778345877344599))：Pro 额度下 Opus 只做规划/拆任务/交叉验证/最终决策，确定性脏活丢 DeepSeek / Qwen / GLM 等执行层。
- 更早源头 [@guansi](https://x.com/guansi) 一类实践：让 Opus 统一调度 Codex、DeepSeek、本地模型与各种 Harness（并行、回调），人只定方向和拍板。

与上文闭环合用：Fable 出方案 + Advisor 验收；Opus 调度；便宜模型干杂活。

## 后续补充（2026-10-08：Fable 当 Tech Lead + SubAgent Opus）

- [@dotey](https://x.com/dotey) ([status/2108072320317145306](https://x.com/dotey/status/2108072320317145306))（引用上文 210243 闭环帖）
- 用法：任务发给 **Fable**，由它安排 **SubAgent（Opus）** 执行；Fable 负责分析、编排与验收。
- 大部分时间 Fable 在等 SubAgent → 空闲时可继续派活，不必等上一个做完；几个会话常开，想到就丢指令。
- 角色感：Fable ≈ Tech Lead（派活 + 验收）。
- 上下文：已不限制 1M；设最大上下文 300K：`/autocompact 300k`（并去掉 `CLAUDE_CODE_DISABLE_1M_CONTEXT`）。
- 成本：比只用 Opus 5.5 更费，但更省心；作者希望价格下降。

与「Fable 方案 → Opus 执行 → Advisor 验收」同一条线：这里是 Fable 主动编排多个 SubAgent，而不是人逐条派 Opus。

## 本地归档备注

- 适合放入 Loci / Workbuddy 的「Agent 工作流」类笔记
- 关键词：Claude Code, Fable, Advisor, Opus, Codex, Token 节约, 验收闭环

## 后续补充（2026-10-20 Desktop 任务卡选模型）

- [@dotey](https://x.com/dotey) ([status/2112649429371040028](https://x.com/dotey/status/2112649429371040028))：Claude Code Desktop 开任务卡时可选手动指定模型；以前新任务也会挂 Fable，用不起所以不敢随便开卡。详见 `2026-11-24-Claude-Code-Desktop任务卡可选手动指定模型（含Fable）.md`。


## 后续体验（2026-10-26）

- [@dotey](https://x.com/dotey) 答 [@richardchang](https://x.com/richardchang)（[status/2114573471485178060](https://x.com/dotey/status/2114573471485178060)）：一般不需要 Fable，Opus 5.5 已够好；用了 Fable 没感觉更好，额度反而消耗更快。可与主帖「Fable 出方案 + Opus 执行」对照——强 Opus 单模时顾问层可省。
