# 量化研究周报 2026-11-23

- 批次：每周量化研究扫描
- 覆盖窗口：自上次成功运行（2026-11-16 北京时间早批）以来，至 2026-11-20 的 arXiv 公布场次，以及 2026-11-16 至 2026-11-23 的期刊 online-first。上周早批明确未纳入 11-16 当天 20:00 ET 的 arXiv 新挂牌，本批已补入该场及之后 Tue–Fri 场。本批运行时（11-23 08:30 北京时间，对应 11-22 19:30 ET）周日场尚未公布，arxiv.org/list/q-fin/new 仍显示 Friday, 20 November 2026。
- 扫描：arXiv 类别 q-fin.ST/RM/TR/CP/MF、stat.ME/AP、econ.EM 的提交/更新日期窗口与 q-fin pastweek HTML（Mon 16–Fri 20）核对；关键词检索（含 cs.LG/stat.ML 中标题明确涉及金融波动率或微观结构者）；Crossref 窗口检索与若干期刊 online-first 页。
- 未完成或受限：未能稳定打开 SSRN 页面核验本周新挂牌日期，公开检索也未找到可核验为 11-16 至 11-23 新挂牌的相关 SSRN 稿，因此本周没有收入 SSRN 条目。部分 Springer / JoVE 期刊全文为订阅，按公开摘要收录并在笔记中标明「未取得全文」。JoVE 一篇只有题录、没有摘要。
- 本周未发现直接研究 A 股开盘/收盘集合竞价或午休预测、也未发现明确的 Barra / 基本面多因子风险模型新稿。中国股票部门已实现波动率有一篇 Asia-Pacific Financial Markets 论文（月度、气候政策新闻）。
- 入库原则：鲸吞法，不按复现价值剔除。本周新窗口 11 篇；另补入上周窗口内已挂牌但漏收、且与任务 B 高度相关的 1 篇（Yao 等，Realized GARCH 连续时间扩展）。合计 12 篇。

## 建议优先看

