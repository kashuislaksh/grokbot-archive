# Contextual Credit Diffusion（CCD）：把参考 token 的信用扩散到语境上可互换的 token

- Source: arXiv [2612.30570](https://arxiv.org/abs/2612.30570)（Contextual Credit Diffusion for LLM Post-training）。列于 arXiv **Monday, 21 December 2026** 场。
- Captured: 2026-12-22 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

SFT 与 PPO/GRPO 在每个位置只优化一个参考 token；CCD 按语境可互换性把该 token 的信用分给其他候选 token，把单一参考约束换成稠密奖励。

## 摘要中的要点（作者自报）

- 论文把后训练目标统一写为参考 token 加权对数似然的负期望，权重在 RL 中是优势、在 SFT 中是常数。
- 推理问题常有多条有效路径，单一参考目标会压制同样能导向正确答案的其他 token。
- CCD 用模型在当前语境下 next-token 分布中的 logit 差异度量 token 间的可互换性，据此扩散信用。
- 作者称在六个推理基准上持续优于 RL 与 SFT 基线；token 替换实验中，用高扩散信用的候选替换参考 token，多数情况下得到相同的最终答案。

## 为何值得记

同时针对 RL 的信用分配和 SFT 的 one-hot 标签问题，是后训练目标层面的改动。
