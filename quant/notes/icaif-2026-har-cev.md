# HAR-CEV: Probabilistic Volatility Forecasting with Adaptive Mean Reversion under Distribution Shift

- 标题：HAR-CEV: Probabilistic Volatility Forecasting with Adaptive Mean Reversion under Distribution Shift
- 作者：Yosep Na, Namhyoung Kim, Joon Ho Jun, Jae Wook Song
- 日期：2026-11-13（ICAIF 2026 论文集上线；会议 2026-11-14 至 11-17，米兰）
- 来源：Proceedings of the 7th ACM International Conference on AI in Finance；DOI: 10.1145/3858063.3858770（CC BY 4.0）
- 所属方向：B
- 建议优先看：是
- 链接：
- https://doi.org/10.1145/3858063.3858770
- https://dl.acm.org/doi/10.1145/3858063.3858770
- https://github.com/finxlab/HAR-CEV
- 数据市场与频率：道琼斯工业平均指数 30 只成分股，2003–2025，14 个经济机制，411 个有效 ticker–regime 对。美股日度 RV，非 A 股。作者强调新兴市场/机制与训练分布不同时 RV 预测会恶化，评估是零样本机制迁移。
- 目标变量与预测期限：已实现方差（RV）的概率预测；零样本机制迁移（目标机制内冻结映射、不做参数重估）。
- 摘要要点：当机制与近期训练分布不同时，RV 预测可能显著恶化。HAR-CEV 结合神经表示与波动率归纳偏置：由 HAR 的日、周、月成分构造上下文自适应均衡，在波动率向上超调后加强均值回复，并用受 CEV 启发的位置–尺度结构给出依赖水平的预测不确定性；有序分位数路径刻画非高斯新息。在零样本机制迁移评估中，相对最强对照，归一化偏差改善 26.3%、加权区间分数（WIS）改善 32.8%；WIS 优势在最高偏移（危机主导）四分位升至 45.1%。消融表明概率增益主要来自结构化位置–尺度支架。复现代码：https://github.com/finxlab/HAR-CEV。
- 为何收入：把 HAR 的日/周/月成分做成带自适应均衡与均值回复的概率预测器，并公开代码，是本周最直接的 HAR 变体之一。
- 方法 / 基准 / 指标：方法：HAR 成分 + 自适应均值回复 + CEV 风格位置–尺度 + 有序分位数。评估：零样本机制迁移；指标包括归一化偏差、WIS、校准误差。ACM PDF 未取得；条目依据 OpenAlex/Crossref 摘要，未打开全文。
- 全文：未取得全文（ACM 站点 Cloudflare 拦截）；已根据公开摘要收录，并记下官方代码仓
