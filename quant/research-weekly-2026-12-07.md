# 量化研究周报 2026-12-07

- 批次：每周量化研究扫描
- 覆盖窗口：自上次成功运行（2026-11-30 北京时间早批）以来，至 2026-12-03 的 arXiv 公布场次（Mon 30 Nov–Fri 4 Dec 列表，周五场于 12-03 20:00 ET 公布），以及 2026-11-30 至 2026-12-07 的期刊 online-first。本批运行时（12-07 08:27 北京时间，对应 12-06 19:27 ET）周日场尚未公布，arxiv.org/localtime 为 Sun, 06 Dec 2026 19:28 EST，q-fin/new 仍显示 Friday, 4 December 2026。
- 扫描：arXiv 类别 q-fin 及 stat.ME/AP、econ.EM、stat.ML 的 pastweek HTML（Mon 30–Fri 4）；并用标题/主题关键词补检 cs.LG 交叉到 q-fin 的波动率稿。Crossref 窗口检索（部分请求 429，能用的查询已复核）。OpenAlex 本批共享额度耗尽（429），未能作为主检索源。SSRN 页面仍难以稳定打开，公开检索未找到可核验为窗口内新挂牌且未入库的相关稿。
- 未完成或受限：Wiley（JFM 开放获取稿）、MDPI Mathematics 三篇、ACM 会议 PDF、Springer SMA 非 OA 页本批 403 或无法打开，按摘要或标题收录并注明未取得全文。未能把 SSRN 作为独立新稿源。
- 本周未发现直接研究 A 股开盘/收盘集合竞价或午休预测、也未发现明确的 Barra / 基本面多因子风险模型新稿。与 A 股直接相关的只有一篇：用 1,868 家 A 股的季度面板讨论系统性风险冲击与公司创新能力对股价波动（日收益标准差）的调节，不是分钟已实现方差。
- 入库原则：鲸吞法，不按复现价值剔除。本周新窗口 40 篇；另有 2 篇既有预印本在本周替换场首次入库（Livieri 观测驱动滤波器 v5；Adachi 等 rough SABR FMM v2）。合计 42 篇。32 篇已写入 PDF，10 篇未取得全文。

## 建议优先看

