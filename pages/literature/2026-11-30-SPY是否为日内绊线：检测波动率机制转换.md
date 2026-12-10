# Is SPY an Intraday Tripwire? Detecting Volatility Regime Shifts and Testing Their Cross-Market Reach

- 标题：Is SPY an Intraday Tripwire? Detecting Volatility Regime Shifts and Testing Their Cross-Market Reach
- 作者：Akaki Jvarsheishvili, Cagla Yildirim
- 日期：Zenodo 公布 2026-11-24（publication_date；记录创建于 2026-11-25）
- 来源：Zenodo，DOI 10.5281/zenodo.24512826（版本记录 10.5281/zenodo.24512827）
- 所属方向：A / B
- 建议优先看：是
- 链接：
- https://doi.org/10.5281/zenodo.24512826
- https://zenodo.org/records/24512827
- 数据市场与频率：美股 SPY；检测器每 5 分钟更新一次。开发期 walk-forward 为 2003–2018 与 2022–2024，回溯复制为 2019–2022 与 2025–2026。非 A 股；频率正好落在用户关心的 5 分钟附近。
- 目标变量与预测期限：日内波动率机制转换检测；并用下一小时波动率预测做评价。另检验 SPY 机制切换后对国债、高收益信用、黄金和美元的外溢，以及次日波动率是否上升。
- 摘要要点：比较四种日内检测器：高斯与 Student-t 隐马尔可夫、隐半马尔可夫，以及贝叶斯在线变点检测；方案在主分析前固定。因没有真实标签，评价用「在已知分钟改变方差的拼接交易日」、下一小时波动率预测和美联储声明。加入按当日时刻调整的已实现波动率特征后，高斯 HMM 与隐半马尔可夫在开发期相对只使用收益的基准有改进；复制期三种隐状态检测器在两项标准上都有改进。增益依赖于「新状态必须持续」，对方差的绝对敏感性只限于大幅度上升。事后比较中，简单波动率规则在检测和预测上匹配或优于机制检测器。SPY 切换后，其他市场没有显著一致的方向性移动，次日波动率没有上升，也没有证据表明其他市场能用来确认切换。
- 为何收入：本周少数直接做到 5 分钟频率的波动率工作，并且用时间调整的已实现波动率去做机制检测与下一小时波动率预测。对用户「未来 5 分钟波动率」任务有方法对照价值，但对象是 SPY 机制切换而非 A 股 1/5 分钟预测，且作者发现简单波动率规则并不弱。
- 方法 / 基准 / 指标：方法：HMM / HSMM / 贝叶斯在线变点；时间调整的已实现波动率特征。基准：只使用收益的检测器；事后还有简单波动率规则。指标：已知变点上的检测表现、下一小时波动率预测。全文已从 Zenodo 下载。
- 全文：已下载 Zenodo PDF
- 本地 PDF：[zenodo-2026-24512826-jvarsheishvili-spy-intraday-tripwire.pdf](../../assets/literature/zenodo-2026-24512826-jvarsheishvili-spy-intraday-tripwire.pdf)
