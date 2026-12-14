# ArtRL / DATA-RL：在 RL 训练中让编程智能体在线改写任务，Qwen3.5-9B 在 Terminal-Bench 2.1 从 22.2% 到 40.2%

- Source: 预印本 [DATA-RL: Dynamically Adapting Tasks for Agentic RL](https://yichuan-w.github.io/asset/data_rl_paper.pdf)（38 页；服务器 Last-Modified 为 2026-12-09 09:25 UTC）；开源仓库 [facebookresearch/ArtRL](https://github.com/facebookresearch/ArtRL)（BSD-3-Clause；GitHub 创建时间 2026-12-11 01:39 UTC，最近提交 2026-12-13 08:36 UTC，即北京时间 12-13 16:36）。作者：Yichuan Wang、Zhifei Li、Fangzhou Zhao 等，来自 UC Berkeley、Meta Superintelligence Labs、Princeton。仓库名为 ArtRL（Adaptively Rewriting Tasks Online for Agentic RL），论文标题为 DATA-RL（Dynamically Adapting Tasks for Agentic RL）。
- Captured: 2026-12-14 每日科研简报
- Evidence: 已读论文摘要与引言、仓库 README；未通读全文

## 一句话

固定的智能体 RL 任务池会随策略变强而失效：简单任务全对、难题全错，两者都没有学习信号。DATA-RL 在训练进行时，让编程智能体读取零方差任务组的 rollout，把任务改难或改易，再经独立校验后热加载回训练，训练器不等待。

## 方法（论文引言）

- **按轨迹改写任务**：全失败时，改写任务的编程智能体找出尝试卡住的位置，在指令里加引导或在环境里加脚手架；全通过时，找出轨迹中的捷径，加入基于真实软件行为的要求或一串相互依赖的步骤。改写可以动指令、环境、参考解和校验器。
- **两级任务记忆**：结合该任务自身的修改历史与策略在其他任务上的结果，让每次改写的难度贴近策略当前水平。
- **分离校验**：另一个编程智能体在看不到参考解的情况下编写校验器，使校验针对指令要求而非参考解的做法；参考解通不过新校验器时退回修复，仍失败则丢弃该修改。
- **异步刷新任务**：改写与 RL 训练并行，论文称不增加训练的墙钟时间。

## 结果（作者报告）

- 只用 RL、不做 SFT，种子任务为从 Tmax-15K 筛选出的 1,247 个。Terminal-Bench 2.1 avg@5：Qwen3.5-9B 从 22.2% 到 40.2%，固定任务 RL 为 31.0%；35B-A3B 从 31.7% 到 46.1%（固定任务 39.6%）；122B-A10B 从 42.9% 到 56.0%（固定任务 50.8%）。论文称 9B 结果比用 15K 任务训练的 Tmax-9B（26.5%）高 13.7 分。
- 迁移：README 称 Qwen3.5-9B 在 SWE-bench Pro V2 为 57.2%（固定任务 54.1%，基座 40.3%），AutomationBench 完整通过率 21.7%；论文称在四个训练中未见的 harness 上比固定任务 RL 高 5.2 到 10.8 分。
- 奖励作弊：README 称在 Impossible-LiveCodeBench 上作弊率为 0/309，尝试作弊的比例低于固定任务 RL（4.2% 对 10.7%）；审计的修改中测试泄漏为 0/874。
- 开销：README 称 RL 单步中位时间 416.5 秒，固定任务为 419.6 秒。
- 论文第 5.5 节说明默认的改写与校验编程智能体是 Claude Code 中的 Claude Opus 5.5。

## 使用与限制

- 仓库提供约 5 行接入代码，称可挂到 TorchTitan、Tinker、veRL、TRL、OpenRLHF 或自写循环；另有 Tinker 免费额度上的数学示例。
- 以上数字均为作者自报，未独立复现；改写任务本身需要调用较强的编程智能体，这部分成本未在本卡核计。
