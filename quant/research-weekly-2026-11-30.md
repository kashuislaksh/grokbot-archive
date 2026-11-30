# 量化研究周报 2026-11-30

- 批次：每周量化研究扫描
- 覆盖窗口：自上次成功运行（2026-11-23 北京时间早批）以来，至 2026-11-26 的 arXiv 公布场次（Mon 23–Fri 27 列表，周五场于 11-26 20:00 ET 公布），以及 2026-11-23 至 2026-11-30 的期刊 online-first、Research Square / Zenodo 预印本，和可核验挂牌日期的 SSRN 稿。本批运行时（11-30 08:30 北京时间，对应 11-29 19:30 ET）周日场尚未公布，arxiv.org/list/q-fin/new 仍显示 Thursday, 26 November 2026。
- 扫描：arXiv 类别 q-fin.ST/RM/TR/CP/MF、stat.ME/AP、econ.EM 的 recent/pastweek HTML 与 API 提交/更新日期窗口及关键词检索（含 cs.LG/stat.ML 以及标题明确涉及金融波动率的 cs.CE）；OpenAlex 窗口检索。Crossref 本批返回 429，未能作为主检索源。SSRN 页面本批仍为 403，改用公开检索核验挂牌日期，只收入日期可核验的相关稿。
- 未完成或受限：未能稳定打开 SSRN 页面下载全文；Wiley / Elsevier 期刊全文为订阅墙；一篇 Academic Journal of Applied Sciences 论文只有公开摘要。一篇 arXiv PDF（2611.28524）约 49 页但体积约 47MB，未写入仓库资产目录，避免异常膨胀，笔记中保留 arXiv 链接。
- 本周未发现直接研究 A 股开盘/收盘集合竞价或午休预测、也未发现明确的 Barra / 基本面多因子风险模型新稿。与 A 股直接相关的有两篇：一篇用 5,571 只 A 股的日度微观结构预测市场流动性压力（含涨跌停、隔夜缺口，并以 HAR 为基准）；一篇用十四组 A 股面板讨论 Wasserstein 稳健均值–方差与持仓广度。
- 入库原则：鲸吞法，不按复现价值剔除。本周新窗口 23 篇；另补入上周窗口内已挂牌但漏收的 2 篇（Hoshisashi，局部波动率量子校准，11-20 场；Khan，经销商 gamma 与日内波动率，SSRN 11-18 挂牌，上周因 SSRN 未能核验日期未收入）。合计 25 篇。

## 建议优先看

