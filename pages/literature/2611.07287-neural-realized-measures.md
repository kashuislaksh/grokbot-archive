# Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting

- 标题：Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting
- 作者：Brian Sing Fan Chan, Jennifer So Kuen Chan
- 日期：2026-11-05（提交；本周窗口边缘）；ICAIF 2026 会议论文集 2026-11-13
- 来源：arXiv 2611.07287（q-fin.ST, stat.ML）；ICAIF 2026（DOI: 10.1145/3858063.3858785，CC BY 4.0）
- 所属方向：A / B
- 建议优先看：是
- 链接：
- https://arxiv.org/abs/2611.07287
- https://arxiv.org/pdf/2611.07287
- https://doi.org/10.1145/3858063.3858785
- 数据市场与频率：加密货币（六个品种）；另有 Heston 模拟。5 分钟数据，按 UTC 日聚合。非 A 股，无隔夜/午休机制，但日内聚合方法可迁移。
- 目标变量与预测期限：日度已实现测度的构造，以及用 SF / HAR / MIDAS 预测潜在积分方差；模拟中同时评估同期与次日积分方差。
- 摘要要点：高频波动率预测通常把测度构造与预测分开：先用固定规则把日内观测压成日度已实现测度，再交给预测模型。本文提出 Neural Realized Measures（NRM）：保留既有已实现测度的日内贡献项，但用正的、均值归一、依赖上下文的权重替代均匀加总；均匀权时恰好还原原始已实现测度（RRM）。因此 NRM 仍是显式加权和，可做 bar 级归因。在 SF、HAR、MIDAS 设定下与对应 RRM 对照。Heston 模拟中，NRM 在各原语—机制组合上降低同期与次日潜在积分方差的 RMSE。六个加密货币、五分钟数据上，54 组样本外配对中 NRM 均改善 QLIKE，SF/HAR/MIDAS 平均增益分别为 7.23%、8.15%、9.22%。消融与 SHAP 显示学到的分配含日内时段与非线性局部上下文效应。
- 为何收入：直接针对「先把分钟数据聚合成日度已实现测度、再做波动率预测」这一管道，把聚合权重做成可学习、且能还原经典 RV 的特例；对照包含 HAR，指标含 QLIKE。是本周与任务 A/B 最贴近的一篇。
- 方法 / 基准 / 指标：方法：在已有已实现测度原语上学习上下文相关聚合权重，嵌套经典均匀加总。基准：SF、HAR、MIDAS + 对应 RRM。指标：RMSE、QLIKE。数据：Heston 模拟；六种加密货币五分钟数据。全文已从 arXiv 下载。会议正式版本同期在 ICAIF 2026 上线，ACM PDF 因站点拦截未另存。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.07287-neural-realized-measures.pdf](../../assets/literature/2611.07287-neural-realized-measures.pdf)
