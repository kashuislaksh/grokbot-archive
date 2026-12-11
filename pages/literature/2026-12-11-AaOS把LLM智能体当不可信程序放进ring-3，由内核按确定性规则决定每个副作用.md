# AaOS：把 LLM 智能体当不可信程序放进 ring 3，由内核按确定性规则决定每个副作用

- Source: [The Agent Runs in Ring 3: An Operating System Kernel for LLM Agents (AaOS)](https://arxiv.org/abs/2612.14107)（arXiv 周四场交叉；已打开摘要页与提交历史，v1 为 Wed, 9 Dec 2026 00:00:04 UTC）。作者：Aichun Huang、Xiang Li、Kaiwen Shen、Haixin Duan、Zheli Liu。14 页。
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

现有防御在智能体内部检查文本或单个工具，智能体能影响它们，shell 能绕过，副作用离开机器后也收不回。AaOS 把智能体作为不可信程序放在 ring 3，由上方的 root 守护进程按确定性规则、而不是按模型写出的文本，决定每个副作用。

## 设计

- 进程级中介：把类型化工具、shell 和子进程限制在同一个由内核控制的边界内。
- 事务：按外部世界能否撤销来分类副作用，不可逆的先放进发件箱，提交后才执行。
- 能力：委托时只能缩小。
- 污染门，以及在每个副作用之前写入的哈希链日志。

实现基于未修改的 Linux；证明了模型的五个不变量，用 Alloy 和 TLA+ 检查，并对运行中的内核做模糊测试。

## 结果

- 评测：十种攻击、三个家族的五个模型、AgentDojo，以及日常任务。
- 在 AaOS 下，这些攻击在任何模型上都没有成功。同模型同提示的无保护智能体执行了 50 次攻击中的 25 次；生产智能体 Claude Code 执行了 30 次中的 14 次。
- Claude Code 的严格沙箱仍会在任务中途放出不可逆请求；即使有完美快照，已执行的 15 次攻击里仍有 9 次无法挽回。

## 限度

只读了摘要。没有核对日常任务上的性能开销。

## 相关归档

- 同场的 [Escrow](https://arxiv.org/abs/2612.15274) 在 LLM 服务层做引用监控：会话读过不可信数据后，有副作用的工具调用只有在“干净状态”的分叉也指向相同目标时才放行。
- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
