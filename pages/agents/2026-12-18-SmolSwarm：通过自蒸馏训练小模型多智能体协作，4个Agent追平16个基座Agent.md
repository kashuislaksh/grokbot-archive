# SmolSwarm：通过自蒸馏训练小模型多智能体协作，4 个 Agent 追平 16 个基座 Agent

- Source: Hugging Face Blog [SmolSwarm: learning to collaborate through self-distillation](https://huggingface.co/blog/smolswarm)（作者 Loubna Ben Allal，2026-12-17）
- Captured: 2026-12-18 每日科研简报
- Evidence: official-blog（已阅读 Hugging Face 官方博文要点，未复跑代码）

## 一句话

Hugging Face 开源了多智能体协作后训练配方 **SmolSwarm**：让 `Qwen3.5-9B` 在共享留言板上并行协作，再把自身成功的协作轨迹拿来做自蒸馏，结果 4 个后训练 Agent 就能在数学基准上追平 16 个基座 Agent，显著省下 token。

## 核心要点

- **问题背景**：Agent Swarm 并行探索虽能更快解难题，但 token 消耗极易失控（文中举例 1,000 个智能体构建 PyBot 耗费近半万亿 token）。与其只堆智能体数量，不如专门训练模型学会当好队友。
- **方法**：多个智能体通过共享留言板协作，收集成功求解的协作轨迹，对 `Qwen3.5-9B` 做简单自蒸馏微调，得到 `SmolSwarm-9B`，并在最多 16 个智能体的规模下于两个数学基准评测。
- **关键发现（均为作者自报）**：
  - **小团队省 token**：4 个后训练 Agent 达到与 16 个基座 Agent 相当的准确率，token 消耗大幅减少。
  - **小规模训练、大规模外推**：只在 4-Agent 团队上训练，扩展到 16-Agent 仍保持收益；在最难的 AoPS 题目上，后训练版与基座的差距扩大到 **11.2 个百分点**。
  - **精度-延迟权衡更优**：同等 token 预算下，4 个协作 Agent 胜过单 Agent，且在两个基准上推算延迟加速超过 **2.4 倍**。
  - **单兵强 ≠ 队友强**：只用单人成功解题轨迹微调虽能提升单 Agent 准确率，却会**拉低**团队协作表现；用协作轨迹微调才能同时提升单兵与团队。
- **开源产出**：开放 `SmolSwarm-9B` 权重、精选协作轨迹数据集、完整数据生成/过滤/训练/评测代码，以及终端直接跑 Swarm 的 `Pi Swarm` 扩展。

## 为何值得记

把「多智能体协作」当成可专门后训练的能力，而不是只靠提示词或堆数量；「单兵 SFT 反而伤团队表现」的对照结论，对后续做 multi-agent harness 与后训练数据配比很有参考价值。
