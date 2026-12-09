# VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting

- 标题：VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting
- 作者：Sayan Dhan, Selvaraju Natarajan
- 日期：2026-12-02（arXiv 提交）；列表于 2026-12-03（周四场）挂出
- 来源：arXiv 2612.03947（cs.LG，交叉 cs.AI, q-fin.CP）
- 所属方向：B
- 建议优先看：是
- 链接：
- https://arxiv.org/abs/2612.03947
- https://arxiv.org/pdf/2612.03947
- 数据市场与频率：摘要未给出具体市场与频率；对象是随机波动率预测，发现的因子用于参数化局部 Ornstein–Uhlenbeck 过程。
- 目标变量与预测期限：随机波动率预测；用解析条件公式在发现的因子上做预测。
- 摘要要点：把符号因子发现与随机波动率预测结合起来：语法掩码策略用结构感知 Transformer 生成公式，发现的因子参数化局部 OU 过程，并用其解析条件规律做预测。属于可解释/符号因子驱动的波动率预测，而不是 HAR 变体。
- 为何收入：直接针对随机波动率预测，且把可学习因子接入连续时间波动率动态，对任务 B 有方法对照价值。市场与是否使用已实现方差需读全文确认。
- 方法 / 基准 / 指标：方法：符号因子发现 + 局部 OU。全文已从 arXiv 下载。
- 全文：已下载开放全文
- 本地 PDF：[2612.03947-dhan-volsdefactor.pdf](../../assets/literature/2612.03947-dhan-volsdefactor.pdf)
