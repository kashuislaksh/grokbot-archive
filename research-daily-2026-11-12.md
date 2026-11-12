# 每日科研简报归档（2026-11-12）

- Captured for: 情报官每日科研简报（量化：已实现方差/波动率估计、HAR 及对照、A 股开盘/午休机制、Barra 风控、尺度变换与可交易性）
- Date: 2026-11-12（北京时间）
- Nature: 本日起按新范围执行；只收录有阅读或复现价值的论文/方法更新。仅记录实际打开过的来源。
- Coverage: arXiv `/list/*/new` 显示 Wednesday, 11 November 2026 新挂牌（q-fin、econ.EM、stat.AP、stat.ME）；并用 arXiv API 按 submittedDate 检索 q-fin.ST/RM/TR/CP/MF、econ.EM、stat.ME/AP，以及标题含 realized volatility / HAR-RV / Barra / intradaily volatility 等词的近期条目。SSRN 站点浏览返回 403，改用公开检索核对近 48 小时新挂牌；期刊 online-first 检索未发现可核验的 11-10 至 11-12 新上线且在范围内的条目。周四（12 日）arXiv 挂牌要等当晚 20:00 ET 才发布，本批未纳入。

## 结论

今日无达到阅读门槛的更新。不写主题笔记。

## 已打开但未过门槛的条目（供去重，不作为简报条目）

### Parrella & Wu, 2026, arXiv 2611.13212
- Source: [abs](https://arxiv.org/abs/2611.13212)、[html](https://arxiv.org/html/2611.13212v1)（submitted 9 Nov 2026；周三挂牌，stat.AP / econ.EM 等）
- 标题使用 realized volatility，但目标并非高频已实现方差。数据是 Yahoo Finance 四个美股指数（S&P 500、NASDAQ Composite、NYSE Composite、Dow Jones）2020-01-02 至 2025-12-31 的日收盘价，1508 个收盘价、1507 个对数收益 \(y_t=\log(P_t/P_{t-1})\)。预测目标定义为未来 \(H\) 日收益的样本标准差
  \(RV_{T,H}=\sqrt{\frac{1}{H}\sum_{h=1}^{H}(Y_{T+h}-\bar Y_{T,H})^2}\)，滚动窗口 250/500 日，预测期限 \(H=5,20\)。方法是在 Kim & Won (2018) 的 GARCH-LSTM 混合上加入 ARMA 均值，并用 forward bootstrap + conformal 做预测区间。对照是 GARCH(1,1)、EGARCH(1,1) 与 naive LSTM，**全文未出现 HAR / QLIKE / 分钟或日内已实现测度**。16 个情景相对 GARCH(1,1) 的几何平均：ARMA-H-GARCH 的 Rel-RMSE / Rel-MAPE / Rel-MDAE 为 0.952 / 0.919 / 0.942；naive LSTM 为 1.394 / 1.718 / 1.747。95% 区间方面，作者推荐 M-H-GARCH + conformal + 经验残差，Mean-coverage 0.925、Min-coverage 0.898、相对区间长度 1.437。未见代码仓。
- 未过门槛原因：与用户的日度高频 RV、分钟收益标准差、1/5 分钟或集合竞价/午休预测不是同一目标；美股日频、不迁到 A 股机制；也没有 HAR 对照。预测区间方法本身一般，但不足以单独构成复现优先级。

### Shabashev, 2026, arXiv 2611.14117
- Source: [abs](https://arxiv.org/abs/2611.14117)、[html](https://arxiv.org/html/2611.14117v1)（submitted 10 Nov 2026；周三挂牌，q-fin.TR）
- Bitfinex / Bitstamp 的 Level-3 订单流（主语料约 2026-09-20 至 10-02 两周）预训练 3 亿参数生成模型，再微调同时预测微价格收益与已实现波动率（对 \((\mu_h,\log\sigma_h)\) 做解耦 Huber，波动率头是 \(\mathrm{Huber}(\log\sigma,\log rv)\)）。期限是亚秒至数秒（文中结果围绕 0.2–5 秒），作者写明预训质量主要迁移到方向预测而非波动率，波动率结果更薄且依赖状态，GARCH 因直接使用近期已实现波动率在较长亚秒窗上更强。市场为连续交易的加密货币，不是 A 股开盘/收盘集合竞价或午休。
- 未过门槛原因：频率、市场和样本长度都无法直接服务 1/5 分钟或日度 A 股波动率任务；也无 HAR 对照。

其他周三 q-fin / econ.EM 新稿（如期权价格曲面算子学习、Rule 605、区块链交易速度、最优平仓、表格基础模型预测盈余、高维 ES 回测、比特币幂律趋势等）与上述任务无直接方法迁移价值，未逐篇打开 PDF。
