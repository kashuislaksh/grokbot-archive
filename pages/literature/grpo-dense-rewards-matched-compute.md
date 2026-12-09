# 等算力下，GRPO 的稠密过程奖励并不更划算

- 论文：[Are Dense Rewards Worth Their Tokens in GRPO?](https://arxiv.org/abs/2611.13560)（[HTML](https://arxiv.org/html/2611.13560v1)），arXiv 2026-11-10 提交，周三（11-11）挂牌；作者 Vikash Singh、Weicong Chen、Debargha Ganguly 等（Case Western Reserve University 等）
- 代码：[vicky157/grpo-validation](https://github.com/vicky157/grpo-validation)

## 一句话
按「每次参数更新」看，给 GRPO 加 Monte-Carlo 过程奖励好像有用；但把 continuation 消耗的 token 算进同一预算后，排名会反转，稠密奖励不再优于只要最终答案的 GRPO。

## 协议
- 标准 GRPO 把一次解答的所有 token 记同一份结果奖励。稠密过程奖励（例如对每一步采样 continuation、用 Monte-Carlo 估分）会改变更新方向，但代价很高：在作者的设定里，continuation 就占全部生成 token 的 **91%**。
- 他们提出 **matched-compute**：每次训练干预分到相同的生成 token 预算和训练 GPU 小时，并预注册实验、控制副作用。附录写明相关研究共 **1,668** 次 run、约 **1,468** GPU 小时（每 run 一张 GPU，主实验在 H200）。

## 主要数字
- 在 Qwen2.5-1.5B 上，Monte-Carlo 奖励按更新次数领先标准 GRPO，但等 token 时低 **14.3** 个百分点，等训练时间时低 **7.8** 个百分点。四种稠密奖励变体即便给同样训练时间，也没有超过 GRPO。
- 单 batch 的 per-token 梯度检验能排出与训练一致的奖励优劣，但对每种奖励都高估约 1–2 分，幅度已经相当于它想检测的那点增益。
- 相对地，优先训练「预测成功率最接近 1/2」的题目，在等算力下有正向结果：Qwen3-0.6B **+1.7** 分、Qwen2.5-1.5B **+0.8** 分；增益出现在训练早期，标准 GRPO 把初始学习率加倍后能追到差距 **0.5** 分以内。一条简单规则（候选题被预测为失败居多）在六项预注册检验里的五项中预测了增益出现位置。

## 作者的主张
训练干预要报告 token 与 GPU 小时预算、verifier、复现用的模型，以及基线怎么调过。有些「看起来有用」的稠密奖励，在等算力下站不住；提示选择这类更便宜的干预则可以通过同一检验。

## 为何值得记
读「过程奖励 / 逐步 credit」论文时，先问有没有和 outcome-only GRPO 对齐算力。这是一个可直接套用的评测标准，不是又一个新算法。

## 关键词
GRPO, dense reward, process reward, matched compute, RLVR, prompt selection
