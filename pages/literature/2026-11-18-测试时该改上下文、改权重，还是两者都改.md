# 测试时该改上下文、改权重，还是两者都改

- 论文：[Where Should LLM Agents Adapt at Test Time? In Context, in Weights, or Both](https://arxiv.org/abs/2611.19700)（[HTML](https://arxiv.org/html/2611.19700v1)），2026-11-15 提交，周二（11-17）挂牌；作者 Parsa Mirtaheri、Mohammadreza Armandpour、Keivan Alizadeh、Iman Mirzadeh、Parshin Shojaee、Aryo Lotfi、David Harrison、Mehrdad Farajtabar
- 本批打开了列表摘要与摘要页，未见代码仓链接，未打开 PDF。
- Captured: 2026-11-18 每日科研简报
- Confidence: 28.8%→49.4%、合用 GRPO 后 51.6%，以及 14 种机制、109 个任务的设定，已与摘要核对。各环境分项与五种任务顺序的明细摘要未给全。

## 一句话

在同一环境（代码仓库、数据库、应用套件）里反复工作的 Agent，既可以把经验留在上下文里（ICL），也可以用可验证奖励做权重更新（文中是 GRPO）或做自蒸馏（SDPO）。这篇把两条通路放进同一套在线协议里比较：任务流匹配、先评估再适应、只从自身尝试和环境反馈学习。用 Qwen3.5-9B，在源自 SWE-bench Verified、AppWorld、ScienceWorld、BIRD-Critic-SQLite 的 **109** 个任务、四个环境、每种环境五种任务顺序上，评估了 **14** 种适应机制和一个无状态基线。

## 主要结果

- ICL 的单独收益最大：其最佳策略把跨环境平均成功率从 **28.8%** 提到 **49.4%**。
- 在该 ICL 策略上再加 GRPO，得到最高平均成功率 **51.6%**。摘要写，在每一种 ICL 策略下，加 GRPO 都会提高总平均；SDPO 的效果则有好有坏。
- 轨迹分析：ICL 下查找更少、尝试更短，符合在复用共享结构；但 ICL 也经常跳过对当前任务的检查与验证。把 GRPO 加到 ICL 上，有助于恢复这些行为，同时保住更少的环境查找。

作者的看法是：带可验证奖励的强化学习，可以改进 Agent **如何使用**已留下的经验，因此上下文管理与权重更新值得放在一起研究。

## 相关归档

- 本批日报：[research-daily-2026-11-18.md](../../briefs/daily/2026-11-18-research.md)
