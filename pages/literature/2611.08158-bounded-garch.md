# Bounded GARCH Processes

- 标题：Bounded GARCH Processes
- 作者：Wagner Barreto-Souza
- 日期：2026-11-05（arXiv 提交；PDF 文内日期 2026-11-06；本周窗口边缘）
- 来源：arXiv 2611.08158（stat.ME, stat.AP）
- 所属方向：A / B
- 链接：
- https://arxiv.org/abs/2611.08158
- https://arxiv.org/pdf/2611.08158
- 数据市场与频率：实证为 Vanguard 房地产 ETF（VNQ）与 iShares 20+ 年期国债 ETF（TLT）的月度已实现相关。非 A 股、非分钟频率。
- 目标变量与预测期限：有界序列（如已实现相关）的条件异方差/波动率；强调预测分布不越出自然边界。
- 摘要要点：标准 GARCH 针对实值序列，但已实现相关等序列落在紧区间上，直接拟合常导致预测越界；用链接函数映到实直线又可能损害解释性并带来估计偏差。本文提出 Bounded GARCH（B-GARCH），通过参数约束几乎必然保持有界支持，并建立严平稳与遍历性，用条件极大似然估计，证明相合与渐近正态。实证表明 B-GARCH 能刻画波动聚集并消除传统 GARCH 的越界问题。
- 为何收入：已实现相关是有界已实现测度；文章讨论对有界波动率类序列直接套用普通 GARCH 或做非线性变换的问题，与尺度变换/支持约束有关。
- 方法 / 基准 / 指标：方法：有界支持下的 GARCH 类条件方差方程 + CML。对照：传统 GARCH 及链接变换做法。全文已下载。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.08158-bounded-garch.pdf](../../assets/literature/2611.08158-bounded-garch.pdf)
