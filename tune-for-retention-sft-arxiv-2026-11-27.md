# 为保留而调参：SFT 的遗忘没有想象中那么严重（arXiv:2611.34579）

- Source: [Tune for Retention, Not Just Gain: SFT Forgets Far Less than You Think](https://arxiv.org/abs/2611.34579)（Nirmit Joshi、Nathan Srebro，Toyota Technological Institute at Chicago；Eran Malach，Apple。通讯 nirmit@ttic.edu，工作完成于 Apple 实习期间。arXiv 周四 2026-11-26 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-27 每日科研简报
- Confidence: 结论是定性的。摘要与摘要页图注表明：更低的学习率和 batch size 可以在相近的新任务收益下几乎不遗忘，且在按收益与保留联合选超参时，普通 SFT 可以与面向保留设计的 on-policy 方法 SDFT 竞争。摘要未给出具体百分点或评测集名称的完整表。代码：https://github.com/nirmitj6/tune-for-retention-sft

## 一句话

「SFT 一定会灾难性遗忘，因为离策略；要保留能力就得 on-policy」这个说法靠不住。若超参同时照顾新任务收益和旧能力保留，普通 SFT 的遗忘可以远小于先前报告，并能与专门为此设计的 Self-Distillation Fine-Tuning 竞争。

## 设定与主要数字

近期工作把灾难性遗忘归咎于 SFT 的 off-policy 性质，并主张 on-policy 训练（包括 RL，以及用学生自己的生成来学习演示的 SDFT）才是持续学习的关键。本文直接挑战这一前提。

- 只追求新任务最好成绩时，SFT 确实可能大幅忘掉旧能力；但改用更低的学习率和 batch size，可以在相近收益下几乎不遗忘。
- 按「收益 + 保留」联合选择超参时，普通 SFT 对先前能力的保留远好于先前文献所暗示的程度，并且可以与 SDFT 竞争。
- SDFT 对超参更稳健，但要避免遗忘，它同样需要一套照顾保留的选择标准。
- 摘要页图注还写了顺序训练设定：在 Science → ToolUse 的连续微调中，只调整 ToolUse 阶段的超参，off-policy SFT 就能学会工具使用而不忘掉先前的 Science。

作者认为，真正驱动微调遗忘的因素，还不能简单归结为「是不是 on-policy」。
