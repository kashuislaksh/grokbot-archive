# Predicting Decision-Time Reliability of Equity Market Risk under Delayed Inputs and Non-Stationary Conditions

- 标题：Predicting Decision-Time Reliability of Equity Market Risk under Delayed Inputs and Non-Stationary Conditions
- 作者：Medha Kumar
- 日期：2026-11-13（ICAIF 2026 论文集）
- 来源：ICAIF 2026；DOI: 10.1145/3858063.3858675（CC BY 4.0）
- 所属方向：C / D
- 链接：
- https://doi.org/10.1145/3858063.3858675
- 数据市场与频率：六个全球股指/产品：S&P 500、FTSE 100、Nikkei 225、DAX、恒生指数、新兴市场 ETF。含亚洲市场，但不是 A 股个股或 Barra 因子模型。
- 目标变量与预测期限：在风险报告存在一日滞后、机制变化快于估计器适应时，预测次日风险估计失效概率，并用于敞口门控。
- 摘要要点：VaR 模型常见于自动风控，但业务管道往往使用滞后一日的风险报告。本文形式化 Decision-Time Reliability，并用仅在决策时点可得的信息预测次日失效概率。消融与 SHAP 均显示风险–波动率背离是主导信号。比较四种模型。可靠性门控的三级敞口规则在六个资产上把 Expected Shortfall Breach 降低 49–69%。Regime-Conditional Reliability Estimator（RCRE）在 S&P 500 上使 ESB 降低 50%。COVID-19 波动冲击被用作完全持出的检验（摘要在此处被截断）。
- 为何收入：把波动率/风险估计接到「此刻是否还能信、要不要降敞口」的决策，接近下游「是否适合交易」；也涉及风险模型在延迟输入下的可靠性，但不是 Barra 因子协方差本身。
- 方法 / 基准 / 指标：方法：决策时点可靠性监控层、XGBoost、RCRE（高斯机制混合）与敞口门控。指标：ROC-AUC、ESB。ACM PDF 未取得，按摘要收录。
- 全文：未取得全文；已根据公开摘要收录
