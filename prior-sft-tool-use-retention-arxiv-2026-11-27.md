# PRIOR：SFT 里的预调用推理，会影响 RL 阶段能否留住工具使用（arXiv:2611.33648）

- Source: [PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL](https://arxiv.org/abs/2611.33648)（Kaiwen Hu、Hyunin Lee、Joseph Suh、Serina Chang；Shuai Shao、Yong Zhang、Namyong Park、Xiaoqiang Luo、Luke Simon（Meta）；Somayeh Sojoudi；UC Berkeley 与 Meta；arXiv 周四 2026-11-26 新稿。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-27 每日科研简报
- Confidence: 工具发起率「上升 / 下降 / 崩溃」以及过滤策略「提高准确率」均来自摘要的定性表述，摘要未给出具体百分点。Low / Medium / High 是按工具调用深度划分、token 预算大致对齐的 SFT 数据，不是对一般 SFT 语料的普适分级。代码：https://github.com/kaotty/PRIOR

## 一句话

SFT 学会的工具使用，进入 RL 后不一定留得住。问题不一定出在 RL 算法本身：SFT 轨迹里每次调工具之前有没有足够的推理，会改变工具使用在结果奖励下是否被保留。

## 设定与主要数字

作者构造了 token 预算大致匹配、但工具调用深度不同的 Low、Medium、High 三套 SFT 数据，再走同一套 RL。三个初始化的 RL 训练准确率接近，工具使用动态却差很多：工具发起率在 Low 上升，在 Medium 下降，在 High 崩溃。High 轨迹在每次调用前的推理明显更少。

理想化分析给出一种选择性保留的看法：在只优化最终对错时，整体准确率和「调用了工具时的准确率」优势可以留下，但工具发起率只有在「用工具的轨迹比不用更好」时才会上升。

据此，他们按平均预调用推理长度对原来的 High 轨迹排序，在大致对齐累计 SFT token 暴露的前提下只保留最长的那些。这种过滤提高了 RL 之后的准确率，以及「调用了工具时最终答对」的比例，但并不在多个基准上一致地提高工具发起率。
