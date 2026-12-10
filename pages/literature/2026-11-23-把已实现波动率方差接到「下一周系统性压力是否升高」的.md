# Volatility-aware market-based indicators for weekly systemic-risk forecasting: evidence from U.S. financials

- 标题：Volatility-aware market-based indicators for weekly systemic-risk forecasting: evidence from U.S. financials
- 作者：Mile Bošnjak, Mirjana Pejić Bach
- 日期：2026-11-20（published online）
- 来源：Central European Journal of Operations Research；DOI: 10.1007/s10100-026-01054-6
- 所属方向：B / D
- 建议优先看：否
- 链接：
- https://doi.org/10.1007/s10100-026-01054-6
- https://link.springer.com/article/10.1007/s10100-026-01054-6
- 数据市场与频率：美国主要金融机构日度股价，样本自 2012 年起；构造综合系统性风险指数（SRI），再做一周 ahead 预测。非 A 股。
- 目标变量与预测期限：未来一周的系统性风险指数（SRI）。SRI 由已实现波动率、市场共变，以及用 VIX 度量的市场风险厌恶合成。预测因子包括已实现方差、滚动相关、最大回撤、EGARCH(1,1) 条件波动率，以及 SRI 滞后项。
- 摘要要点：在扩展窗口 walk-forward 下比较 ElasticNet、XGBoost、人工神经网络与自回归基准。用 AUC 与 RMSE，并做敏感性、消融、稳健性与显著性分析。市场指标对未来系统性压力有预测内容；ElasticNet 总体最强，XGBoost 紧随其后，更复杂设定没有系统增益。额外的模糊波动率变换几乎不带来增量预测价值。主要发现在不同压力阈值、训练窗长和模型更新频率下保持稳定。作者把它定位为可解释的金融稳定监测决策支持，而不是交易信号。
- 为何收入：把已实现波动率/方差接到「下一周系统性压力是否升高」的预测，接近任务 D 的下游风险/可交易性判断，也使用了 RV 与 EGARCH。不是 HAR，也不是个股 1/5 分钟或次日波动率。
- 方法 / 基准 / 指标：方法：SRI 合成 + ElasticNet / XGBoost / ANN / AR；扩展窗口 walk-forward。指标：AUC、RMSE，另有敏感性与消融。全文 PDF 为期刊订阅内容，本批未下载；以上摘自 Springer 公开摘要页。
- 全文：未取得全文（期刊订阅）
