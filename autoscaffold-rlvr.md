# AutoScaffold：用冻结教师自动给 RLVR 写训练脚手架

- 论文：[AutoScaffold: AI-Guided Scaffolding for Reinforcement Learning of Language Models](https://arxiv.org/abs/2611.14515)（[HTML](https://arxiv.org/html/2611.14515v1)），arXiv 2026-11-10 提交，周三（11-11）挂牌；作者 Zijian Zhang、Rizhen Hu、Jiangweizhi Peng、Shiyang Li、Sujay Bhatt、Sihan Zeng、Mingyi Hong
- 打开全文后未见作者官方代码仓。

## 一句话
RLVR 的结果奖励把整次尝试压成一个数，训练过程里大量信息被丢掉。AutoScaffold 让一个冻结教师根据学生的训练经历自动写两类脚手架（类级策略、题级提示），评测时全部去掉；四个域上都高于对应 RL 基线。

## 方法
- 脚手架只是加进训练提示的纯文本，RL 算法本身不改（实验里用过 GiGPO、GRPO、DAPO 和基于量规的 GRPO）。脚手架 token 不回传梯度；奖励仍按原任务计。
- 类级脚手架按注入概率 \(q[C]\) 随机出现，可随训练逐渐降低支持；题级提示针对难题。评测去掉脚手架，因此训练中也保留无脚手架 rollout，既练独立解题，也给教师看真实能力。
- 教师周期性查统计 / 轨迹 / 分组工具和自己的决策记忆，提出修改；类级改动要先在 held-out 上验证再部署。去掉这段验证，ALFWorld 成功率会掉 **14.1** 分。
- 教师 API 费用：各域整次 run 约 **$2.35–$5.57**；单次更新的墙钟时间主要花在验证 rollout（约 11–21 分钟），教师本身约 3–5 分钟。

## 评测（均在无脚手架条件下）
- **ALFWorld**（Qwen2.5-1.5B-Instruct，GiGPO 基线，3 个种子）：成功率 **93.9%**，比 GiGPO 高 **7.2** 分；六类任务中五类最好，提升最大的是 GiGPO 最弱的 Look（+19.7）、Cool（+16.2）、Pick2（+15.3）。该 1.5B 学生还超过使用 Qwen2.5-7B-Instruct 的 SkillRL（89.9%）和 SkillC（90.6%），且后两者评测时仍保留技能。
- **搜索 QA**（Qwen2.5-3B-Instruct，只在 NQ 与 HotpotQA 上训练）：平均 exact match **46.1%**，比 GiGPO 高 **4.0** 分；五个域外基准平均 +4.1，与两个域内 +3.8 相当，并超过 7B Skill0 的 44.4%。
- **数学**：Qwen3-4B-Instruct 平均 **70.1%**，比 GRPO 高 1.4 分，与手写提示课程的 SAGE（70.0%）持平。Nemotron-1.5B 平均 **62.4%**，比 DAPO 高 2.0、比 QuestA 高 1.3，训练步数 350 vs QuestA 的 1,100（约三分之一）；该 1.5B 也超过 DeepSeek-R1-Distill-32B 的 58.1%。
- **KernelBench**：正确率最多高 **3.0** 分；「正确且快于 PyTorch 参考实现」的比例最多高 **5.0** 分。

## 为何值得记
把「训练时给提示、评测时去掉」做成无须人手改课程的 AI-for-AI 循环，而且在 agent（ALFWorld）、搜索、数学和 kernel 生成上用同一套框架。和只改 RL 损失是正交的。

## 关键词
AutoScaffold, RLVR, scaffolding, GiGPO, GRPO, DAPO, ALFWorld, KernelBench, QuestA
