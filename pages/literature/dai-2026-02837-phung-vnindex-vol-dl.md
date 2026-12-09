# Likelihood based deep learning for volatility forecasting using Vietnam stock market data

- 标题：Likelihood based deep learning for volatility forecasting using Vietnam stock market data
- 作者：Quang Phung Duy, Huyen Nguyen Khanh, Quyen Hoang Nam, Linh Dan Nguyen Thi, Duong Bui Đuc, Minh Nguyen Hai, Nam Dang Bui
- 日期：2026-11-27（Discover Artificial Intelligence online）
- 来源：Discover Artificial Intelligence，DOI 10.1007/s44163-026-02837-1
- 所属方向：B
- 建议优先看：否
- 链接：
- https://doi.org/10.1007/s44163-026-02837-1
- 数据市场与频率：越南 VN-Index 日收盘价，2000–2024，共 5,932 个交易日。不是分钟已实现测度，也不是 A 股。
- 目标变量与预测期限：金融波动率预测（日度）；公开摘要未把预测期限写成 1/5 分钟或明确的多日ahead 列表。
- 摘要要点：在统一深度学习框架下比较似然优化与常规 MSE。对照包括经典 ARMA–GARCH、DNN 和 LSTM。全文摘要称：在所采用的评价指标下，用常规 MSE 训练的 LSTM 总体最好；似然优化有有竞争力的预测表现和跨分区的稳定收敛；深度学习在该实验设定下总体优于 ARMA–GARCH；似然优化在点预测精度上并不一致地胜过 MSE，但提供与波动率建模更对齐的概率学习框架。
- 为何收入：新兴市场日度波动率预测，并以 ARMA–GARCH 为基准比较深度学习，属于任务 B 的对照。须标明对象是日收盘波动率而非已实现分钟测度。
- 方法 / 基准 / 指标：方法：DNN / LSTM，MSE 与似然优化。基准：ARMA–GARCH。指标：摘要所称的预测评价指标（点预测精度等）。全文已从 Springer 开放 PDF 下载。
- 全文：已下载开放获取 PDF
- 本地 PDF：[dai-2026-02837-phung-vnindex-vol-dl.pdf](../../assets/literature/dai-2026-02837-phung-vnindex-vol-dl.pdf)
