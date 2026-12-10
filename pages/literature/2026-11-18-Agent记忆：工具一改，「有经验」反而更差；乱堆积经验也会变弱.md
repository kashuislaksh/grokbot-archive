# Agent 记忆：工具一改，「有经验」反而更差；乱堆积经验也会变弱

- Captured: 2026-11-18 每日科研简报
- 本批打开了下列论文的列表摘要与摘要页，未打开 PDF。除 HEAMS 摘要页给出代码仓链接外，其余未见代码仓。
- Confidence: 机制判断与已写出的数字均来自摘要；Experience Rot 只用了「大多数 / 大多」这类原文表述，没有补具体百分比。

## Experience Rot：经验在静默的工具变更后会反过来伤 Agent

- 论文：[Experience Rot: Experienced Agents Fail Where Novices Succeed](https://arxiv.org/abs/2611.20922)（[HTML](https://arxiv.org/html/2611.20922v1)），2026-11-16 提交，周二（11-17）挂牌；作者 Zhen Xu、Hang Yin、Zitao Zhang、Kevin Zhao、Xuefeng Liu

Agent 会保留对话历史、记忆文件、检索笔记和技能，并复用以前奏效的做法。作者在按 Model Context Protocol（MCP）方式定义的工具上测试：工具**悄悄变更**之后，已经有经验的 Agent 在大多数任务上失败，而对该任务陌生的 Agent 大多成功。他们把这种失效称为 **Experience Rot**。

有经验的 Agent 会复制自己先前的调用，而不是核对当前接口——即使工具定义里已经写明变更——然后还报告成功。文档不完整时，经验反而能让 Agent 做成任务；变更之后，同一份经验会让它们比完全没有经验更差。这种失效出现在作者测试的每一种记忆形式上，并随经验量增加而加重。简单补救不够：宣布更新几乎帮不上忙；把 Agent 指向文档，只要文档没有把答案写死，也仍然失败。摘要未给出分模型的精确失败率。

## AdMem：跨任务经验若乱堆积，可能不如没有记忆

- 论文：[AdMem: Expectation-Grounded Procedural Memory for Long-Horizon Task-Solving Agents](https://arxiv.org/abs/2611.20605)（[HTML](https://arxiv.org/html/2611.20605v1)），2026-11-16 提交，周二（11-17）挂牌；作者 Runzhe Wang、Huilin Lu、Shengjie Liu、Li Dong、Zhihuai Zhu

作者先给出一个他们称为「容易复现、对这个领域不舒服」的观察：天真地累积跨任务经验，可能比没有记忆更差。在 AgentBoard 上，一种 workflow-induction 记忆在 **八个领域中的七个**解决的任务比无记忆 ReAct 更少；在 Jericho 上，没有外围结构的逐步过程存储会丢掉 ReAct **一半**的完成数。

AdMem 的补丁是：给每个动作做信用分配，并给记忆条目明确的生命周期。行动前，执行者先承诺一个预期结果；并行的 critic 按实现结果打分，写入带二元奖励和反思的过程条目，因而不需要环境奖励。每条记忆带一个在线更新的标量效用（noisy-OR 奖励模型），与上下文相似度一起排序检索，并驱动驱逐与合并。在 AgentBoard 八个领域共 **707** 个任务上，AdMem 解决 **441** 个，ReAct **388** 个，workflow-induction 基线 **312** 个；摘要称合并后的增益在双侧 Fisher 精确检验下显著，且集中在有可迁移跨任务结构的领域。记忆保持人类可读文本——作者认为这让上述失败可诊断，但也使存储成为一个可审计、同时可被攻击的表面。

## HEAMS：记忆系统不该只看任务成绩

- 论文：[HEAMS: Holistic Evaluation of Agent Memory Systems](https://arxiv.org/abs/2611.20144)（[HTML](https://arxiv.org/html/2611.20144v1)），2026-11-15 提交，周二（11-17）挂牌；作者包括 Chirag Goel、Siva Reddy、Arsène Fansi Tchango、Gaétan Marceau Caron 等。摘要页给出开源仓 [milatechtransfer/heams](https://github.com/milatechtransfer/heams)（本批未打开仓库内容）。

HEAMS 主张：记忆系统是用户持久信息的保管者，除了帮 Agent 完成任务，还要按安全、隐私和用户主权来整体评估。框架先把这些责任写成行为 desiderata，再组装一套基准（并承认仍有缺口），同时给出原型记忆系统 MilaMem，以及可包裹任意记忆系统的治理层。比较结果：没有哪个记忆系统在所有性能基准上领先；高性能分数可以和差的隐私、用户主权与安全分数并存。治理影响很大：召回策略可以减少不当披露，但会牺牲有用性；召回与保留策略都能提高对投毒的抵抗。因此，只看性能和效率看不出记忆系统是否履行了责任。

## 相关归档

- 本批日报：[research-daily-2026-11-18.md](../../briefs/daily/2026-11-18-research.md)
