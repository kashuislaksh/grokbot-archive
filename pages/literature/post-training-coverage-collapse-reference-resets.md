# 后训练策略优化的覆盖崩塌与 Reference Reset

- 论文：[A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](https://arxiv.org/abs/2611.14467)（[HTML](https://arxiv.org/html/2611.14467v1)），arXiv 2026-11-10 提交，周三（11-11）挂牌；作者 Audrey Huang、Nan Jiang、Sham M. Kakade、Sadhika Malladi、Akshay Krishnamurthy、Dylan J. Foster
- 未见官方代码仓。

## 一句话
把「从基座模型里还能采样到的好回答」放大，是后训练该有的保证；标准 REINFORCE（以及以其为基础的 PPO / GRPO）即使奖励在涨，也可能把最优回复的概率推到接近零。反复把 KL 参考策略重置到最近策略，可以使这类算法重新变成覆盖保持的。

## 概念
- **覆盖（coverage）**：基座模型生成最优回复的难易程度。
- **覆盖保持（coverage-preserving）**：总样本数和梯度步数由基座覆盖率决定，并能学到近似最优策略。这对应「只放大基座已经采样得到的能力」。

## 主要结果
1. **覆盖崩塌（coverage collapse）**：REINFORCE 可以在奖励改善的同时，把最优回复概率打到接近零，优化随之停滞；即便初始覆盖良好，收敛也可能需要指数级步数。该失败在精确梯度下就会出现，对基座模型做固定 KL 正则也消除不了。
2. **Reference reset**：反复把 KL 参考重置为「当前最新策略」，可以缓解覆盖崩塌。作者把它形式化为 **Approximate Policy Mirror Descent（APMD）**：依次近似求解一串 KL 正则 RL 子问题。重置之后可以用更强的正则（每个子问题更好解），同时仍能收敛到全局最优。
3. **哪些常用算法是覆盖保持的**：在预训练特征上的 softmax 线性策略设定下，作者给出第一组全局收敛保证——带显式 KL 正则和 reference reset 的 stylized PPO / GRPO，以及隐式实现同一思路的平方损失算法（包括训练 Kimi 所用的那类）是覆盖保持的。文中据此讨论正则、裁剪和目标函数如何影响后训练的采样与优化代价。

## 为何值得记
直接解释「奖励在涨、能力却丢了」以及为何有人要周期性重置参考策略；阅读 GRPO / PPO / Kimi 类后训练配方时，应把 reference reset 当作一等设计选择，而不只是工程细节。

## 关键词
coverage collapse, reference reset, APMD, GRPO, PPO, KL regularization, post-training, Kimi
