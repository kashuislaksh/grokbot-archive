# 工业聚：Loop 里 spec/task 应是内部细节；人对齐的是 Goal

- Source: [@dotey](https://x.com/dotey/status/2118826888994959767) RT [@guyingjie129](https://x.com/guyingjie129/status/2118745908401836498)（2026-11-06 ≈16:42 UTC / 约 11/7 00:42 CST）；引用 [@istdrc](https://x.com/istdrc/status/2118732465103855657)
- Related: `2026-10-23-yetone-Magpie三条loop自动化维护开源项目.md`、`2026-10-28-多Loop-Agent-Manager：从IC到「管一堆Agent」.md`、`2026-11-05-Addy-Osmani一天3万次合并，人看的是AI交上来的证据.md`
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

## 续：Agent = Loop(Model, Harness, Context)，再叠一层就再加一个 Loop（2026-11-30 早批）

- Source: 宝玉先转发后回复「很棒的观点」[@dotey/2127180210248265827](https://x.com/dotey/status/2127180210248265827)、[@dotey/2127180255819391244](https://x.com/dotey/status/2127180255819391244)（均为 2026-11-30 07:17 北京时间；回复配了一张公式截图）。原帖 [@guyingjie129/2127044201766625346](https://x.com/guyingjie129/status/2127044201766625346)（2026-11-29 22:17 北京时间），引用 [@huang_chao4969/2126904271925092353](https://x.com/huang_chao4969/status/2126904271925092353)（2026-11-29 13:01 北京时间）
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 这是概念公式，不是可运行的规范。本批已读工业聚和 Chao Huang 的原帖全文。

Chao Huang 先提出：做 Agent 越来越觉得 `Agent = Model × Harness × Context`，三者是乘法关系，任何一项拖后腿，另外两项再强也白搭。

工业聚把它写成一层层的 Loop：

- `Agent = Loop(Model, Harness, Context)`
- `Super-Agent = Loop(Model, Harness, Context(Agents))`
- `Super-Super-Agent (Personal Agent) = Loop(Model, Harness, Context(Super-Agents))`

以此类推。复杂体系是在简单体系上发展来的，每多一个或一层 Agent，就多一个或一层 Loop。好的体系则是：多一层 Loop 不损害表现，甚至还能提升表现，这意味着 Context Management 不损害或少损害每个 Agent 所需的 Context。

这与前文「人只守 Goal、把中间材料留给 Loop」是同一条线上的抽象：层次可以往上叠，但每一层都还是 Model、Harness 与 Context 的循环；真正要守住的是上下文管理不要把下层 Agent 需要的上下文弄丢。
