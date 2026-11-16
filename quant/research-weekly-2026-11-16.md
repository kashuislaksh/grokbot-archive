# 量化研究周报 2026-11-16

- 批次：每周量化研究扫描（首次运行）
- 覆盖窗口：约 2026-11-06 至 2026-11-16（北京时间）。因是首次运行，按 8–10 天回溯；另收入 11-05 窗口边缘且与任务高度相关的条目。
- 扫描：arXiv 类别 q-fin.ST/RM/TR/CP/MF、stat.ME/AP、econ.EM 的新稿与 pastweek 列表核对；关键词检索（含 cs.LG/stat.ML 中标题明确涉及金融波动率者）；Crossref 与 ICAIF 2026 会议论文集（2026-11-13 上线）；Journal of Financial Econometrics 等期刊 online-first。周一（11-16）的 arXiv 新挂牌要到当天 20:00 ET 才公布，本批未纳入。
- 未完成或受限：SSRN 页面返回 403/Cloudflare，无法核验本周新挂牌日期，因此没有把检索到但日期未核验的 SSRN 稿计入入库。部分 ICAIF、OUP、MDPI 全文 PDF 下载被拦截，这些条目按公开摘要收录并在笔记中标明「未取得全文」。
- 本周未发现直接研究 A 股开盘/收盘集合竞价或午休预测、也未发现明确的 Barra / 基本面多因子风险模型更新。
- 入库原则：鲸吞法，不按复现价值剔除。共 22 篇。

## 建议优先看

