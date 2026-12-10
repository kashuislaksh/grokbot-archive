# A joint framework for SPX, VIX and VXX

- 标题：A joint framework for SPX, VIX and VXX
- 作者：Martino Grasselli, Andrea Stanghellini, Sara Svaluto-Ferro
- 日期：2026-11-18（提交）；出现在 2026-11-20 的 q-fin 新挂牌列表
- 来源：arXiv 2611.25047（q-fin.MF）
- 所属方向：B（边缘）
- 建议优先看：否
- 链接：
- https://arxiv.org/abs/2611.25047
- https://arxiv.org/pdf/2611.25047
- 数据市场与频率：SPX / VIX / VXX 期权与期货的联合校准；对象是风险中性下的瞬时方差与隐含波动，不是已实现波动率预测。美股指数期权市场。
- 目标变量与预测期限：联合为 SPX、VIX 与 VXX 定价/校准；由 VIX 反推未来三十日平均瞬时方差应等于 VIX 平方的风险中性条件期望。
- 摘要要点：VXX 期权把 VIX 期货曲线动态带进 SPX–VIX 联合校准。作者先指定 VIX，再按上述约束恢复 SPX 瞬时方差。在时间扩展多项式扩散的截断签名下，该恢复化为有限维线性代数，并可显式处理 VXX 的标的期货。为在灵活设定下保持方差非负，文中给出正则化模型，并量化其可处理 VIX/VXX 代理的定价误差；短到期微笑上，蒙特卡洛估计的代理误差界限低于报价买卖价差。
- 为何收入：与权益方差和波动率暴露有关，但是隐含/风险中性方差与期权校准，不是已实现测度或 HAR 预测。按上周同样的「隐含波动率边缘收入」原则收入并加标签。
- 方法 / 基准 / 指标：方法：截断签名 + 多项式扩散，由 VIX 约束反推瞬时方差；正则化以保持非负。应用是短到期期权微笑的联合校准。全文已从 arXiv 下载。
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.25047-grasselli-spx-vix-vxx.pdf](../../assets/literature/2611.25047-grasselli-spx-vix-vxx.pdf)