- [Estimating the Daily Volatility of the Brazilian Stock Index from Intraday Data: Estimator Bias, Opening Jumps and Two-Scale Long Memory](https://doi.org/10.22533/at.ed.13176192630117)（A）— 用 15 分钟收益的再标定标准差构造 IBOVESPA 日度波动率，并诊断微观结构负自相关与开盘/隔夜跳跃偏差。最接近「用日内收益标准差定义日度波动率」这一构造问题；市场是巴西、频率是 15 分钟、样本止于 2009。
- [Estimation History and Retransformation in Machine-Learning Range-Variance Forecasting](https://arxiv.org/abs/2611.38494)（D/B）— 明确讨论对数尺度方差预测的反变换，并以匹配特征的 OLS 对照 XGBoost；目标是五交易日 Garman–Klass 极差方差。
- [Volatility of volatility and leverage under infinite-variation jumps: a square-root law](https://arxiv.org/abs/2612.00542)（A）— 高频观测下波动率的波动率与杠杆的极小极大速率，含无穷变差跳跃。
- [Conditional Extreme Market Risk Forecasting from Intraday Return Curves](https://arxiv.org/abs/2611.38974)（A/B）— 用完整日内收益曲线预测下一日波动与极端 VaR/ES。
- [Integrating High-Frequency Realized Measures Into ASHARV Framework for Enhanced Volatility Forecasting](https://doi.org/10.28991/hij-2026-07-04-023)（A/B）— 把 TOPIX 的已实现波动率及连续/跳跃分解接入 ASHARV，并与 Realized GARCH 文献对照。
- [Macroeconomic information and gold futures volatility forecasting across market periods: A heterogeneous autoregressive–machine learning comparison on COMEX](https://doi.org/10.21511/imfi.23(4).2026.31)（B/D）— HAR-RV 与 HAR-LSTM 等对照；并做对数方差的 Jensen 反变换。宏观变量没有增量预测价值。
- [Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting](https://arxiv.org/abs/2612.05357)（B）— 神经受控 SDE 做金融波动率预测，扩散机制受连续时间 GARCH 极限启发。
- [VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting](https://arxiv.org/abs/2612.03947)（B）— 符号因子发现接入局部 OU 随机波动率预测。
- [Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors](https://arxiv.org/abs/2612.04096)（C）— 500 只股票的 5 分钟收益、23 个市场中性风险因子，用因子波动率驱动相关矩阵扩散。
- [Textual Regression for Realized Volatility: A Model for Long-Term Forecasting](https://doi.org/10.1002/fut.70157)（A/B）— 农产品期货已实现波动率的文本回归，1 个月期限上优于自回归基准，1 日期限上基准更好。本批未取得全文。
- [Treasury Term-Spread Information in VIX-Based Realized Variance Forecasting](https://doi.org/10.54254/2754-1169/2026.ab39537)（A/B）— 用 VIX 与期限利差预测未来 22 日 SPY 已实现方差，并以 HAR 等为对照。
- [Two Faces of Financial Chaos](https://arxiv.org/abs/2611.41833)（A）— 把成对收益的已实现分歧（FCIX）分解为隐含方差、已实现–隐含楔子和协动等项，并与 VIX 比较。

## A. 已实现方差 / 已实现波动率及其估计

- **建议优先看** [Estimating the Daily Volatility of the Brazilian Stock Index from Intraday Data: Estimator Bias, Opening Jumps and Two-Scale Long Memory](https://doi.org/10.22533/at.ed.13176192630117) — Ricardo Vela de Britto Pereira, Yuri de Macedo Lira, Martins Fideles dos Santos Neto；标签 A；[笔记](notes/atena-2026-30117-pereira-bovespa-daily-vol.md)；[PDF](assets/atena-2026-30117-pereira-bovespa-daily-vol.pdf)
  - 15 分钟收益标准差、开盘跳跃与隔夜信息、微观结构偏差；IBOVESPA 1998–2009。

- **建议优先看** [Volatility of volatility and leverage under infinite-variation jumps: a square-root law](https://arxiv.org/abs/2612.00542) — Yi Liu；标签 A；[笔记](notes/2612.00542-liu-vov-leverage-jumps.md)；[PDF](assets/2612.00542-liu-vov-leverage-jumps.pdf)
  - 高频理论：跳跃存在时波动率的波动率与杠杆的极小极大速率。

- **建议优先看** [Conditional Extreme Market Risk Forecasting from Intraday Return Curves](https://arxiv.org/abs/2611.38974) — Mohamed Chaouch, Amina Angelika Bouchentouf；标签 A/B；[笔记](notes/2611.38974-chaouch-intraday-return-curves.md)；[PDF](assets/2611.38974-chaouch-intraday-return-curves.pdf)
  - 用日内收益曲线预测下一日波动与极端 VaR/ES。

- **建议优先看** [Integrating High-Frequency Realized Measures Into ASHARV Framework for Enhanced Volatility Forecasting](https://doi.org/10.28991/hij-2026-07-04-023) — Didit B. Nugroho 等；标签 A/B；[笔记](notes/hij-2026-023-nugroho-asharv.md)；[PDF](assets/hij-2026-023-nugroho-asharv.pdf)
  - TOPIX 2004–2011；RV 及连续/跳跃分解进入 ASHARV；跳跃分解的预测增益只是边际的。

- **建议优先看** [Textual Regression for Realized Volatility: A Model for Long-Term Forecasting](https://doi.org/10.1002/fut.70157) — Navid Parvini, Hirbod Assa；标签 A/B；[笔记](notes/fut-2026-70157-parvini-textual-rv.md)；全文未下载
  - 农产品期货已实现波动率；1 个月期限文本模型更好，1 日基准更好。

- **建议优先看** [Treasury Term-Spread Information in VIX-Based Realized Variance Forecasting](https://doi.org/10.54254/2754-1169/2026.ab39537) — Zixuan Hong；标签 A/B；[笔记](notes/aemps-2026-39537-hong-vix-rv.md)；[PDF](assets/aemps-2026-39537-hong-vix-rv.pdf)
  - 未来 22 日 SPY 已实现方差；期限利差的增量并不稳定优于 HAR 等基准。

- **建议优先看** [Two Faces of Financial Chaos](https://arxiv.org/abs/2611.41833) — Masoud Ataei, Shengyuan Chen, Zijiang Yang, Sepideh Forouzi；标签 A；[笔记](notes/2611.41833-ataei-fcix-chaos.md)；[PDF](assets/2611.41833-ataei-fcix-chaos.pdf)
  - 美股 1,000 只股票 1990–2025；已实现分歧对 VIX 的会计分解。

- [Stability-based rank selection and robust sparse dynamics for heavy-tailed multivariate forward realized-variance paths](https://doi.org/10.1007/s10260-026-00893-6) — Çağlar Sözen, Mervenur Sözen；标签 A/B；[笔记](notes/sma-2026-00893-sozen-forward-rv.md)；全文未下载
  - 标题针对多元前瞻已实现方差路径；本批未取得摘要或全文，按标题收入。

- [Intraday Correlation Forecasting](https://doi.org/10.1145/3858919.3858942) — Yishan Xu；标签 A/B/C（边缘）；[笔记](notes/acm-2026-3858942-xu-intraday-corr.md)；全文未下载
  - 公开介绍称以 HAR 为对照预测日内相关曲线；本批未核验全文。

- [Earnings Price Discovery Outside Regular Hours: Evidence from S&P 1500 Releases, 2016-2026](https://arxiv.org/abs/2611.39750) — Philipp D. Dubach；标签 A/D（边缘）；[笔记](notes/2611.39750-dubach-earnings-outside-hours.md)；[PDF](assets/2611.39750-dubach-earnings-outside-hours.pdf)
  - 美股盘后财报价格发现份额，与隔夜/开盘信息有概念关联，不是波动率估计。

## B. 波动率预测（HAR 及变体与对照基准）

- **建议优先看** [Macroeconomic information and gold futures volatility forecasting across market periods: A heterogeneous autoregressive–machine learning comparison on COMEX](https://doi.org/10.21511/imfi.23(4).2026.31) — Prapassorn Wareesri, Subunn Ieamvijarn；标签 B/D；[笔记](notes/imfi-2026-31-wareesri-har-gold.md)；[PDF](assets/imfi-2026-31-wareesri-har-gold.pdf)
  - HAR-LSTM 点预测优于 HAR-RV；HAR-X 宏观变量无增益；含 Jensen 反变换。COMEX 黄金期货。

- **建议优先看** [Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting](https://arxiv.org/abs/2612.05357) — Sayan Dhan, Aryan Bhambu, Selvaraju Natarajan；标签 B；[笔记](notes/2612.05357-dhan-rec-sde-vol.md)；[PDF](assets/2612.05357-dhan-rec-sde-vol.pdf)
  - 神经受控 SDE 波动率预测；摘要未写清市场与是否使用已实现测度。

- **建议优先看** [VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting](https://arxiv.org/abs/2612.03947) — Sayan Dhan, Selvaraju Natarajan；标签 B；[笔记](notes/2612.03947-dhan-volsdefactor.md)；[PDF](assets/2612.03947-dhan-volsdefactor.pdf)
  - 符号因子 + 局部 OU 随机波动率预测。

- [Modeling and Forecasting Financial Tail Risk with Scale-Mixture Skew-t Innovations](https://arxiv.org/abs/2612.02999) — Cathy W. S. Chen, Edward M. H. Lin, Yasuhiro Omori；标签 B；[笔记](notes/2612.02999-chen-skewt-tail-risk.md)；[PDF](assets/2612.02999-chen-skewt-tail-risk.pdf)
  - 尺度混合 skew-t + EGARCH，联合预测 VaR/ES。

- [Mean-Reverting Stochastic Volatility Models for the IBOVESPA: Stationary Distributions, Power-Law Tails and an Additive–Multiplicative Noise Model](https://doi.org/10.22533/at.ed.13176192630119) — Ricardo Vela de Britto Pereira, Yuri de Macedo Lira, Martins Fideles dos Santos Neto；标签 B；[笔记](notes/atena-2026-30119-pereira-ibovespa-sv.md)；[PDF](assets/atena-2026-30119-pereira-ibovespa-sv.pdf)
  - 用同一 15 分钟日度波动率序列对照 Heston 等均值回复模型的平稳分布与尾部。

- [Regime-informed hybrid statistical-learning models for exchange-rate volatility forecasting](https://doi.org/10.3389/frai.2026.1983254) — Olumide Sunday Adesina, Lawrence Ogechukwu Obokoh；标签 B；[笔记](notes/frai-2026-1983254-adesina-fx-vol.md)；[PDF](assets/frai-2026-1983254-adesina-fx-vol.pdf)
  - 南非兰特汇率；GARCH 族与 LSTM 混合并未一致优于基准。

- [A Regime-Adaptive Fractional-Order Neural Stochastic State-Space Model: A Financial Volatility Forecasting Framework Integrating Long-Term Memory, Market State Switching, and Nonlinear Learning](https://doi.org/10.3390/math14234409) — Yan Geng, Runchi Zhang；标签 B；[笔记](notes/math-2026-14234409-geng-regime-neural-vol.md)；全文未下载
  - 机制适应分数阶神经状态空间；公开介绍称 12 个资产上平均 RMSE/QLIKE 第一。本批 MDPI 403。

- [Quasi-Maximum Exponential Likelihood Estimation for Volatility-Proxy Threshold GARCH Models with an Estimated Constant](https://doi.org/10.3390/math14234415) — Chunliang Deng, Xingfa Zhang, Xingle Lin, Huipeng Deng；标签 B；[笔记](notes/math-2026-14234415-deng-proxy-tgarch.md)；全文未下载
  - 波动率代理门限 GARCH 的估计理论。

- [Pathwise Nonuniqueness in the Rough Heston Model](https://arxiv.org/abs/2612.02277) — Eyal Neuman；标签 B；[笔记](notes/2612.02277-neuman-rough-heston-nonuniqueness.md)；[PDF](assets/2612.02277-neuman-rough-heston-nonuniqueness.pdf)
  - rough Heston 方差方程的路径不唯一性。

- [Pathwise Non-Uniqueness of the Rough CIR and the Rough Heston Model](https://arxiv.org/abs/2612.01310) — Florian Huber；标签 B；[笔记](notes/2612.01310-huber-rough-cir-heston-nonuniqueness.md)；[PDF](assets/2612.01310-huber-rough-cir-heston-nonuniqueness.pdf)
  - 同主题的另一证明路径，不作为重复剔除。

- 本周替换场首次入库 [Proper-Score Observation-Driven Filters: Tracking Efficiency, Estimation, and Continuous-Time Limits](https://arxiv.org/abs/2608.02828) — Giulia Livieri, Gianluca Palmari；标签 B；[笔记](notes/2608.02828-livieri-observation-driven-filters.md)；[PDF](assets/2608.02828-livieri-observation-driven-filters.pdf)
  - 观测驱动/评分驱动滤波器（GAS 家族）的理论与连续时间极限；v5 于本周替换场出现。

- 本周替换场首次入库 [Rough SABR Forward Market Model](https://arxiv.org/abs/2509.25975) — Reo Adachi, Masaaki Fukasawa 等；标签 B（边缘）；[笔记](notes/2509.25975-adachi-rough-sabr-fmm.md)；[PDF](assets/2509.25975-adachi-rough-sabr-fmm.pdf)
  - 把 rough 波动率引入远期市场模型，USD SOFR 互换期权校准。

- [An Explicit Distributional Representation for the SABR Model via Explosive Diffusions](https://arxiv.org/abs/2611.40813) — Michał Barski, Bartłomiej Polaczyk, Maciej Wiśniewolski；标签 B（边缘）；[笔记](notes/2611.40813-barski-sabr-distribution.md)；[PDF](assets/2611.40813-barski-sabr-distribution.pdf)
  - SABR 分布的显式表示，定价理论而非预测实证。

- [Modelling Conditional Returns and Volatility of the MASI Index: An Empirical Analysis Using ARCH and GARCH Models](https://doi.org/10.71420/ijref.v3i11-2.450) — Mohammed Haichar, Hakim Bouhout；标签 B（边缘）；[笔记](notes/ijref-2026-450-haichar-masi-garch.md)；[PDF](assets/ijref-2026-450-haichar-masi-garch.pdf)
  - 摩洛哥 MASI 日度 ARCH/GARCH(1,1)；与上周 Hamami 一文不同。

- [Long Memory and Forecasting Naira/US Dollar Exchange Rate Volatility: An ARFIMA–GARCH and ARFIMA–FIGARCH Comparison](https://doi.org/10.33003/fjs-2026-1023-6652) — Abdullahi Muhammad Rashad, Razaq Bayo Afolayan；标签 B（边缘）；[笔记](notes/fjs-2026-6652-rashad-naira-figarch.md)；[PDF](assets/fjs-2026-6652-rashad-naira-figarch.pdf)
  - 官方奈拉汇率；样本外 FIGARCH 并不显著优于 GARCH，长记忆可能与机制转换纠缠。

- [Forecasting Semiconductor Equity Returns and Volatility Across Market States and AI Related Periods](https://doi.org/10.54254/2754-1169/2026.ab39514) — Chenjun Liu；标签 B（边缘）；[笔记](notes/aemps-2026-39514-liu-sox-vol.md)；[PDF](assets/aemps-2026-39514-liu-sox-vol.pdf)
  - SOX 日度；GARCH/GJR 预测累积平方收益。

- [Technological Innovation and Stock Price Volatility under Systemic Risk Shocks: Evidence from Chinese Listed Companies](https://doi.org/10.54097/hxerej95) — Jie Tan；标签 B（边缘）；[笔记](notes/ijwer-2026-hxerej95-tan-ashare-vol.md)；[PDF](assets/ijwer-2026-hxerej95-tan-ashare-vol.pdf)
  - 本周唯一直接用 A 股的论文：公司日收益标准差对系统性冲击的反应，不是分钟 RV。

- [Liquidation activity and implied volatility in bitcoin and ether options](https://doi.org/10.54254/3049-5768/2026.39767) — Shuai Zhao, Sibo Yan；标签 B（边缘）；[笔记](notes/jfba-2026-39767-zhao-btc-iv.md)；[PDF](assets/jfba-2026-39767-zhao-btc-iv.pdf)
  - Deribit 小时隐含波动率与强平活动。

- [A Logarithmic Power Topp–Leone Generator for Loss Distributions: Tail Asymptotic, Characterizations and GARCH-Based Risk Forecasting](https://doi.org/10.3390/math14234467) — Mohamed Ibrahim 等；标签 B（边缘）；[笔记](notes/math-2026-14234467-ibrahim-toppleone-garch.md)；全文未下载
  - GARCH 过滤后的损失分布与 VaR；本批 MDPI 403。

- [Flash crash early warning in the silver spot market: a GARCH-EVT-ML framework with SHAP interpretability](https://doi.org/10.1080/13504851.2026.2774388) — Yong-Zheng Qi；标签 B（边缘）；[笔记](notes/ael-2026-2774388-qi-silver-flashcrash.md)；全文未下载
  - 白银现货闪崩预警；按标题收入。

- [Efficient Bayesian computation for Gaussian-Student-t mixture GARCH models using orthogonal reparameterization](https://doi.org/10.1080/00949655.2026.2762895) — Sayani Dey；标签 B（边缘）；[笔记](notes/jscs-2026-2762895-dey-mixture-garch.md)；全文未下载
  - 混合 GARCH 的贝叶斯计算。

- [Assessing Time-Varying Systemic Risk in Thailand’s Sectoral Portfolios: A Comparison of GARCH and Kalman Filter Approaches](https://doi.org/10.47836/ijeam.20.3.03) — Supachok Thakolsri；标签 B/C（边缘）；[笔记](notes/ijeam-2026-03-thakolsri-systemic-garch.md)；全文未下载
  - 泰国行业组合系统性风险：GARCH 与卡尔曼滤波。

## C. Barra / 多因子风险模型及相关

- **建议优先看** [Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors](https://arxiv.org/abs/2612.04096) — Sebastien Valeyre；标签 C；[笔记](notes/2612.04096-valeyre-corr-factor-vol.md)；[PDF](assets/2612.04096-valeyre-corr-factor-vol.pdf)
  - 5 分钟收益、23 个市场中性风险因子；因子波动率驱动相关矩阵扩散。不是基本面 Barra 模型。

- [Factor loadings are linear in the rank](https://arxiv.org/abs/2612.04009) — Sebastien Valeyre；标签 C；[笔记](notes/2612.04009-valeyre-factor-loadings-rank.md)；[PDF](assets/2612.04009-valeyre-factor-loadings-rank.pdf)
  - 大型美股上特征因子载荷对排序呈线性的经验律。

- [Uniform Estimation of Portfolio Fourth Moments in a Basis of Sign Symmetry](https://arxiv.org/abs/2612.01061) — Xiaoyu Li, Zhizhou Sha, Shuozhe Li；标签 C；[笔记](notes/2612.01061-li-portfolio-fourth-moments.md)；[PDF](assets/2612.01061-li-portfolio-fourth-moments.pdf)
  - 高维组合四阶矩的一致估计，用于波动率与峰度风控。

- [When Does Learning Improve Correlation Mixtures for Value-at-Risk and Expected Shortfall?](https://arxiv.org/abs/2611.39301) — Yifan He, Svetlozar T. Rachev；标签 C/B；[笔记](notes/2611.39301-he-rachev-corr-mixtures.md)；[PDF](assets/2611.39301-he-rachev-corr-mixtures.pdf)
  - 学习两个相关估计的混合权重，相对等权混合的增量在统计上不明确。

- [The Hidden Structure of the Factor Zoo: When Asset Pricing Meets Kolmogorov-Arnold](https://arxiv.org/abs/2611.41373) — Peng Liu, Mengyu Wang, Youyou Xu, Hong Zhang；标签 C（边缘）；[笔记](notes/2611.41373-liu-kapm-factor-zoo.md)；[PDF](assets/2611.41373-liu-kapm-factor-zoo.pdf)
  - 用 KAN 把特征聚合成定价因子，不是风险模型协方差估计。

## D. 尺度变换 / 是否适合交易

- **建议优先看** [Estimation History and Retransformation in Machine-Learning Range-Variance Forecasting](https://arxiv.org/abs/2611.38494) — Nicholas Appiah, A. Alexandre Trindade, Svetlozar T. Rachev；标签 D/B；[笔记](notes/2611.38494-appiah-retransformation-range-var.md)；[PDF](assets/2611.38494-appiah-retransformation-range-var.pdf)
  - 对数尺度到方差尺度的操作反变换，以及估计窗长度与方法比较；五交易日 Garman–Klass 极差方差。

- [From Forecast Error to Trading Outcomes: A Chronological Decision-Layer Evaluation of Frozen Models in Hourly Bitcoin](https://arxiv.org/abs/2612.03609) — Jan Wołyniak, Robert Ślepaczuk；标签 D；[笔记](notes/2612.03609-wolyniak-forecast-to-trading.md)；[PDF](assets/2612.03609-wolyniak-forecast-to-trading.pdf)
  - 把冻结预测接入带弃权的决策层；小时比特币，计入成本后全部亏损。不是 A 股 T+1 或午休预测。

- [FinRegimeBench: Evaluation Protocols Change Conclusions in Self-Supervised Market Regime Identification](https://arxiv.org/abs/2611.39172) — Weijia Han, Lisha Qu；标签 D/B；[笔记](notes/2611.39172-han-finregimebench.md)；[PDF](assets/2611.39172-han-finregimebench.pdf)
  - 机制识别基准，并表明评价协议会改变结论。

- [Anchored Identification of Market Regimes for Dynamic Asset Allocation](https://arxiv.org/abs/2611.41189) — Antoine Allain, Florian Kogelbauer；标签 D（边缘）；[笔记](notes/2611.41189-allain-anchored-regimes.md)；[PDF](assets/2611.41189-allain-anchored-regimes.pdf)
  - 用锚定历史月保持机制的经济含义，服务动态配置。

- [Five-Year Cross-Market Equity Dynamics, Tail Risk, and Volatility-Calibrated Return Forecasting](https://doi.org/10.2991/978-94-6239-853-5_23) — Xinhan Chen；标签 D/B（边缘）；[笔记](notes/icpdi-2026-853-23-chen-vol-calibrated.md)；全文未下载
  - 按标题收入；本批未核验「波动率校准」是否属于尺度变换。