- [Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting](https://arxiv.org/abs/2611.07287)（A/B）— 直接针对「先把分钟数据聚合成日度已实现测度、再做波动率预测」这一管道，把聚合权重做成可学习、且能还原经典 RV 的特例；对照包含 HAR，指标含 QLIKE。是本周与任务 A/B 最贴近的一篇。
- [Parsimonious and Flexible Parameterizations for Realized Covariance Matrix Models](https://arxiv.org/abs/2611.15619)（A/C）— 已实现协方差是日度已实现方差在多资产上的直接延伸，也与因子/残差风险、协方差预测相关；提出在参数个数受控的前提下让各方差与协方差有时变系数。
- [Multifractal Volatility Models: Beyond the Binary Case](https://doi.org/10.1093/jjfinec/nbag030)（B）— 正式发表的 RV 预测论文，对照明确包括 log-HAR、ARFIMA、RV-MSM，补充材料还对到 Realized EGARCH 与 Realized HAR-GARCH。与任务 B 的 HAR 及基准清单直接对应。
- [HAR-CEV: Probabilistic Volatility Forecasting with Adaptive Mean Reversion under Distribution Shift](https://doi.org/10.1145/3858063.3858770)（B）— 把 HAR 的日/周/月成分做成带自适应均衡与均值回复的概率预测器，并公开代码，是本周最直接的 HAR 变体之一。
- [Regime-Gated Residual Mixture-of-Experts for Cross-Sectional Volatility Forecasting](https://arxiv.org/abs/2608.12251)（B）— 本周正式发表的截面 RV 预测工作，机制信息只用于专家路由而非直接进预测器；有美股与日本样本，方法对多资产波动率预测有对照价值。

## A. 已实现方差 / 已实现波动率及其估计

- **建议优先看** [Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting](https://arxiv.org/abs/2611.07287) — Brian Sing Fan Chan, Jennifer So Kuen Chan；标签 A/B；[笔记](notes/2611.07287-neural-realized-measures.md)；[PDF](assets/2611.07287-neural-realized-measures.pdf)
  - 直接针对「先把分钟数据聚合成日度已实现测度、再做波动率预测」这一管道，把聚合权重做成可学习、且能还原经典 RV 的特例；对照包含 HAR，指标含 QLIKE。是本周与任务 A/B 最贴近的一篇。

- **建议优先看** [Parsimonious and Flexible Parameterizations for Realized Covariance Matrix Models](https://arxiv.org/abs/2611.15619) — Edoardo Otranto；标签 A/C；[笔记](notes/2611.15619-otranto-realized-covariance.md)；[PDF](assets/2611.15619-otranto-realized-covariance.pdf)
  - 已实现协方差是日度已实现方差在多资产上的直接延伸，也与因子/残差风险、协方差预测相关；提出在参数个数受控的前提下让各方差与协方差有时变系数。

- [Bounded GARCH Processes](https://arxiv.org/abs/2611.08158) — Wagner Barreto-Souza；标签 A/B；[笔记](notes/2611.08158-bounded-garch.md)；[PDF](assets/2611.08158-bounded-garch.pdf)
  - 已实现相关是有界已实现测度；文章讨论对有界波动率类序列直接套用普通 GARCH 或做非线性变换的问题，与尺度变换/支持约束有关。

## B. 波动率预测（HAR 及变体、对照基准、会议论文）

- **建议优先看** [Multifractal Volatility Models: Beyond the Binary Case](https://doi.org/10.1093/jjfinec/nbag030) — Maciej Augustyniak, Arnaud Dufays, Kassimou Abdoul Haki Maoude；标签 B；[笔记](notes/jfec-2026-nbag030-mdsv.md)；全文未下载
  - 正式发表的 RV 预测论文，对照明确包括 log-HAR、ARFIMA、RV-MSM，补充材料还对到 Realized EGARCH 与 Realized HAR-GARCH。与任务 B 的 HAR 及基准清单直接对应。

- **建议优先看** [HAR-CEV: Probabilistic Volatility Forecasting with Adaptive Mean Reversion under Distribution Shift](https://doi.org/10.1145/3858063.3858770) — Yosep Na, Namhyoung Kim, Joon Ho Jun, Jae Wook Song；标签 B；[笔记](notes/icaif-2026-har-cev.md)；全文未下载
  - 把 HAR 的日/周/月成分做成带自适应均衡与均值回复的概率预测器，并公开代码，是本周最直接的 HAR 变体之一。

- [Amplitude Beyond Level: Event-Type News Persistence in Volatility Forecasting](https://doi.org/10.1145/3858063.3858866) — Bo Guo；标签 B；[笔记](notes/icaif-2026-amplitude-news-vol.md)；全文未下载
  - 在 HAR-X 中加入按事件类型缩放的新闻持续性，并用 QLIKE 评估，属于带外生信息的 HAR 变体。

- **建议优先看** [Regime-Gated Residual Mixture-of-Experts for Cross-Sectional Volatility Forecasting](https://arxiv.org/abs/2608.12251) — Junyi Ye, Gargi Vijay Borde；标签 B；[笔记](notes/2608.12251-regime-gated-moe-vol.md)；[PDF](assets/2608.12251-regime-gated-moe-vol.pdf)
  - 本周正式发表的截面 RV 预测工作，机制信息只用于专家路由而非直接进预测器；有美股与日本样本，方法对多资产波动率预测有对照价值。

- [Beyond Gaussian Forecasts: OFI-Conditioned Predictive Distributions for High-Frequency Returns and Volatility](https://doi.org/10.1145/3858063.3858895) — Hamidreza Bandealinaeini, Mohammad Sharifkhani, Erfan Salavati；标签 B；[笔记](notes/icaif-2026-ofi-hf-vol.md)；全文未下载
  - 虽是亚分钟（20 秒 RV）而非 1/5 分钟，但是用订单流不平衡（OFI）做高频波动率分布预测，并系统比较六类模型，对高频波动率预测有方法对照价值。

- [More Mentions, Less Information? Diagnosing Identity and Alignment in Reddit Embeddings for Volatility Forecasting](https://arxiv.org/abs/2610.25468) — Zhiyu Zheng；标签 B；[笔记](notes/2610.25468-reddit-embeddings-vol.md)；[PDF](assets/2610.25468-reddit-embeddings-vol.pdf)
  - 把另类文本特征嵌在 HAR 基准上做诊断，提醒「看起来能预测波动率」的文本模型可能只是在抓公司身份或历史波动，而不是日度新闻内容。

- [Prediction Inference for Hybrid Models on Realized Volatility Forecasting](https://arxiv.org/abs/2611.13212) — Kyle Parrella, Kejin Wu；标签 B；[笔记](notes/2611.13212-parrella-wu-rv-hybrid.md)；[PDF](assets/2611.13212-parrella-wu-rv-hybrid.pdf)
  - 标题与波动率预测相关，且做了混合模型的预测区间；按鲸吞法收入，但必须标明其 RV 定义是日收益窗口标准差，全文未见 HAR / QLIKE / 分钟已实现测度。

- [Polynomial-Preserving Processes and Volatility Modelling in Discrete Time](https://arxiv.org/abs/2611.10928) — Maciej Augustyniak, Alexandru Badescu, Zekun Zhang；标签 B；[笔记](notes/2611.10928-polynomial-preserving-volatility.md)；[PDF](assets/2611.10928-polynomial-preserving-volatility.pdf)
  - 离散时间随机波动率与矩的可处理框架，嵌套常用设定，并给出与连续时间多项式扩散的极限联系；对波动率建模有方法价值，但主战场是期权定价而非 HAR-RV。

- [Adjoint Kernel Sensitivity of the Rough Heston Characteristic Exponent](https://arxiv.org/abs/2611.11652) — Carlos Escudero, Francisco J. Luguera-Parúas, Miguel Sama；标签 B；[笔记](notes/2611.11652-rough-heston-adjoint.md)；[PDF](assets/2611.11652-rough-heston-adjoint.pdf)
  - rough volatility 是任务 B 列出的对照基准族；本文是核近似与灵敏度的方法论文，不是预测实证。

- [Gatheral's Conjecture: General sufficient conditions for refutation](https://arxiv.org/abs/2611.15391) — Elisa Alòs, Òscar Burés, Vladimir Lucic；标签 B；[笔记](notes/2611.15391-gatheral-conjecture-rough-vol.md)；[PDF](assets/2611.15391-gatheral-conjecture-rough-vol.pdf)
  - 与 rough volatility 理论直接相关，收入作为基准族的理论更新。

- [GPU-accelerated Regularized Vector Multiplicative Error Models for Positive-valued Financial Time Series](https://arxiv.org/abs/2610.08443) — Rohan Hemant Chhatre, Chiranjit Dutta, Nalini Ravishanker, Sumanta Basu；标签 B；[笔记](notes/2610.08443-log-vmem-regularized.md)；[PDF](assets/2610.08443-log-vmem-regularized.pdf)
  - MEM 是任务 B 列出的对照基准。本周出现 GPU 加速的正则化估计修订版，按鲸吞法作为版本更新收入。

- [Fine-Tuning an Order-Flow Foundation Model for Sub-Second Forecasting](https://arxiv.org/abs/2611.14117) — Fedor Shabashev；标签 B；[笔记](notes/2611.14117-shabashev-orderflow-rv.md)；[PDF](assets/2611.14117-shabashev-orderflow-rv.pdf)
  - 直接微调模型去预测已实现波动率，但频率和市场都远离 A 股 1/5 分钟或日度任务；按鲸吞法作为边缘条目收入。

- [Extreme Volatility in Emerging Markets: Structural Breaks, Exponential Tails, and the Limits of Forecasting Models](https://doi.org/10.3390/math14214086) — Chencheng Hou, George Obaido, Ebenezer Esenogho, Cameron Modisane；标签 B；[笔记](notes/math-2026-14214086-extreme-volatility-em.md)；全文未下载
  - 讨论极端波动下预测模型的限度，并比较 GARCH 与神经网络，对新兴市场日度波动率预测有对照价值。

- [An Application of Invariant Operator Learning to Implied Volatility Forecasting](https://doi.org/10.1145/3858063.3858871) — Jongho Park, Youngju Ahn, Bong-Gyu Jang；标签 B；[笔记](notes/icaif-2026-operator-learning-iv.md)；全文未下载
  - 波动率预测相关，但对象是期权隐含曲面而非已实现测度；按边缘条目收入。

- [Latent Flow Matching for Arbitrage-Aware Implied Volatility Surface Generation](https://arxiv.org/abs/2608.00616) — Dusica Bajalica, Oscar Brooks, Imen Ben Tahar, Yating Liu；标签 B；[笔记](notes/2608.00616-latent-flow-matching-iv.md)；[PDF](assets/2608.00616-latent-flow-matching-iv.pdf)
  - 本周会议正式发表的隐含波动率工作，但任务是生成而非已实现波动率预测；边缘收入并加标签。

- [The End-of-Day Reversal After 2019: A Pre-Registered Test on S&P 500 Stocks Excluding Heavily Traded Names](https://arxiv.org/abs/2611.09286) — Alex Vidovich, Zivana Zerjal；标签 B（边缘）；[笔记](notes/2611.09286-end-of-day-reversal.md)；[PDF](assets/2611.09286-end-of-day-reversal.pdf)
  - 与收盘集合竞价微观结构有关，按「竞价相关微观结构优先、漏收不如多收」作为边缘条目收入；它预测的是收益反转，不是波动率。作者明确不提出交易策略、也不做成本后主张。

## C. Barra / 多因子风险模型及相关

本周没有直接的 Barra 或基本面多因子风险模型新稿。下列条目与风险估计可靠性相邻，按 C 列出：

- [Predicting Decision-Time Reliability of Equity Market Risk under Delayed Inputs and Non-Stationary Conditions](https://doi.org/10.1145/3858063.3858675) — Medha Kumar；标签 C/D；[笔记](notes/icaif-2026-equity-market-risk-reliability.md)；全文未下载
  - 把波动率/风险估计接到「此刻是否还能信、要不要降敞口」的决策，接近下游「是否适合交易」；也涉及风险模型在延迟输入下的可靠性，但不是 Barra 因子协方差本身。

## D. 尺度变换与下游使用（含「是否适合交易」邻近问题）

- [Box-Cox Transformations of Correlation Matrices](https://arxiv.org/abs/2611.09790) — Ilya Archakov, Peter Reinhard Hansen；标签 D；[笔记](notes/2611.09790-boxcox-correlation-matrices.md)；[PDF](assets/2611.09790-boxcox-correlation-matrices.pdf)
  - 用户关心波动率/方差目标的尺度变换与反变换。本文把 Box-Cox 用到相关矩阵，并讨论无约束参数化与条件数，对协方差/相关进入风控模型时的变换有方法参考。

- [Magnitude, Not Shape: Volatility Beats Downside- and Tail-Risk Metrics at Forecasting Drawdown](https://doi.org/10.1145/3858063.3858802) — Meghanadh Pulivarthi, Hareen Venigalla；标签 D；[笔记](notes/icaif-2026-magnitude-not-shape-drawdown.md)；全文未下载
  - 直接比较「波动率本身」与更复杂的下行/尾部指标在预测回撤上的差异，和下游是否用波动率做可交易性/风险判断有关。

## 目录说明

笔记在 `quant/notes/`，已下载的 PDF 在 `quant/assets/`。本文件是本周索引。
