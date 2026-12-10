# Axiom：有限单群分类（CFSG /「巨大定理」）Lean 形式化（约 24 天）

- Source: [@dotey](https://x.com/dotey/status/2115145479222665228)，引用 [@axiommathai](https://x.com/axiommathai/status/2115089794867040584)
- Axiom: [Formalizing the Enormous Theorem](https://axiommath.ai/research/the-enormous-theorem-formalized/)（2026-10-26）；项目站 [cfsg.axiommath.ai](https://cfsg.axiommath.ai/)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-27～28（帖约 02:15 SGT 10-28）
- Confidence: 公司自发布；Lean 可机器检查推导，但「定理语句是否真对应 CFSG」仍需人读；尚无外部独立核查结论

## 一句话

Axiom 称用数十个 AI agent 约 24 天把约 1.5 万页、500+ 篇论文的有限单群分类定理改写成 Lean，约 **4310 万**行代码且检查通过；定理结论成立，但 Walter 1986 不平衡群定理证法有漏洞，AI 给出新证法补上。

## 背景

- CFSG：「巨大定理」——所有有限单群要么属若干无限族，要么是 26 个散在群（最大为魔群，阶约 8×10^53）。
- 历史：1983 宣布完成过早；quasithin 等到 2004 Aschbacher–Smith 约 1221 页才补完；另有多年勘误与第二代证明重组（Gorenstein–Lyons–Solomon 等）。

## 查出了什么

- **结论**：分类清单本身没错。
- **漏洞**：形式化 Walter 1986 不平衡群定理（UGT）路线时，发现闭包论断有反例（如涉及 PSL₂(49) 等）；不推翻 UGT 目标，但原证法关键一步不成立。
- **新证**：咨询 Lyons、Solomon；借 Solomon 1976 maximal 2-components 思路，AxiomProver 写出并形式化新证法（文中 Theorem 2.3「Preservation of simple tops」等）；另有更短第一代路线备注。新证法整理约 35 页论文。
- 其他：博客称 34 处值得专门处理的偏差（推文口径更重「数百处重大勘误」）；完整 errata 待公布。

## 怎么干的

- 约 108 里程碑、约 380 小任务；主控拆题 + 写 Lean + 集成；人类处理卡点与工程缓存/并行检查。
- 代码量：博客/官网约 **43.1M** LOC（推文曾称约 50M）；含求真书院 Qiuzhen-CFSG 约 1.2M。
- 风险：agent 曾把未证假设当已知 → 删数万行重来。所用具体模型未披露。

## 可信度边界

- Lean 保证逐步推导；不保证形式化语句语义上就是 CFSG——需人审 statement。
- 目前为 Axiom 自发布，邀请群论与 Lean 社区重跑与核对。

## 本地归档备注

- 关键词：Axiom, CFSG, Enormous Theorem, Lean, Unbalanced Group Theorem, Walter, Lyons, Solomon, 形式化
