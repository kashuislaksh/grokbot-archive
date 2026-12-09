# Latent Flow Matching for Arbitrage-Aware Implied Volatility Surface Generation

- 标题：Latent Flow Matching for Arbitrage-Aware Implied Volatility Surface Generation
- 作者：Dusica Bajalica, Oscar Brooks, Imen Ben Tahar, Yating Liu
- 日期：预印本 2026-08-01（arXiv 2608.00616，后续有修订）；ICAIF 2026 论文集 2026-11-13
- 来源：arXiv 2608.00616；ICAIF 2026 DOI: 10.1145/3858063.3858741（CC BY 4.0）
- 所属方向：B
- 链接：
- https://arxiv.org/abs/2608.00616
- https://arxiv.org/pdf/2608.00616
- https://doi.org/10.1145/3858063.3858741
- 数据市场与频率：隐含波动率曲面生成（期权），不是已实现波动率预测。
- 目标变量与预测期限：无条件生成满足静态无套利约束的 IV 曲面，而非预测未来 RV。
- 摘要要点：用带日历价差、看涨价差与蝶式套利可微惩罚的 VAE 把高维曲面压到潜空间，再用 flow matching 把高斯先验运到经验潜分布并解码。评价含 Wasserstein 距离、微笑/偏斜诊断与静态无套利检验。作者称 90.8% 的生成曲面满足全部被测静态无套利条件。
- 为何收入：本周会议正式发表的隐含波动率工作，但任务是生成而非已实现波动率预测；边缘收入并加标签。
- 方法 / 基准 / 指标：方法：套利惩罚 VAE + 潜空间 flow matching。已下载 arXiv PDF。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2608.00616-latent-flow-matching-iv.pdf](../../assets/literature/2608.00616-latent-flow-matching-iv.pdf)
