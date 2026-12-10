# Structured SDEs for Realized GARCH: Continuous-Time Volatility Modelling and Component-Level Analysis

- 标题：Structured SDEs for Realized GARCH: Continuous-Time Volatility Modelling and Component-Level Analysis
- 作者：Hongyu Yao, Zhengyang Chi, Junbin Gao
- 日期：2026-10-13（arXiv 提交）。上周（2026-11-16）首次鲸吞扫描窗口内已挂牌，但当时未收入；本周作为漏收补入，不是本周新挂牌。
- 来源：arXiv 2610.17732（q-fin.ST, stat.ML）
- 所属方向：B
- 建议优先看：是（上周补入）
- 链接：
- https://arxiv.org/abs/2610.17732
- https://arxiv.org/pdf/2610.17732
- 数据市场与频率：17 个股票指数；日度已实现测度进入连续时间状态方程，目标是次日积分方差。非 A 股特有机制（开盘/收盘集合竞价、午休）的论文。
- 目标变量与预测期限：未来一日（one-day-ahead）积分方差（integrated variance）预测。
- 摘要要点：提出结构化连续时间随机波动率模型：已实现测度状态与潜在方差联合演化，并把已实现测度反馈直接写入潜在方差漂移；收益、潜在方差与已实现测度创新之间允许相关布朗运动。用基于模拟的预测学习估计参数，再用蒙特卡洛预测积分方差。在 17 个股票指数上，对照 GARCH、GARCH-Itô、Realized GARCH、HAR 与 HEAVY，用 QLIKE、MSE、MAE 做样本外评价。消融显示，已实现测度反馈带来主要增益，收益相关布朗依赖的贡献更小。
- 为何收入：任务 B 明确把 HAR、Realized GARCH、HEAVY 列为对照基准，本文是把 Realized GARCH 的测度驱动思想嵌入连续时间 SDE、并系统对照这些基准的一日积分方差预测论文。上周漏收，本周补入。
- 方法 / 基准 / 指标：方法：潜在对数方差与对数已实现测度的均值回复扩散，反馈项取恒等映射；相关布朗运动刻画杠杆式依赖。基准：GARCH、GARCH-Itô、Realized GARCH、HAR、HEAVY。指标：QLIKE、MSE、MAE。数据：17 个股票指数。全文已从 arXiv 下载。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2610.17732-yao-structured-sde-realized-garch.pdf](../../assets/literature/2610.17732-yao-structured-sde-realized-garch.pdf)
