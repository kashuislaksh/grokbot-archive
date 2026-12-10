# Macroeconomic information and gold futures volatility forecasting across market periods: A heterogeneous autoregressive–machine learning comparison on COMEX

- 标题：Macroeconomic information and gold futures volatility forecasting across market periods: A heterogeneous autoregressive–machine learning comparison on COMEX
- 作者：Prapassorn Wareesri, Subunn Ieamvijarn
- 日期：在线发表 2026-12-04
- 来源：Investment Management and Financial Innovations 23(4):519–536，DOI 10.21511/imfi.23(4).2026.31
- 所属方向：B / D
- 建议优先看：是
- 链接：
- https://doi.org/10.21511/imfi.23(4).2026.31
- 数据市场与频率：COMEX 黄金期货，2014-01 至 2025-12，3,016 个日度观测；样本外 2023-11 至 2025-12。有配套 Zenodo 复制数据与代码。
- 目标变量与预测期限：日度黄金期货波动率预测；HAR / GARCH 每日重估，机器学习模型固定训练。
- 摘要要点：比较七个模型。HAR-LSTM 混合的 MSE 最低（0.6278，HAR-RV 为 0.6640，Diebold–Mariano p<0.001），五个随机种子都优于 HAR-RV；单独 LSTM 与 XGBoost 则没有。加入 VIX、美元、原油和标普 500 的 HAR-X 并未改进（MSE=0.6803）。GARCH 族 MSE 更高但 QLIKE 更低，且 95% VaR 覆盖充分；在 Jensen 反变换校正后，HAR-LSTM 是唯一 95% 覆盖充分的对数方差模型。结论：HAR 结构加按时间验证的循环网络可改进点预测，而日度宏观信息没有增量预测价值。
- 为何收入：直接以 HAR-RV 为基准的波动率预测赛马，并明确做了对数方差的 Jensen 反变换（任务 D）。市场是黄金期货而非 A 股。
- 方法 / 基准 / 指标：方法：HAR、HAR-X、HAR-LSTM、XGBoost、LSTM、GARCH 族；Jensen 反变换。指标：MSE、QLIKE、95% VaR 覆盖、DM 检验。全文已下载（CC BY）。
- 全文：已下载开放全文
- 本地 PDF：[imfi-2026-31-wareesri-har-gold.pdf](../../assets/literature/imfi-2026-31-wareesri-har-gold.pdf)
