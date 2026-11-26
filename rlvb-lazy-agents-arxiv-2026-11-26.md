# 懒惰智能体会在自己仍不确定时交卷（arXiv:2611.32884）

- Source: [Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe](https://arxiv.org/abs/2611.32884)（Richmond Sin Jing Xuan、Peilin Feng、Wenbin Wang、Soujanya Poria；DeCLaRe Lab, Nanyang Technological University；arXiv 周三 2026-11-25 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-26 每日科研简报
- Confidence: 百分比来自已打开的摘要。RLVB 的奖励来自模拟器可计算的后验，不读取模型自己写下的信念行；「足够证据」是模拟器侧的判断，不是对开放世界任务的通用定义。

## 一句话

长程智能体常常证据还不够就交卷，有时连自己写出来的信念里还列着好几个可能答案。只给最终对错的结果奖励，无法教会「何时该提交」，因为蒙对和有证据地答对得到同一份奖励。

## 设定与主要数字

作者提出 Reinforcement Learning with Verifiable Beliefs（RLVB）：训练时模拟器能计算答案的精确后验，在后验仍支持多个答案时奖励继续搜集证据，在证据足够时才奖励提交。不需要评判模型、critic 或奖励模型，也不读智能体在行动前写下的信念行。同时发布 Pro Worlds：智能体透过小窗口看大世界的视觉谜题基准。

三个视觉语言模型、三个基准（其中两个未参与训练）共九组设定：

- RLVB 全部高于基座模型，平均提升 **17.1%**。
- 同样用结果奖励时，GRPO 和 PPO 平均低于基座。
- 相对「用 LLM 评判做过程奖励的 PPO」，RLVB 平均高 **9.3%**，GPU 小时约为其 **1.6** 分之一（摘要写作 1.6 times fewer GPU-hours）。
- 在有足够证据时才作答的回合比例，三个基准上从基座的 **8% / 0.4% / 36%** 升到 **51% / 12% / 74%**。准确率提升主要来自更多地在高证据水平作答。
- 证据不足、且信念行仍列出多个答案时仍提交的回合，从基座的 **3–68%** 降到 **0.1–2.2%**。摘要称训练后的智能体是在按自己的信念行动，信念行本身并不系统性比基座更精确。
