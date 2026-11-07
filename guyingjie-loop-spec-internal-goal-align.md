# 工业聚：Loop 里 spec/task 应是内部细节；人对齐的是 Goal

- Source: [@dotey](https://x.com/dotey/status/2118826888994959767) RT [@guyingjie129](https://x.com/guyingjie129/status/2118745908401836498)（2026-11-06 ≈16:42 UTC / 约 11/7 00:42 CST）；引用 [@istdrc](https://x.com/istdrc/status/2118732465103855657)
- Related: `yetone-magpie-loop-engineering.md`、`dotey-multi-loop-agent-manager.md`、`addy-osmani-software-factory-verification.md`
- Captured: 2026-11-07 09:00 SGT @dotey 批次
- Confidence: 实践观点帖，非产品规范

## 一句话

循环工程最佳实践：把 **spec/task 留给 Loop Agent 内部**；人类输入保持**离散、粗糙、原始**。用 AI「把人话放大成完整 spec」往往是反模式——人连 md/html spec 都看不完、消化不了。例外是 **Goal**：不要自己写，让 Agent 吸收上下文后提出，人只做「目标对齐」审核。

## 论点摘要

1. **中间材料越多 → 冗余对齐越多**；spec/task/todo/prd/prototype/设计稿的可验证性通常远低于最终代码。
2. 减少中间环节，等于把算力投到**更可验证、更靠近交付**的媒介（代码）。
3. **Goal 例外**：Goal 比 spec 宏观，是人能适应的简洁媒介。流程是：聊完意图 → Agent 自设 Goal（图示 1）→ 人审核是否符合预期（图示 2）→ 不符则取消重聊再设。这就是「目标对齐」。

## 为何值得记

与「Manager of Agents / 证据门禁」同构，但更激进：反对把人变成 spec 审稿员，主张人只守 Goal，把可验证性压力压到交付物。可作多 loop 工作流设计原则对照。

## 关键词

Loop Engineering, spec, task, Goal alignment, guyingjie129, 工业聚, Agent
