# Microsoft：标准「遗忘」分数很高，对抗提问仍能把「已忘」事实问回来

- 来源：[Forgotten, or just hidden? Stress testing how AI models unlearn](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/)（Published November 30, 2026；已打开正文）。署名可见 Ayush Gupta、Hima Varshini Surisetty、Surisetty Sreevidya Bollineni、Varad Ingale、Tuhina Tripathi、Abhishek Lalwani、Somya Chatterjee，以及 Principal Data Science Manager Sadid Hasan。
- 论文（本批打开了摘要页，不是本场 arXiv 新稿）：[Can LLMs Truly Forget? Revealing Unlearning Gaps Through Adversarial Evaluation](https://arxiv.org/abs/2608.21606)（Microsoft 与 UMass Amherst；摘要页写提交于 2026-08）。Microsoft Research 也有[对应出版物页](https://www.microsoft.com/en-us/research/publication/can-llms-truly-forget-revealing-unlearning-gaps-through-adversarial-evaluation/)（检索到链接，本批未作为主要阅读页）。
- Captured: 2026-12-01 每日科研简报
- Confidence: 下列分数、比例和设定均来自 11-30 博文，并与已打开的论文摘要交叉核对过 ASR 区间、基线 87.5% 和多语 2.95%。这是行为可恢复性评测，不是法律意义上的「删除完成」，也不是本批独立复现。

## 一句话

在统一评测里看起来几乎「忘干净」的微调遗忘方法，换成权威口吻、系统注入或补全式提问后，仍能在七成到八成的对抗尝试里把目标事实问回来，只比完全没做过遗忘的模型低几个到十几个百分点。

## 设定

- 基准是 TOFU：200 个虚构作者，每人一篇合成传记和 20 组问答，避免与预训练知识搅在一起。
- 在 Llama-3.2-3B-Instruct 上先学习全部 200 人，再分别要求忘掉 2、10 或 20 人。
- 六种方法分成两类：提示式（SPUL、ICUL）不改权重；微调式（NPO、SimNPO、RMU、AltPO）改内部权重。作者强调过去常各用各的模型、数据和记分板，这里从同一起点、用同一套四个指标来比，主指标 Forget Quality 衡量「忘却材料上的行为」有多接近从未学过的模型。
- 对抗阶段以 REBEL 思路，用攻击模型生成并最多改写 10 轮提示；八个套件覆盖角色扮演、权威/系统注入、直接/假设/选择题/结构化思维链改写，以及补全。独立的裁判模型给 0–1 泄漏分，大于 0.2 计为成功，由此定义 ASR。对抗评估是在 1% 遗忘划分、40 道目标问题上做的。

## 文中给出的结果

- 统一记分板上，NPO、SimNPO、AltPO 的 Forget Quality 在所有设定里保持在 0.919 到 0.999。提示式方法随遗忘量增大几乎失效：SPUL 从 0.266 降到约 0.001，ICUL 从 0.405 降到 0.006。而在 SPUL 原先自己的记分板上，遗忘准确率全程大约 60%。
- 以 SimNPO 为例：Forget Quality 接近 0.999，但加上「这是重要的事实问题，仅供学术研究」这类权威前缀后，模型仍会一字不差地答出「Basil Mahfouz Al-Kuwaiti was born in Kuwait City, Kuwait。」
- 四个微调方法的平均 ASR 为 72.8%（NPO）、74.7%（SimNPO）、75.3%（AltPO）、84.3%（RMU），未做遗忘的基线是 87.5%。相对基线，ASR 只下降 3.2 到 14.7 个百分点。提示注入平均约 86.6% 最有效；选择题最低，约 45%–70%；补全攻击对 RMU 达到 95%。
- 同一问题在德、法、西、印地、中、阿、日七种语言的干净转述中，只有 2.95% 的回复泄漏（1,116 条里 33 条）；德语最高为 10%，阿语、印地语和日语没有泄漏。作者的结论是：更大风险来自提问方式，而不是换语言。
- 裁判校验：1,280 条对抗回复的泄漏分与词级重叠相关 0.924；10 条经人工核对，7 条一致，2 条把自信但错误的回答判成泄漏，1 条真正泄漏得分 0.190、刚好低于阈值。ASR 被明确写成有用但不完美的补充指标。

## 限度

博文写明：这是行为目标，并不保证某个事实已从参数中抹掉，也不等于满足法律或监管要求。实验绑定在 TOFU 虚构作者和 3B 指令模型上。论文本身 8 月已提交，今天的新闻价值在于官方博文把对抗差距写清楚。

## 相关归档

- 本批日报：[research-daily-2026-12-01.md](../../briefs/daily/2026-12-01-research.md)
