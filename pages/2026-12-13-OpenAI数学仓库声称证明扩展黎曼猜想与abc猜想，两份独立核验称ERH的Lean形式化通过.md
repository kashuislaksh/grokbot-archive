# OpenAI 数学仓库声称证明扩展黎曼猜想与 abc 猜想，两份独立核验称 ERH 的 Lean 形式化通过

- Source: [openai/math](https://github.com/openai/math)（README，已读）、[history.md](https://github.com/openai/math/blob/main/history.md)（已读 December 12, 2026 一节）、[The abc conjecture 目录 README](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md)（已读）；独立核验页：[MIT abc 状态页](https://math.mit.edu/~drew/abc/)、[MIT ERH 状态页](https://math.mit.edu/~drew/erh/)、[Michael Rubinstein：OpenAI ERH Lean Check](https://mrubinst.github.io/openai-erh-lean-check/)（均已打开）。仓库提交 2c4c41bc 时间为 2026-12-12 16:59 UTC（北京时间 12-13 00:59）。
- Captured: 2026-12-13 每日科研简报
- Evidence: 已读仓库说明、更新历史与独立核验页；未通读手稿 PDF 与 Lean 源码

## 一句话

OpenAI 于 12-12 向其数学仓库新增 12 篇由未具名内部模型产出的手稿，声称证明扩展黎曼猜想（有理数情形即黎曼猜想）与 abc 猜想等结果；两份独立核验称 ERH 相关 Lean 形式化通过全部检查，abc 的 4 个 challenge 中 3 个通过、1 个因辅助实例证明项不同未通过 Comparator。

## 新增内容（history.md）

- 超越数（family 382）8 篇：Arithmetic tensor geometry、Adelic comparison for tensors and Hodge filtrations、Monodromy and algebraic relations among periods、Schanuel 猜想、阿贝尔簇的 Mumford–Tate 猜想、奇数 zeta 值的代数无关性、Leopoldt 与 Gross–Kuz'min 猜想、p 进 Schanuel 猜想。OpenAI 称这一族建立在 11-24 发布的张量欧氏几何之上。
- 丢番图问题（family 383）3 篇：The abc conjecture（对互素正整数 a+b=c 给出 c/rad(abc)^(1+ε) 的显式上界，并对有理 ε 给出计算最小上界的算法）、Vojta 猜想与 strong Bombieri–Lang、混合志村簇的有效 Zilber–Pink。
- family 384：The extended Riemann hypothesis for Dedekind zeta functions，称每个数域的 Dedekind zeta 函数非平凡零点都在临界线上。
- OpenAI 注明 12-07 Levent Alpöge 宣布他与同事用 Claude 在 family 383、384 的若干问题上得到结果，OpenAI 希望展示自己的路线。

## 产出方式（README）

- 绝大多数结果用同一流程、由未发布的内部 OpenAI 模型得到；平均每项结果用了相当于三小时 ChatGPT Pro 的该模型思考算力；评估中约提出 4,000 个问题。
- 当前目录 748 篇手稿、379 个结果族，约 42% 的主要结果有形式化。
- OpenAI 称这些手稿最好理解为原始研究数据，而非打磨过的学术论文；部分未形式化的结果可能有问题。

## 独立核验（只核验 Lean 形式化）

- Rubinstein 页（最后更新 2026-12-12 22:19 UTC），针对 commit 0a7d702b：所有检查通过；1,083 个模块编译无错；只依赖三个标准公理；comparator 接受 RH、GRH、ERH 及 Hecke、Artin L 函数的两个定理；作者人工阅读认为 RH 即 Mathlib 的 RiemannHypothesis。
- MIT ERH 页：all pass；1,081 个模块、199,784 行 Lean；5 个定理只依赖 propext、Classical.choice、Quot.sound。
- MIT abc 页：3 of 4 challenges pass every check。ClassicalABC、EffectiveABC、SharpHigherABC 通过；MinimalFourTermException 被两种 Comparator 以「Const does not match between challenge and target」拒绝，差异在一个辅助实例定理的证明项，陈述相同，页面称按证明无关性不会改变定理内容。
- 两个 MIT 页面都说明：检查针对 OpenAI challenge 文件中的陈述；这些陈述是否表达了论文声称的内容是另一个问题，检查本身不回答。

## 限度

未通读手稿 PDF，未自行运行 Lean 检查。数学界对证明的评审尚待后续。

## 相关归档

- 11 月 Anthropic 的 Levent Alpöge 与 Claude 宣布证明黎曼猜想，见 [2026-11-22-feed.md](../briefs/daily/2026-11-22-feed.md)。
- 当日简报：[2026-12-13-research.md](../briefs/daily/2026-12-13-research.md)
