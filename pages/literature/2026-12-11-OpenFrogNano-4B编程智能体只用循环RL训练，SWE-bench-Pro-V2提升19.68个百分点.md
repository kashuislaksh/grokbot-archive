# OpenFrogNano：4B 编程智能体只用循环 RL 训练，SWE-bench Pro V2 提升 19.68 个百分点

- Source: [OpenFrogNano: Training 4B Coding Agents via Loop RL](https://arxiv.org/abs/2612.14924)（arXiv 周四场，列表标 Thursday, 10 December 2026；已打开摘要页与提交历史，v1 为 Wed, 9 Dec 2026 12:58:55 UTC）。作者：Shuhuai Zhang、Jeremy Song、Miles Mi。cs.LG。
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

从后训练过的 Qwen3.5-4B 出发，不做额外 SFT、也不蒸馏教师轨迹，只用三轮强化学习训练一个 4B 编程智能体并开源。在隔离网络的 Hermes 系 harness 下，SWE-bench Pro V2 的 avg@3 为 51.61%，比初始化高 19.68 个百分点；SWE-bench Verified 为 61.33%，高 20.60 个百分点。

## 摘要里的方法与发布内容

- 训练在“在线、按难度校准的任务合成”和“异步部分 rollout 的 Binary-TV DPPO”之间交替，共 370 个优化步。
- 发布内容：三个连续的模型检查点、794 个基于真实仓库的 Python 任务、TaskPilot 任务合成流水线，以及对开源 Molt-RL 训练框架的改动。

## 限度

只读了摘要。摘要没有给出与同规模、经 SFT 或蒸馏的智能体的对照，也没有说明三轮 RL 各自的增益。评测限定在隔离网络的 Hermes 系 harness，换 harness 的结果未知。

## 相关归档

- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
