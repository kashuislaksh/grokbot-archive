# Amplitude Beyond Level: Event-Type News Persistence in Volatility Forecasting

- 标题：Amplitude Beyond Level: Event-Type News Persistence in Volatility Forecasting
- 作者：Bo Guo
- 日期：2026-11-13（ICAIF 2026 论文集）
- 来源：ICAIF 2026；DOI: 10.1145/3858063.3858866（CC BY 4.0）
- 所属方向：B
- 链接：
- https://doi.org/10.1145/3858063.3858866
- https://dl.acm.org/doi/10.1145/3858063.3858866
- 数据市场与频率：499 只美国大中盘股，2015 至 2026 年 6 月，904,670 条标题–股票配对。评估分段：开发 2019–2021、时序验证 2022–2023、最终测试 2024–2026H1。美股，非 A 股。
- 目标变量与预测期限：新闻事件类型如何进入波动率预测；在 HAR-X 框架下评估。具体已实现测度的频率在摘要中未写明（多半为日度），未能打开全文核实。
- 摘要要点：新闻对波动率的影响随事件类型而变，且主要表现为振幅：各事件类型共享一个时间响应轮廓，再乘以类型特定振幅；轮廓形状的额外差异很小。用大模型蒸馏的事件类型标签。事件类型×年龄交互相对加性水平基准很大，但类型振幅能吸收其中 94%；在振幅-only 原假设下的 wild cluster bootstrap 仍拒绝（p=0.0005），剩余形状偏差可检出但小。嵌套的 HAR-X 在三个时序阶段上，振幅-only 模型相对共同年龄轮廓均降低 QLIKE，且 95% 置信区间不含零。摘要在此处被来源截断。
- 为何收入：在 HAR-X 中加入按事件类型缩放的新闻持续性，并用 QLIKE 评估，属于带外生信息的 HAR 变体。
- 方法 / 基准 / 指标：方法：HAR-X + 事件类型振幅缩放。指标：QLIKE。ACM PDF 未取得，按 Semantic Scholar 摘要收录。
- 全文：未取得全文；已根据公开摘要收录