- [Exploiting Common Volatility Dynamics in High-Dimensional Portfolio Selection](https://arxiv.org/abs/2611.23952)（A/C）— 用股票月度已实现波动率的共同动态做高维协方差预测与最小方差组合；对照含因子模型与池化 ARMA，并与 realized DCC、非线性收缩结合。须注意其月度 RV 由 21 个交易日的日对数收益平方和开方得到，不是分钟已实现测度。
- [Structured SDEs for Realized GARCH: Continuous-Time Volatility Modelling and Component-Level Analysis](https://arxiv.org/abs/2610.17732)（B，上周补入）— 把已实现测度反馈写入连续时间潜在方差，并系统对照 GARCH、Realized GARCH、HAR 与 HEAVY，目标是次日积分方差，指标含 QLIKE。
- [High-Dimensional Approximate Factor Models with Score-Driven Dynamics: Estimation and Inference](https://arxiv.org/abs/2611.20030)（C/B）— 高维近似因子模型的潜因子动态采用多元 score-driven（GAS 一类）设定，同时覆盖条件均值与条件方差，并给出识别约束下的预测区间。
- [Climate Policy Uncertainty, Information Decay, and Sectoral Volatility in China’s Equity Market: Evidence from High-Carbon and Low-Carbon Industries](https://doi.org/10.1007/s10690-026-09658-3)（B）— 本周少见的中国股票部门已实现波动率论文，但频率是月度、驱动是气候政策新闻，不是 HAR 或集合竞价/午休预测。

## A. 已实现方差 / 已实现波动率及其估计

- **建议优先看** [Exploiting Common Volatility Dynamics in High-Dimensional Portfolio Selection](https://arxiv.org/abs/2611.23952) — Dominik Ammon, Julian Heinz；标签 A/C；[笔记](notes/2611.23952-ammon-heinz-common-vol-dynamics.md)；[PDF](assets/2611.23952-ammon-heinz-common-vol-dynamics.pdf)
  - 用股票月度已实现波动率的共同动态做高维协方差预测与最小方差组合。月度 RV 定义为 21 个交易日日对数收益平方和的平方根，不是分钟已实现测度；对用户的 T+1 日分钟收益标准差定义并不直接等同。

## B. 波动率预测（HAR 及变体、对照基准、机制与应用）

- **建议优先看** [Structured SDEs for Realized GARCH: Continuous-Time Volatility Modelling and Component-Level Analysis](https://arxiv.org/abs/2610.17732) — Hongyu Yao, Zhengyang Chi, Junbin Gao；标签 B；[笔记](notes/2610.17732-yao-structured-sde-realized-garch.md)；[PDF](assets/2610.17732-yao-structured-sde-realized-garch.pdf)
  - 上周漏收补入。连续时间框架下把已实现测度反馈写入潜在方差，对照 GARCH、GARCH-Itô、Realized GARCH、HAR 与 HEAVY，预测次日积分方差，指标含 QLIKE。

- **建议优先看** [Climate Policy Uncertainty, Information Decay, and Sectoral Volatility in China’s Equity Market: Evidence from High-Carbon and Low-Carbon Industries](https://doi.org/10.1007/s10690-026-09658-3) — Zeting Lai, Tianxing Zhu；标签 B；[笔记](notes/apfm-2026-09658-lai-zhu-china-cpu-sectoral-vol.md)；全文未下载
  - 中国低碳指数与高碳组合的月度已实现波动率，对预期/实施两类气候政策新闻冲击的响应；TVP-VAR-SV 与局部投影的推断并不完全一致。

- [Algorithmic Market Making Can Lead to Rough Volatility Through the Order Book](https://arxiv.org/abs/2611.24028) — Sai Niranjan Ramachandran；标签 B；[笔记](notes/2611.24028-ramachandran-rough-vol-mm.md)；[PDF](assets/2611.24028-ramachandran-rough-vol-mm.pdf)
  - rough volatility 基准族的机制论文：算法做市的异步梯度更新可在订单流中产生幂律记忆并导致粗糙波动；实证是 Binance 约 7.90 亿笔订单，不是预测模型。

- [A joint framework for SPX, VIX and VXX](https://arxiv.org/abs/2611.25047) — Martino Grasselli, Andrea Stanghellini, Sara Svaluto-Ferro；标签 B（边缘）；[笔记](notes/2611.25047-grasselli-spx-vix-vxx.md)；[PDF](assets/2611.25047-grasselli-spx-vix-vxx.pdf)
  - 风险中性下由 VIX 约束反推 SPX 瞬时方差，并纳入 VXX；是隐含/方差互换校准，不是已实现测度预测。

- [Dynamic Volatility and Portfolio Risk Management: Evidence from Global Equities, Cryptocurrencies, and Commodities](https://doi.org/10.1007/s10690-026-09662-7) — Aditya Joshi；标签 B/D；[笔记](notes/apfm-2026-09662-joshi-dynamic-vol-portfolio.md)；全文未下载
  - 用 DCC-GARCH 与 GO-GARCH 做全球股票、商品与加密货币的时变联动，并比较等权、最小方差与最大分散化组合的对冲有效性。

- [Asymmetric volatility and leverage effects in selected equity indices](https://doi.org/10.1007/s44282-026-00652-8) — Kavita Vijay, Ashima Joshi, Manisha Choudhary；标签 B（边缘）；[笔记](notes/dgs-2026-00652-vijay-asymmetric-vol-leverage.md)；[PDF](assets/dgs-2026-00652-vijay-asymmetric-vol-leverage.pdf)
  - NIFTY 50、Nikkei 225、DJIA、恒生的日度 GARCH / GJR / EGARCH 不对称比较；开放获取全文已下载。

- [Risk Dynamics in the Moroccan Equity Market: Conditional Volatility, Informational Efficiency and Value at Risk of the MASI Index (2020-2026)](https://doi.org/10.66130/z66e7h31) — Rabab Hamami, Rachid Krami；标签 B（边缘）；[笔记](notes/irafem-2026-z66e7h31-hamami-masi-garch.md)；[PDF](assets/irafem-2026-z66e7h31-hamami-masi-garch.pdf)
  - 摩洛哥 MASI 日度 GARCH/GJR-GARCH 与 VaR 回测；开放获取全文已下载。与 A 股机制距离较远。

- [Interpretable Multi-Scale Attention Deep Learning for Crude Oil Price Volatility Forecasting](https://doi.org/10.3791/74201) — Guan Yang, LongXuan Li, Jin Zeng；标签 B（边缘）；[笔记](notes/jove-2026-74201-yang-oil-vol-forecast.md)；全文未下载
  - 题录显示为原油波动率的深度学习预测；本批未取得摘要或全文，信息不完整。

## C. Barra / 多因子风险模型及相关

本周没有直接的 Barra 或基本面多因子风险模型新稿。下列条目与因子动态或市场成分风险相邻，按 C 列出：

- **建议优先看** [High-Dimensional Approximate Factor Models with Score-Driven Dynamics: Estimation and Inference](https://arxiv.org/abs/2611.20030) — Matteo Barigozzi, Enzo D'Innocenzo；标签 C/B；[笔记](notes/2611.20030-barigozzi-score-driven-factor.md)；[PDF](assets/2611.20030-barigozzi-score-driven-factor.pdf)
  - 高维近似因子 + 多元 score-driven（GAS）动态，覆盖条件方差，并讨论识别约束下的估计与预测区间。

- [EWMA Principal Eigenportfolios of Equity Returns: Market Representation and Beta-Hedging Performance](https://arxiv.org/abs/2611.20363) — Andrew Kangmin Kim, Aurora Neyan Zhou；标签 C（边缘）；[笔记](notes/2611.20363-kim-zhou-ewma-eigenportfolio.md)；[PDF](assets/2611.20363-kim-zhou-ewma-eigenportfolio.pdf)
  - 在波动率标准化的 S&P 500 收益上提取 EWMA 第一主成分，比较相对 SPY/RSP 的 beta 对冲与方差削减；不是基本面风险模型。

（Ammon 与 Heinz 的论文同时属于 A/C，已在 A 节列出。）

## D. 尺度变换与下游使用（含风险监测 / 组合风控）

本周没有直接研究「波动率目标的尺度变换与实盘反变换」，也没有「集合竞价预测 T+1 是否适合交易」或「午休预测下午是否适合交易」的新稿。下列条目与把波动率接到组合或系统性风险决策相邻，按 D 列出：

- [Volatility-aware market-based indicators for weekly systemic-risk forecasting: evidence from U.S. financials](https://doi.org/10.1007/s10100-026-01054-6) — Mile Bošnjak, Mirjana Pejić Bach；标签 B/D；[笔记](notes/cejor-2026-01054-bosnjak-vol-systemic-risk.md)；全文未下载
  - 用已实现波动率、共变和 VIX 合成周度系统性风险指数，并做一周 ahead 预测；ElasticNet 总体强于更复杂模型。对象是金融稳定监测，不是交易信号。

（Joshi 的组合风险管理论文同时属于 B/D，已在 B 节列出。）

## 目录说明

笔记在 quant/notes/，已下载的 PDF 在 quant/assets/。本文件是本周索引。