- [Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? A Leakage-Free Walk-Forward Study of Intraday DJIA Data](https://arxiv.org/abs/2611.27616)（A/B）— 用道指 29 只成分股的 1 分钟数据预测下一日已实现协方差，并与 HAR-RV、LSTM 和静态协方差估计对照；在该样本里经济物理输入没有显著胜过 HAR-RV。
- [Forecast Value of Rough Volatility over the HAR Cascade](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7718818)（B）— 直接比较 rough 预测器与 Corsi HAR cascade；日度 range 代理上波动率显得 rough，但 RFSV 在预先注册的赛马中没有胜过 HAR。
- [Liquidity Stress Prediction Using Market Microstructure Indicators: Evidence from the Chinese Stock Market](https://doi.org/10.54097/y4fjh930)（A/D）— 5,571 只 A 股、涨跌停与隔夜缺口，用微观结构指标预测近几日市场流动性压力，并以 HAR 为基准。本批未取得全文。
- [Machine Learning and the Forecastability of Realized Variance: The Role of Realized Moments](https://doi.org/10.1111/boer.70095)（A/B）— 美国行业与州层面的月度已实现方差预测，预测变量含已实现半方差等矩。本批未取得全文。
- [Is SPY an Intraday Tripwire? Detecting Volatility Regime Shifts and Testing Their Cross-Market Reach](https://doi.org/10.5281/zenodo.24512826)（A/B）— 每 5 分钟更新的 SPY 波动率机制检测，并用下一小时波动率预测做评价；简单波动率规则并不弱。
- [Wasserstein Penalisation as an Endogenous Breadth Constraint in Penalised Mean-Variance Portfolio Selection](https://arxiv.org/abs/2611.30046)（C）— 十四组 A 股面板上，把 Wasserstein 稳健均值–方差解释为随窗口调整的持仓广度规则。
- [Nonlinear Shrinkage for Higher Moments Estimation in Large Portfolios](https://arxiv.org/abs/2611.27274)（C）— 把非线性收缩扩展到高维共峰度等偶数阶共矩，用于组合波动率与峰度风控。

## A. 已实现方差 / 已实现波动率及其估计

- **建议优先看** [Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? A Leakage-Free Walk-Forward Study of Intraday DJIA Data](https://arxiv.org/abs/2611.27616) — Gabriele Ranco；标签 A/B；[笔记](notes/2611.27616-ranco-pinc-covariance-djia.md)；[PDF](assets/2611.27616-ranco-pinc-covariance-djia.pdf)
  - 1 分钟道指成分股、下一日已实现协方差，HAR-RV 是未被显著击败的基准；须注意样本只到 2015 年、市场是美股。

- **建议优先看** [Machine Learning and the Forecastability of Realized Variance: The Role of Realized Moments](https://doi.org/10.1111/boer.70095) — Vasilios Plakandaras, Matteo Bonato, Rangan Gupta, Oğuzhan Çepni；标签 A/B；[笔记](notes/boer-2026-70095-plakandaras-rv-realized-moments.md)；全文未下载
  - 月度已实现方差，预测变量包括已实现半方差、杠杆和尾部矩；是月度截面 RV，不是分钟已实现测度。

- **建议优先看** [Is SPY an Intraday Tripwire? Detecting Volatility Regime Shifts and Testing Their Cross-Market Reach](https://doi.org/10.5281/zenodo.24512826) — Akaki Jvarsheishvili, Cagla Yildirim；标签 A/B；[笔记](notes/zenodo-2026-24512826-jvarsheishvili-spy-intraday-tripwire.md)；[PDF](assets/zenodo-2026-24512826-jvarsheishvili-spy-intraday-tripwire.pdf)
  - 5 分钟更新的已实现波动率特征用于机制检测和下一小时波动率预测，是本周少数贴近 5 分钟频率的工作。

- [Semivariance and Semivolatility in Portfolio Selection: A Unified Framework for Downside-Risk Portfolio Models](https://arxiv.org/abs/2611.32638) — Francesco Cesarone, Massimiliano Corradini, Nicolò Giunta；标签 A/C（边缘）；[笔记](notes/2611.32638-cesarone-semivariance-semivolatility.md)；[PDF](assets/2611.32638-cesarone-semivariance-semivolatility.pdf)
  - 讨论组合选择中的半方差与半波动率，不是高频已实现半方差估计，按概念相关收入。

## B. 波动率预测（HAR 及变体与对照基准）

- **建议优先看** [Forecast Value of Rough Volatility over the HAR Cascade](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7718818) — Maksim Aleksandrovich Andreev, Joseph Howden；标签 B；[笔记](notes/ssrn-2026-7718818-andreev-rough-vol-har.md)；[PDF](assets/ssrn-2026-7718818-andreev-rough-vol-har.pdf)
  - 预注册比较 RFSV 与 HAR cascade；日度 range 代理上测到 rough，但预测没有胜过 HAR。开放 PDF 来自作者站点，SSRN 页本批 403。

- [Does ESG sentiment from news and social media affect market volatility?](https://doi.org/10.1016/j.iref.2026.106094) — Ellenora Webster, Vitali Alexeev, Gerhard Hambusch, David Michayluk；标签 B；[笔记](notes/iref-2026-106094-webster-esg-sentiment-vol.md)；全文未下载
  - 在 HAR 框架中加入 ESG 情绪离散度，属于带外生信息的 HAR 变体。

- [On-Chain Determinants of Bitcoin Realized Volatility: A Structural-Break-Aware Forecasting Approach](https://doi.org/10.21203/rs.3.rs-11806418/v1) — HAN GAO, PEI SHAN FAM；标签 B；[笔记](notes/rs-2026-11806418-gao-bitcoin-rv-har.md)；[PDF](assets/rs-2026-11806418-gao-bitcoin-rv-har.pdf)
  - 以 HAR-RV 为基准，用 Garman–Klass 日度极差 RV 和滞后链上指标做比特币波动率预测；预印本。

- [Likelihood based deep learning for volatility forecasting using Vietnam stock market data](https://doi.org/10.1007/s44163-026-02837-1) — Quang Phung Duy 等；标签 B；[笔记](notes/dai-2026-02837-phung-vnindex-vol-dl.md)；[PDF](assets/dai-2026-02837-phung-vnindex-vol-dl.pdf)
  - VN-Index 日收盘波动率，LSTM/DNN 对照 ARMA–GARCH；不是分钟已实现测度。

- [Is Global Uncertainty a Predictor of Spot and Forward Petrol Volatility? Mixed-Frequency GARCH Analysis of Recent Energy Crises](https://doi.org/10.3390/jrfm19120945) — Özgür Ömer Ersin, Ojonugwa Usman；标签 B；[笔记](notes/jrfm-2026-19120945-ersin-garch-midas-petrol.md)；[PDF](assets/jrfm-2026-19120945-ersin-garch-midas-petrol.pdf)
  - 用含已实现方差的 GARCH-MIDAS 预测即期与远期 Brent 波动率，并加入月度全球不确定性。

- [Data-Driven Detection of Volatility Regimes and Sector-Level Asymmetry During Sovereign Default](https://arxiv.org/abs/2611.26967) — M. J. S. Ahamed 等；标签 B；[笔记](notes/2611.26967-ahamed-vol-regimes-sri-lanka.md)；[PDF](assets/2611.26967-ahamed-vol-regimes-sri-lanka.pdf)
  - 斯里兰卡日度股指与行业波动率机制，机制内用 Student-t EGARCH；由 cs.CE 关键词检索收入。

- [Regime-Dependent Extreme Value and Copula Forecasting of Tail Risk in Model-Priced S&P 500 Option Portfolios](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7720819) — Abhinav Tiwari, Harsh Choudhary, Naman Pahadiya, Mehul Mehta；标签 B；[笔记](notes/ssrn-2026-7720819-tiwari-regime-evt-copula.md)；全文未下载
  - 用收益与已实现波动率的 HMM 加 GJR-GARCH 过滤，做期权组合 VaR/ES 预测。SSRN 页 403，按公开摘要收录。

- [Rough log-normal stochastic volatility with quadratic drift: second-moment stability and the martingale property under positive correlation](https://arxiv.org/abs/2611.32791) — Artur Sepp, Parviz Rakhmonov；标签 B；[笔记](notes/2611.32791-sepp-rakhmonov-rough-lognormal-sv.md)；[PDF](assets/2611.32791-sepp-rakhmonov-rough-lognormal-sv.pdf)
  - rough / Volterra 对数正态 SV 的矩稳定性与 BTC/ETH 期权校准，不是预测实证。

- [Large deviations for integrated exponentials of Gaussian Volterra processes - application to variance options](https://arxiv.org/abs/2611.34567) — Antoine Jacquier, Mugad Oumgari, Dan Pirjol, Lingjiong Zhu；标签 B；[笔记](notes/2611.34567-jacquier-volterra-variance-options.md)；[PDF](assets/2611.34567-jacquier-volterra-variance-options.pdf)
  - rough volatility 模型中方差期权的短到期渐近，属于基准族的理论更新。

- [Marked INAR model and the rough Hawkes--Heston limit](https://arxiv.org/abs/2611.29565) — Xiaoyu Wang, Yingli Wang, Lingjiong Zhu；标签 B；[笔记](notes/2611.29565-wang-rough-hawkes-heston-inar.md)；[PDF](assets/2611.29565-wang-rough-hawkes-heston-inar.pdf)
  - rough Hawkes–Heston 的离散时间模拟与期权定价收敛。

- [Modeling Joint Tail Risk and Dependence for Cryptocurrencies via a Copula-Based Semiparametric Framework](https://arxiv.org/abs/2611.28524) — Cathy W. S. Chen, Takaaki Koike, Aaron E. P. Lin；标签 B（边缘）；[笔记](notes/2611.28524-chen-crypto-copula-tail-risk.md)；PDF 未入库（体积约 47MB，见笔记）
  - 加密货币联合 VaR/ES，边际使用 Rogers–Satchell / Garman–Klass，并以 DCC-GARCH 为对照。

- [Sobol and GJR-GARCH for Dominant Factors of European Option Prices in Blue-Chip Index Constituent Stocks](https://doi.org/10.18860/cauchy.v11i2.45307) — Nathania Azzah Mu’azara, Rudianto Artiono；标签 B（边缘）；[笔记](notes/cauchy-2026-45307-muazara-gjr-garch-option.md)；[PDF](assets/cauchy-2026-45307-muazara-gjr-garch-option.pdf)
  - 用 GJR-GARCH 作为期权定价的波动率输入，做参数敏感性分析。

- [A Comparative Quantitative Analysis of Euler-Maruyama and Milstein Numerical Schemes under Rough Volatility Frameworks using Fractional Brownian Motion](https://doi.org/10.5281/zenodo.24589034) — Hussain Shaikh；标签 B（边缘）；[笔记](notes/zenodo-2026-24589034-shaikh-rough-vol-schemes.md)；[PDF](assets/zenodo-2026-24589034-shaikh-rough-vol-schemes.pdf)
  - rough volatility 数值格式比较，不是预测实证。

- [Financial innovation in oil price volatility assessment: an AI-integrated fuzzy decision framework](https://doi.org/10.1186/s40854-026-00960-7) — Muhammad Qaiser Shahbaz, Hasan Dınçer, Serhat Yuksel；标签 B（边缘）；[笔记](notes/fi-2026-00960-shahbaz-oil-vol-fuzzy.md)；[PDF](assets/fi-2026-00960-shahbaz-oil-vol-fuzzy.pdf)
  - 油价波动影响因素的模糊决策排序，不是已实现波动率估计或预测模型。

- 上周漏收 [Quantum Calibration of Local-Volatility Surfaces from Sparse Option Quotes](https://arxiv.org/abs/2611.25344) — Kentaro Hoshisashi；标签 B（边缘）；[笔记](notes/2611.25344-hoshisashi-quantum-local-vol.md)；[PDF](assets/2611.25344-hoshisashi-quantum-local-vol.pdf)
  - 11-20 场已挂牌的局部波动率标定工作，补入作为隐含/局部波动率边缘条目。

- 上周漏收 [Dealer Gamma Exposure, Intraday Volatility and Liquidity in the NASDAQ-100](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7699738) — M. Adam Khan；标签 B（边缘）；[笔记](notes/ssrn-2026-7699738-khan-dealer-gamma-intraday-vol.md)；全文未下载
  - SSRN 于 11-18 挂牌，讨论经销商 gamma 与日内波动率；上周因 SSRN 未能核验日期未收入。本批仍未取得全文。

## C. Barra / 多因子风险模型及相关

- **建议优先看** [Nonlinear Shrinkage for Higher Moments Estimation in Large Portfolios](https://arxiv.org/abs/2611.27274) — Paul Ruelloux, Christian Bongiorno, Damien Challet；标签 C；[笔记](notes/2611.27274-ruelloux-nonlinear-shrinkage-higher-moments.md)；[PDF](assets/2611.27274-ruelloux-nonlinear-shrinkage-higher-moments.pdf)
  - 高维协方差与共峰度张量的非线性收缩，用于组合波动率与峰度风控；不是 Barra 基本面因子模型。

- **建议优先看** [Wasserstein Penalisation as an Endogenous Breadth Constraint in Penalised Mean-Variance Portfolio Selection](https://arxiv.org/abs/2611.30046) — Jiahao Chen；标签 C；[笔记](notes/2611.30046-chen-wasserstein-breadth-ashare.md)；[PDF](assets/2611.30046-chen-wasserstein-breadth-ashare.pdf)
  - 十四组 A 股面板；把稳健均值–方差的半径解释为有效持仓广度，而不是半径之外的独立信息。

- [Graph-Informed Deep Factor Model for Statistical Arbitrage](https://arxiv.org/abs/2611.34209) — Evelyn Zhu, Mucheng Zhu, Brendan Martin, Mihai Cucuringu；标签 C（边缘）；[笔记](notes/2611.34209-zhu-gidf-factor-stat-arb.md)；[PDF](assets/2611.34209-zhu-gidf-factor-stat-arb.pdf)
  - 日度美股深度因子模型与 FADE（因子调整动态 EWMA），用于统计套利残差，不是 Barra 风险模型。

## D. 尺度变换 / 是否适合交易

- **建议优先看** [Liquidity Stress Prediction Using Market Microstructure Indicators: Evidence from the Chinese Stock Market](https://doi.org/10.54097/y4fjh930) — Alessia Gallo；标签 A/D；[笔记](notes/ajas-2026-y4fjh930-gallo-ashare-liquidity-stress.md)；全文未下载
  - 用 A 股涨跌停、隔夜缺口和微观结构指标预测未来 1–20 日市场流动性压力，并以 HAR 为基准；不是集合竞价或午休预测，但与「近几日是否适合交易」最接近。

- [Per-Prediction Uncertainty Is Not a Regime Detector: A Detectability Bound and Two-Level Deployment for Cross-Sectional Equity Rankers](https://arxiv.org/abs/2611.27992) — Ursina Sanderink；标签 D（边缘）；[笔记](notes/2611.27992-sanderink-uncertainty-not-regime.md)；[PDF](assets/2611.27992-sanderink-uncertainty-not-regime.pdf)
  - 讨论波动率控制未能捕捉的静默机制转换后，配置者何时应弃权；不是 T 日/集合竞价预测 T+1，也不是午休预测下午。
