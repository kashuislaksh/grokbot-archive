# Encore：在策略蒸馏中把每批 rollout 重复训练多遍，并用 PPO 式裁剪限制学生偏离，作者称最多快 4.4 倍

- Source: arXiv [2612.20324](https://arxiv.org/abs/2612.20324)（Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse；作者 Fei, Yu 等）。列于 arXiv **Tuesday, 15 December 2026** 场的 cs.LG 新稿；摘要页提交历史 v1 为 Sun, 13 Dec 2026 00:26 UTC（北京时间 12-13 08:26）。
- Captured: 2026-12-16 每日科研简报
- Evidence: abstract-only（只读了摘要页与提交历史，未通读全文）

## 一句话

在策略蒸馏（OPD）让学生在自己的 rollout 上训练、由教师给每个 token 打分。现有做法每次更新都重新采样一批 rollout 且只用一次，采样和教师打分占了大部分训练时间。Encore 让每批 rollout 重复用于多次更新，并像 PPO 一样裁剪当前学生与采样该批数据的学生之间的重要性比率，防止两者偏离过远。

## 摘要中的要点

- 作者自报：在 OPD 及其若干变体上、两个 1.7B 学生模型，Encore 用 2 到 8 遍重复，训练最多快 4.4 倍，并在三个数学基准上与单遍训练的准确率相当。
- 直接在同一批数据上重复标准更新则会过冲：回复长度摆动，准确率下降。
- 解释：OPD 的梯度在不同批次之间高度一致（训练开始时余弦相似度 0.98，且始终明显高于 RL），所以对同一批再训一遍能完成接近新批次的工作。
- 局限：在可验证奖励的 RL 中没有这种一致性，Encore 会损失单遍训练一半或更多的增益。

以上均为作者自报。

## 为何值得记

给出一个改动很小的 OPD 提速办法，并指出它为何适用于蒸馏而不适用于 RL，对设计蒸馏训练流程有参考价值。
