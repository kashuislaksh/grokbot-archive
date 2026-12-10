# Forecast Value of Rough Volatility over the HAR Cascade

- 标题：Forecast Value of Rough Volatility over the HAR Cascade
- 作者：Maksim Aleksandrovich Andreev, Joseph Howden
- 日期：SSRN 挂牌 2026-11-23（公开检索可见 Posted: November 23, 2026）；正文写预注册冻结于 2026-07-16、裁定于 2026-07-17
- 来源：SSRN 7718818；开放 PDF 来自 quarkresearch.cc
- 所属方向：B
- 建议优先看：是
- 链接：
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7718818
- https://quarkresearch.cc/papers/forecast-value-rough-volatility-har-cascade.pdf
- 数据市场与频率：SPY、S&P 500 现货指数、QQQ、IWM；主要用未平滑的逐 bar Rogers–Satchell 波动率（日度 range 代理），样本约 2005–2026，每个指数 n = 5,416。另有 SPY 更长样本（1993-01 至 2026-07，8,423 根 bar）用于平滑效应诊断。非 A 股，不是分钟已实现测度。
- 目标变量与预测期限：与 Corsi（2009）HAR cascade 对照的波动率预测；文中报告了预先指定的主比较（合并的 5 日期限）以及 21 日期限，共 9 个标的×期限单元格。
- 摘要要点：用未平滑的 Rogers–Satchell 波动率做绝对矩标度，四个指数的中位 Hurst 指数约 H ≈ 0.061（各指数 0.048–0.079），落在 Gatheral–Jaisson–Rosenbaum 的 rough 区间；平滑会明显抬高指数（例如五日滚动均值把 SPY 的指数从 0.071 抬到 0.259）。在冻结的赛马中，rough fractional stochastic volatility（RFSV）预测器在 9 个单元格中都未越过预先设定的显著性门槛；主比较（合并 5 日）相对 HAR 的 Newey–West Diebold–Mariano t = −1.06（门槛为 +3.0），21 日期限上 rough 预测器显著更差（t = −3.10）。在合成真值上，即使提供无噪声已实现波动率和真实 H，RFSV 在 H = 0.02 到 0.45 也未胜过 HAR。作者认为：日度 range 代理上波动率看起来是 rough 的，但日度分辨率下 HAR cascade 已经覆盖了 rough 核中与预测有关的信息；预先指定的复活条件是改用日内已实现波动率。
- 为何收入：本周最直接的「rough volatility 对照 HAR」预测论文，而且结论是日度 rough 预测器没有胜过 HAR。对任务 B 的基准选择很有对照价值；须注意其波动率是日度 range 代理，不是分钟 RV，作者自己也把「改用日内 RV」当作未完成的复活条件。
- 方法 / 基准 / 指标：方法：绝对矩标度估计 H；RFSV 预测器。基准：Corsi HAR cascade。指标：Diebold–Mariano（Newey–West），预先注册的显著性门槛。预注册在看结果前冻结。SSRN 页面本批返回 403，全文取自 quarkresearch.cc 开放 PDF。
- 全文：已下载开放 PDF（quarkresearch.cc；非 SSRN 原始下载页）
- 本地 PDF：[ssrn-2026-7718818-andreev-rough-vol-har.pdf](../../assets/literature/ssrn-2026-7718818-andreev-rough-vol-har.pdf)
