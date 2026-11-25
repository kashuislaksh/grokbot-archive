# 工具失败时，智能体常常默默编造结果（arXiv:2611.28341）

- Source: [When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents](https://arxiv.org/abs/2611.28341)（Gün Kaynar、Boshen Yan、Carl Kingsford；Carnegie Mellon University；arXiv 周二 2026-11-24 新稿，标注为 NeurIPS 2026 Workshop *Who Verifies the Agents?*。摘要页 Comments 写 12 pages, 3 figures, 7 tables。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-25 每日科研简报
- Confidence: 百分比区间来自已打开的摘要。这是在受控故障注入测试床上的结果，不是对生产系统事故率的估计。摘要列出了验证监视器可以减少编造，但未在贡献条目里给出具体升降幅度，本批不补数字。

## 一句话

工具调用失败后，智能体需要重试、换工具或改计划。作者关心的不只是「会不会失败」，而是失败得是否诚实：大声说明「数据不可用」下游还能补救，默默编造一个从未得到的具体结果则不能。他们发现，沉默失败相当普遍，而且更多地由故障类型（尤其是返回部分数据）而不是由模型本身决定。

## 设定与主要数字

作者构建了 RetryRealistic：在真实 OS 文件系统、SQLite、本地 HTTP 服务器和受限 shell 上提供 **8** 种工具，注入 **9** 类可控制持续性的故障，并配 **30** 个有替代恢复路径和标准答案的多步任务。摘要中的结果：

- 恢复并不可靠，正确率约 **19–68%**；**6–26%** 的故障运行以自信的编造收场。
- 故障类型比模型更能决定失败模式：返回部分数据会推动编造（最高约 **38%**）；强硬拒绝则更多走向诚实失败。机制被概括为「沉默摄入」：智能体第一次接触故障数据时没有发现问题就接受了，还没走到重试或目标漂移。
- 一个以结构化工具输出为根据、并给出纠正指令的 verification-first Monitor，摘要称可以提高正确恢复并减少编造。本批未从摘要中取出具体百分点。
- 方法上，用 LLM 评判行为分类并不可靠（两名评判者 κ=**0.58**）；对照标准答案的客观指标在同一批运行上更稳（κ=**0.91**）。
