# 编码 / 工作流 Agent 的费用：System-1 分流、超时级联与证据按需回填（arXiv 周四场）

- 论文：
  - [Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow（2611.23751）](https://arxiv.org/abs/2611.23751)（Rui Li、Liyang He、Zheng Zhang、Zhenya Huang、Qi Liu）
  - [Reducing Inference Cost of Coding Agents with Timeout Cascades（2611.24324）](https://arxiv.org/abs/2611.24324)（Boxi Zhou、German Sviridov、Dmitrii Ustiugov、Haris Javaid）
  - [Semantic Context Handoff with On-Demand Evidence for Long-Horizon Agents（2611.24357）](https://arxiv.org/abs/2611.24357)（Guolong Zheng、Chen Hou、Xu Yang、Jianshan Zhang、Tao Huang）
- 均为 arXiv 周四（11-19）挂牌。本批打开了列表摘要，未打开 PDF。
- Captured: 2026-11-20 每日科研简报
- Confidence: 所有分数和百分比均来自摘要，未独立核对实验或代码。

## 一句话

同一场新稿从三个角度削减 Agent 推理成本：把可枚举决策交给一个共享的 4B System-1、先小后大的超时级联，以及把语义状态与可回填证据分开的上下文交接。

## AnyS1（2611.23751）

现有双系统 Agent 往往要为每个环境手写 hook。AnyS1 从人类写的程序性 skill 里挖掘决策点——这类说明书本身就标明何处有选择、选项是什么。离线阶段在超过 **1,000** 个公开 skill 上挖掘可枚举决策，在隔离容器里收集执行轨迹，建成 Any-DP，并训练一个带 label smoothing 的校准 4B pointer 作为共享 System-1。运行时，编译后的工作流对常规决策一次前向即可，置信度低于校准阈值时再回退到 System-2。摘要称在三个未见基准、不同 System-2 家族上，任务可靠性得以保持，相对未编译的 System-2 Agent，episode 费用下降 **75–91%**，模型调用时间下降 **63–92%**，并且零样本迁移阈值后仍能维持表现。

## Timeout Cascades（2611.24324）

作者评估了 2024 年以来 **36** 个开源大小模型，认为近期小模型在容易和中等难度的软件工程任务上已接近大模型，差距主要集中在难题。于是采用混合推理：先跑小模型，只在需要时再升级到大模型。摘要称可在不牺牲准确率的前提下，总 GPU 小时最多降 **33%**，在 SWE-bench Verified 的全部任务上降 **16.4%**，并称这一简单级联几乎接近 oracle 式任务路由器。

## Semantic Context Handoff（2611.24357）

长程 Agent 若一直把完整历史塞回提示，费用上升还可能伤准确率；只留摘要、丢掉旧观察，又可能在日后需要证据时找不回来。SCH 把紧凑的语义状态与可寻址的行动–观察证据分开，后者在后续执行需要时再进入上下文，且不必另调摘要或检索模型。在受控的 **150** 题 SWE-bench 研究中，证据回填把 Pass@1 从 **80.0%** 提到 **86.9%**，token 用量和执行时间几乎不变。完整系统对照里，SCH 达到 **86.9%** Pass@1，比按任务表现最强的基线少用 **43%** token、墙钟时间少 **41%**。轨迹分析称回填的是更早的历史证据，而不只是保留最近窗口。

## 相关归档

- 本批日报：[research-daily-2026-11-20.md](../../briefs/daily/2026-11-20-research.md)
