# Google Cogentic：多智能体系统借助 Gemini 推进多项数学与理论计算机科学难题

- Source: [Mathematical proof discovery with Gemini](https://research.google/blog/mathematical-proof-discovery-with-gemini/)（Google Research Blog，2026-12-18，Aranyak Mehta for the Cogentic Team）；项目页 [sites.google.com/view/cogentic](https://sites.google.com/view/cogentic)（本期未打开）
- Captured: 2026-12-20 每日科研简报
- Evidence: official-blog（已读官方博客正文；未读 Cogentic 论文与各结果论文 PDF）

## 一句话

Google Research 的 Cogentic 团队介绍其多智能体系统 Cogentic：从问题陈述出发，协调分工不同的 Agent 发现、压力测试、修正并形式化研究级证明，过去几个月借助 Gemini 4 Argon / Carbon / Neon 在数论、算法经济学、博弈论、学习理论、组合与复杂性方向得到多项结果。

## 博文列出的结果（团队自述）

| 方向 | 问题 | 博文给出的改进 |
|---|---|---|
| 数论 | Cohen–Lenstra 启发式 | 5-torsion 平均定为恰好 2，并界定 3-torsion 的波动；称 1971 年以来首个新的精确情形 |
| 数论 | 整数分解与离散对数 | 首个可证明达到 L_N[1/3] 指数的分解算法（实践中比现有方法慢得多）；首个亚指数确定性算法 L_N[3/4]；小特征有限域离散对数 n^O(log n) → n^o(log n) |
| 博弈论与算法经济学 | 近似 Nash 均衡 | 多项式时间两人博弈近似均衡 1/3 → 1/5，称近 20 年最大改进 |
| 博弈论与算法经济学 | 虚构博弈收敛速度 | T^(−1/3) → T^(−Θ(1/√N))，与 Abernethy、Lazarsfeld、Wibisono 的工作同期 |
| 学习理论、组合与复杂性 | Erdős–Hajnal 猜想（路径） | P5 → 所有 P_k；期间得知 Tung H. Nguyen 已证明所有路径，Gemini 独立证明所有 P_k 及若干树类 |
| 组合 | 图边重构 | Ω(n log n) → 1000n，称打破 49 年的密度壁垒 |
| 复杂性 | log-rank 猜想 | √r → r^(1/2−ε) |
| 学习理论 | VC 类多项式样本压缩 | O(d²·2^d) → O(d² log² d) |

## 方法与可信度做法

- Cogentic 出自团队此前论文《Cogentic: Multi-Agent Orchestration for Automated Proof Discovery》，按人类研究团队分工设计角色，而不是让单个 Agent 一次完成全部工作。
- 结果经领域专家核验，或在 Lean 4 中端到端形式化机器检查。
- 团队列出三条原则：尽可能形式化验证；提供人类可读的论述；对独立再发现或跟进同期人类工作的情形直接联系原作者并注明归属。
- 团队成员：Yang Cai、Vineet Gupta、Yanchen Jiang、Christopher Liaw、Aranyak Mehta、Grigoris Velegkas、Di Wang。

## 为何值得记

这是实验室层面把「多智能体编排 + 前沿模型」用于开放数学问题并公开一批结果的案例，同时明确了同期独立工作的归属问题，适合作为 Agent 用于科研的新闻性记录。结果本身的正确性依赖专家核验与 Lean 检查，本卡未独立核验。
