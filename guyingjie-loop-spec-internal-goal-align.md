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

## 续：觉得困难就说明不该由你做（2026-11-09 晚批）

- Source: [@dotey RT](https://x.com/dotey/status/2119604083665297770)（2026-11-09 09:32 北京时间）→ [@guyingjie129](https://x.com/guyingjie129/status/2119320757498941812)（2026-11-08 14:46 北京时间）
- 引用：[@pauliusztin_](https://x.com/pauliusztin_/status/2119027977233244363)（2026-11-07 19:23 北京时间）谈 agent memory 最难的是决定加什么、不加什么——加太多是噪声，加太少会忘关键事实
- 相关补充：这篇把前一篇的「人只守 Goal」推到更外一层，并用系统 1 / 系统 2 解释人为什么会成为瓶颈

工业聚的推进是：当你觉得某件事困难，说明那不是你该扛的环节，应该 **Lift 到更外层**，别让自己挡住 Agent 的交付产能。

- 写和审 Spec 很困难 → 转向 Goal，让 Agent 从 Goal 派生 Spec。
- 写 Goal 也很累 → 让 Agent 设目标，你来审（与前文「目标对齐」一致）。
- 描述要生成的图片很累 → 你可能已经在表达对结果的预期，让 Agent 去生成（详细生图 prompt 仍存在，但是内部过程，不是人机界面）。
- 记忆管理很困难 → 也不该自己做；甚至不该把记忆特殊对待，应和其他上下文一样，围绕特定任务和目标提供原始材料与检索工具。

他强调不要期待 Agent 一次弄对、一次全对，而是靠循环反馈，在多次推进和纠偏中，把结果收敛到没有明显问题的可接受形态。人在回路里感到痛苦，就是人自身成了瓶颈：最终常常是 **Human on the loop**，偶尔 in the loop，不时被 Agent 的低级错误笑到，但总可以纠偏。Loop Agent 则更端到端：用 24 小时不间断、n 倍算力，把中间误差从显著推到不显著、从核心区域推到边缘区域。

认知分工：你的系统 1（省力、快速直觉判断）对 AI 有益，它指引 Agent 收敛的方向；你的系统 2 在技术细节 / 理论细节上比不上 LLM。系统 2 训练的意义，是通过过度学习把专业知识或审美压进系统 1，让它具备特定方面的快速反应。痛苦来自用自己慢启动的系统 2 去扛端到端交付的某个节点——生理限制就是瓶颈。做法是：用系统 2 为系统 1 设计可观测、可验收的材料作为任务目标；再把自己从端到端交付里摘出来，让 Loop Agent 接管；然后用系统 1 省力的反馈，调教 Loop 的迭代方向。他把这称为 HAI（Human-AI Interaction）的演进方式。
