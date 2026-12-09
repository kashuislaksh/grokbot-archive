# Beyond Gaussian Forecasts: OFI-Conditioned Predictive Distributions for High-Frequency Returns and Volatility

- 标题：Beyond Gaussian Forecasts: OFI-Conditioned Predictive Distributions for High-Frequency Returns and Volatility
- 作者：Hamidreza Bandealinaeini, Mohammad Sharifkhani, Erfan Salavati
- 日期：2026-11-13（ICAIF 2026 论文集）
- 来源：ICAIF 2026；DOI: 10.1145/3858063.3858895（CC BY 4.0）
- 所属方向：B
- 链接：
- https://doi.org/10.1145/3858063.3858895
- https://dl.acm.org/doi/10.1145/3858063.3858895
- 数据市场与频率：25 只美股。预测期限是 2 秒收益与 20 秒已实现波动率。连续交易的美股微观结构，不是 A 股分钟或集合竞价/午休。
- 目标变量与预测期限：短期限收益与已实现波动率的预测分布（非仅点预测）。
- 摘要要点：在相同的 OFI 输入与编码器下比较六种模型：高斯、Student-t、归一化流、分位数回归、条件 GAN、扩散模型。评价覆盖分布精度、点精度、校准、不确定性与抽样成本，并有已知真实条件分布的半合成实验。六者中，扩散模型在收益上 CRPS 最低，条件 GAN 在波动率上 CRPS 最低。摘要在来源处被截断。
- 为何收入：虽是亚分钟（20 秒 RV）而非 1/5 分钟，但是用订单流不平衡（OFI）做高频波动率分布预测，并系统比较六类模型，对高频波动率预测有方法对照价值。
- 方法 / 基准 / 指标：方法：OFI 条件化的分布预测，六模型对照。指标：CRPS 等。ACM PDF 未取得，按 OpenAlex 摘要收录。
- 全文：未取得全文；已根据公开摘要收录
