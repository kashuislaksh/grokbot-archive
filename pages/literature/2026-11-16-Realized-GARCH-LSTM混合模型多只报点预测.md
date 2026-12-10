# Prediction Inference for Hybrid Models on Realized Volatility Forecasting

- 标题：Prediction Inference for Hybrid Models on Realized Volatility Forecasting
- 作者：Kyle Parrella, Kejin Wu
- 日期：2026-11-09（arXiv 提交；约 11-11 挂牌）
- 来源：arXiv 2611.13212（stat.AP, econ.EM, stat.CO, stat.ME, stat.ML）
- 所属方向：B
- 链接：
- https://arxiv.org/abs/2611.13212
- https://arxiv.org/pdf/2611.13212
- 数据市场与频率：Yahoo Finance 四个美股指数（S&P 500、NASDAQ Composite、NYSE Composite、Dow Jones），2020-01-02 至 2025-12-31 的日收盘价（1508 个收盘价、1507 个对数收益）。日频，不是高频已实现方差。
- 目标变量与预测期限：作者把「已实现波动率」定义为未来 H 日收益的样本标准差，H=5,20；滚动窗口 250/500 日。不是分钟收益标准差，也不是标准日度 RV。
- 摘要要点：GARCH-LSTM 混合模型多只报点预测。本文在 Kim & Won（2018）的 GARCH-LSTM 上加入 ARMA 均值，并用 forward bootstrap 与 conformal 做区间。对照为 GARCH(1,1)、EGARCH(1,1) 与 naive LSTM。16 个情景相对 GARCH(1,1) 的几何平均：ARMA-H-GARCH 的 Rel-RMSE / Rel-MAPE / Rel-MDAE 为 0.952 / 0.919 / 0.942；naive LSTM 为 1.394 / 1.718 / 1.747。作者推荐 M-H-GARCH + conformal + 经验残差，Mean-coverage 0.925、Min-coverage 0.898、相对区间长度 1.437。未见代码仓。
- 为何收入：标题与波动率预测相关，且做了混合模型的预测区间；按鲸吞法收入，但必须标明其 RV 定义是日收益窗口标准差，全文未见 HAR / QLIKE / 分钟已实现测度。
- 方法 / 基准 / 指标：方法：ARMA-GARCH-LSTM + bootstrap/conformal 区间。基准：GARCH、EGARCH、naive LSTM。指标：RMSE/MAPE/MDAE 与覆盖率。已下载全文。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.13212-parrella-wu-rv-hybrid.pdf](../../assets/literature/2611.13212-parrella-wu-rv-hybrid.pdf)
