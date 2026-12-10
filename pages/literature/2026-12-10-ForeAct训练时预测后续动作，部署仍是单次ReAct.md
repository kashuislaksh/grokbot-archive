# ForeAct：训练时预测后续动作，部署仍是单次 ReAct

- Source: [ForeAct: Training Autoregressive LLM Agents to Look Ahead, Not by Searching](https://arxiv.org/abs/2612.12987)（arXiv 周三场，列表标 Wednesday, 9 December 2026；已打开摘要页与提交历史，v1 为 Tue, 8 Dec 2026 11:39 UTC）。作者：Taoran Fu、Ziqian Wang、Shugong Xu。标注 Accepted at AAAI 2027。
- Captured: 2026-12-10 每日科研简报
- Evidence: abstract-only

## 一句话

自回归智能体的下一词目标不要求表示编码后续动作是否仍可行，容易走进死胡同。ForeAct 在训练时用轻量头按动作粒度预测未来动作，部署时去掉这些头，推理仍是单次 ReAct，不做测试时搜索。相对同一批示范上微调的 ReAct，宏平均成功率高 8.6 个百分点。

## 摘要里的方法与结果

作者把问题叫做动作短视。扩散语言模型的一部分规划优势来自联合预测未来 token。ForeAct 把联合预测放到动作粒度，并且不在测试时搜索。

两个目标作用在动作边界状态的轻量头上：

- 潜在未来动作预测：预测由离线教师续写估计出的未来动作草图分布。
- 计划一致性正则：环境分叉时，让前后预测保持一致。

部署去掉这些头。分别在 τ²-Bench Airline 与 Retail、AppWorld、SWE-bench Verified 上微调。相对用同一批示范微调的 ReAct 智能体，宏平均成功率高 8.6 个百分点，是部署形态匹配的多 token 预测对照所获增益的 4.3 倍。τ²-Bench 上进入死胡同的比例从 9.7% 降到 3.4%。有效前瞻深度，即仍能改变下一步决策的最远未来动作，Airline 从 2.1 升到 6.5，Retail 从 2.2 升到 6.1，大约三倍。

## 限度

只读了摘要。四个基准是分别微调，不是一个模型同时覆盖。没有核对各基准的分项分数。

## 相关归档

- 当日简报：[2026-12-10-research.md](../../briefs/daily/2026-12-10-research.md)
