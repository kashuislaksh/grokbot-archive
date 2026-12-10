# CarryOn：长程 Agent 把紧凑执行状态和带源证据一起留下

- 论文：[CarryOn: Learning What to Keep in Context for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.17808)（[HTML](https://arxiv.org/html/2611.17808v1)），arXiv 2026-11-13 提交，周一（11-16）挂牌；作者 Lihuan Li、Ruiyi Yang、Jiru Wang、Yifan Duan、Xiachong Lin、Hao Xue、Yang Song、Flora Salim
- 本批打开了摘要页，未见代码仓链接，未打开 PDF。
- Captured: 2026-11-17 每日科研简报
- Confidence: 75.7% 宏平均成功率、相对最强基线 +6.7 个百分点，已与摘要核对。各基准分项与资源指标的具体数字摘要未给全。

## 一句话

CarryOn 是一个轻量上下文管理器：一边维持紧凑的执行状态，一边保留带源链接的细粒度证据；用学到的选择器和自适应保留策略决定留下什么，而且**管理上下文时不再额外调用 LLM**。在 AppWorld、OfficeBench、Tau2 Telecom 与三种 LLM Actor 上，宏平均任务成功率为 **75.7%**，比最强基线高 **6.7** 个百分点。

## 问题与方法

长程 Agent 的交互史变长之后，摘要或裁剪可能丢掉后续动作需要的精确细节，原样保留整段历史又会带进大量无关信息。CarryOn 的主张是：更短的上下文并不自动等于更好的决策，所以把「当前执行状态」和「可回溯的证据」分开保存。文中还引入两个互补指标：\(S_\alpha\) 在考虑资源占用的前提下优先看任务成功；NCS（normalized cost per success）衡量每次成功所花的资源。作者称 CarryOn 在这两个指标的平均分上也最好。

## 相关对照（同场，不单独成篇）

同日挂牌的 [When Should LLM Agents Forget?](https://arxiv.org/abs/2611.17338)（Samarth Vinayaka；2026-08-30 提交，11-16 挂牌）从相反方向看记忆删除：解析器把事实标成过时就硬删，一旦解析不可靠，下游准确率会下降。三个模型上，受控敏感性实验把硬删除从解析完美时的 **+0.186 至 +0.230**，变成最低可靠性时的 **-0.176 至 -0.181**；成对干预显示误删明显比误留更伤。在冻结的 102/102 校准/测试划分上，与部署相匹配的门控准确率 **0.655**，总是硬删是 **0.641**，知情预言机是 **0.662**。作者建议把删除当成有代价的决策：若不能在匹配数据上验证「查问关键事实被误删」的风险，更稳妥的是不做基于标签的删除。摘要写 12 页，未见代码仓。

## 相关归档

- 本批日报：[research-daily-2026-11-17.md](../../briefs/daily/2026-11-17-research.md)
