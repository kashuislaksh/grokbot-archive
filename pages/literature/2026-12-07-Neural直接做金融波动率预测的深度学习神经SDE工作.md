# Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting

- 标题：Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting
- 作者：Sayan Dhan, Aryan Bhambu, Selvaraju Natarajan
- 日期：2026-12-03（arXiv 提交）；列表于 2026-12-04（周五场）挂出
- 来源：arXiv 2612.05357（cs.LG，交叉 q-fin.CP, stat.ML）
- 所属方向：B
- 建议优先看：是
- 链接：
- https://arxiv.org/abs/2612.05357
- https://arxiv.org/pdf/2612.05357
- 数据市场与频率：多条金融波动率序列（摘要称 evaluated financial volatility series），未在摘要中列出具体市场与采样频率。
- 目标变量与预测期限：金融波动率点预测，评估不同预测期限和缺失观测情形；指标含 MSE 与 QLIKE。
- 摘要要点：提出带均值回复的神经受控 SDE（ReC-SDE）：潜在漂移分解为可学习的逐坐标均值回复与由观测路径控制的神经项，并保留乘性扩散；异方差扩展 HReC-SDE 把总体随机变差幅度与逐坐标调制分开，其方差过程受连续时间 GARCH 扩散极限启发。报告称所提模型在所有评估序列上取得两个最低 MSE，并在平均排名上最好；HReC-SDE 在多数序列上 QLIKE 最低。
- 为何收入：直接做金融波动率预测的深度学习/神经 SDE 工作，并把连续时间 GARCH 极限纳入扩散机制，属于任务 B 中可对照的深度学习方法。须注意摘要未写清市场与是否使用已实现测度。
- 方法 / 基准 / 指标：方法：ReC-SDE / HReC-SDE。指标：MSE、QLIKE、消融与不同期限/缺失观测评估。全文已从 arXiv 下载。
- 全文：已下载开放全文
- 本地 PDF：[2612.05357-dhan-rec-sde-vol.pdf](../../assets/literature/2612.05357-dhan-rec-sde-vol.pdf)
