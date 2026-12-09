# Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? A Leakage-Free Walk-Forward Study of Intraday DJIA Data

- 标题：Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? A Leakage-Free Walk-Forward Study of Intraday DJIA Data
- 作者：Gabriele Ranco
- 日期：2026-11-20（arXiv 提交）；q-fin 列表于 2026-11-23（周一场）挂出
- 来源：arXiv 2611.27616（q-fin.CP）
- 所属方向：A / B
- 建议优先看：是
- 链接：
- https://arxiv.org/abs/2611.27616
- https://arxiv.org/pdf/2611.27616
- 数据市场与频率：美股道琼斯工业平均指数 29 只成分股；1 分钟数据，545 个交易日（2012–2015）。预测对象是下一日已实现协方差矩阵。非 A 股，无集合竞价或午休机制。
- 目标变量与预测期限：下一交易日已实现协方差（one-day-ahead）。
- 摘要要点：作者把随机矩阵清洗相关、Tsallis 尾部指数和 Hawkes 强度作为输入，构建 Physics-Inspired Neural Covariance（PINC）网络，并可加入仅在验证集上选择权重的 Fokker–Planck 风格正则。对照包括样本协方差、Ledoit–Wolf、RMT、极值协方差、HAR-RV、LSTM，以及同等容量的普通网络。嵌套 walk-forward 共 11 折、231 个样本外交易日、3 个随机种子，并做了前瞻泄漏检查。全文补充：Fokker–Planck 正则在每一折验证集上都被拒绝，因而 PINC 与同等容量普通网络重合；神经网络显著优于静态协方差估计（Holm 调整后 p < 0.001），但相对 HAR-RV（p = 0.151）和 LSTM（p = 0.528）没有统计显著改进；去掉 RMT、Tsallis 或 Hawkes 输入也没有可检测贡献；最小方差组合在计入成本后没有显著 Sharpe 提升。作者的结论是：在该样本与设定下，这些经济物理成分并未带来超越 HAR 类基准的可测增益。
- 为何收入：本周与任务 A/B 最贴近的一篇之一：用 1 分钟数据做下一日已实现协方差预测，并直接把 HAR-RV 作为强基准。对用户关心的日度波动率/协方差预测和 HAR 对照有直接方法价值；须标明市场是美股、样本只到 2015 年，不能直接外推到 A 股。
- 方法 / 基准 / 指标：方法：PINC 神经网络（RMT 清洗相关、Tsallis、Hawkes 输入；可选扩散正则）。基准：样本 / Ledoit–Wolf / RMT / EVT 协方差，HAR-RV，LSTM，同等容量普通网络。指标：协方差预测误差、最小方差组合样本外 Sharpe（含成本）、Holm 调整检验。全文已从 arXiv 下载。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.27616-ranco-pinc-covariance-djia.pdf](../../assets/literature/2611.27616-ranco-pinc-covariance-djia.pdf)
