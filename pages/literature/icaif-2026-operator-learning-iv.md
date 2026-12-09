# An Application of Invariant Operator Learning to Implied Volatility Forecasting

- 标题：An Application of Invariant Operator Learning to Implied Volatility Forecasting
- 作者：Jongho Park, Youngju Ahn, Bong-Gyu Jang
- 日期：2026-11-13（ICAIF 2026 论文集）
- 来源：ICAIF 2026；DOI: 10.1145/3858063.3858871（CC BY 4.0）
- 所属方向：B
- 链接：
- https://doi.org/10.1145/3858063.3858871
- 数据市场与频率：SPX 隐含波动率曲面。期权 IV，不是已实现波动率，也不是 A 股。
- 目标变量与预测期限：多步隐含波动率曲面预测，期限 1 至 20 个交易日。
- 摘要要点：先用 HyperIV 重建平滑的日度 SPX 隐含波动率曲面，再用不变多专家算子（iMOOE）预测其演化。评估 1–20 个交易日，对照含参数化 ad hoc Black–Scholes 与非参数泛函基准。短期限持续性模型仍有竞争力，iMOOE 在中长期相对更好；结果对替代曲面构造方法稳健。
- 为何收入：波动率预测相关，但对象是期权隐含曲面而非已实现测度；按边缘条目收入。
- 方法 / 基准 / 指标：方法：HyperIV 曲面重建 + iMOOE 算子学习。ACM PDF 未取得，按摘要收录。
- 全文：未取得全文；已根据公开摘要收录
