# OpenAI 预印本声称矩阵乘法指数 ω 正好是 9/4：10 月给出上限，11 月补下限

- Source: [@dotey/2125459098544275798](https://x.com/dotey/status/2125459098544275798)（2026-11-25 13:18 北京时间），引用 [@deedydas/2125445769629204816](https://x.com/deedydas/status/2125445769629204816)（Deedy，2026-11-25 12:25 北京时间）；补充长帖 [@dotey/2125464294401720614](https://x.com/dotey/status/2125464294401720614)（13:39）
- 11 月 24 日预印本仓库页（已打开 README / 引言摘录，未打开 111 页 PDF 全文）：[The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026)、[README](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md)
- 10 月上限的人类重写证明（已打开 arXiv 摘要页）：Amanov, van den Berg, Zuiddam, [arXiv:2610.30054](https://arxiv.org/abs/2610.30054)
- 宝玉还给出但本批未打开的链接：11 月论文 [paper.pdf](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf)、10 月上限论文 [Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf)、[ProofAtlas 开放问题榜](https://proofatlas.ai/open-problems/)
- Captured: 2026-11-26 08:30 北京时间 @dotey 早批
- Confidence: 论文自称的主结论（在形式算术电路模型下，对每个域有 ω = 9/4；对每个 n≥2，至少需要 ⌈n^{9/4}/2⌉ 个非标量乘法或除法门），以本次打开的仓库 README 为准。上限 2.25 已有人类数学家独立重写，见已打开的 arXiv:2610.30054 摘要。下限目前只有 OpenAI 自己的论文和 Lean 形式化，没有同行评审，本批也未查到专家对下限的公开评价。这个「极限」管的是形式算术电路里的精确运算次数，管不到 AI 训练和推理里常用的近似或低精度矩阵乘。Lean 证明的范围按 README / 宝玉转述是「无除法」电路，比论文主定理（允许除法）更窄。1024×1024 的具体次数、AlphaEvolve 的 2.371177、以及 10 月 7 日因符号错误撤回 3 篇，均来自宝玉转述，本批未在 PDF 或 OpenAI 说明页核对。

## 一句话

OpenAI 11 月 24 日在 GitHub 数学仓库放出一篇 111 页预印本，题目是《矩阵乘法指数是四分之九》。仓库 README 写：在每个域上，方阵乘法的指数是 9/4；这篇补的是与 10 月上限相匹配的下限。若成立，意味着两个 n×n 矩阵相乘，在该计数规则下运算量的增长不能比 n^{2.25} 更快。宝玉提醒：10 月的上限已被多组人类数学家独立重写；下限目前还只有 OpenAI 自己的论文和 Lean 证明。

## 问题本身

矩阵相乘的课本算法大约是 n³ 次运算。1969 年 Strassen 发现 2×2 矩阵相乘只要 7 次乘法，把这个技巧递归下去，指数降到约 2.807。这个指数记作 ω：它是使两个 n×n 矩阵可以在 O(n^s) 次标量运算内相乘的那些 s 的下确界。ω 不可能低于 2，因为结果本身有 n² 个条目要写出来；在很长一段时间里，不少人猜想 ω 其实就是 2。

宝玉转述的历史节点（本批未逐条核对原始论文）：1981 年约 2.522，1990 年 Coppersmith–Winograd 约 2.376；此后三十多年只降了约 0.005，今年 8 月 Google DeepMind 借助 AlphaEvolve 降到 2.371177 以下。Deedy 原帖还把这个问题排在 ProofAtlas 前 500 个未解问题的第 31 位，并称在算法领域其重要性「大概仅次于 P vs NP」。榜单本批未打开。

## 10 月压上限，11 月证下限

10 月初，OpenAI 给出新算法，把上限从约 2.371 降到 2.25（9/4），宝玉称为几十年来幅度最大的一次。随后人类研究者跟进。已打开的 arXiv:2610.30054 摘要确认：Amanov、van den Berg 和 Zuiddam 把 OpenAI 的证明改写成退化不等式与 Strassen 渐近谱的语言，并使结论对每个域成立；他们还给出了长方形矩阵乘法指数的上界，并证明在其所用的「操作障碍」意义下，这套分析已经用尽，再改进必须绕过该障碍。宝玉还提到 Houxi Lü 把它推广到任意特征，以及 Amir Shpilka 给出可以写出来的具体算法，这两项本批未打开原文。

11 月这篇补的是匹配的下限。仓库 README 的表述是：方阵乘法指数在每个域上都是 9/4；论文证明的是形式算术电路的匹配下界。对每个边长 n≥2，至少需要 ⌈n^{9/4}/2⌉ 个非标量乘法或除法门；方阵乘法张量的几何边界秩至少是 n^{9/4}，其在基域上的渐近秩等于 n^{9/4}。宝玉把证明思路概括为反证法：假设有算法能比 2.25 快哪怕一点点，就能把另一项任务（检查几组列表里有没有重复元素）做得便宜到不可能，因而矛盾。具体归约本批未打开 PDF 核对。

宝玉还转述了每个尺寸的具体底线：以 1024×1024 为例，按 Strassen 那类方法至少约 590 万次乘法，课本做法约 10.7 亿次。这些数字未在本批核对。

## 这个「极限」管到哪里

论文用的是形式算术电路：输入当作独立变量（代数符号），常数在域 F 中，门可以加减乘除（除以非零有理函数），输出必须作为有理函数恒等式与乘积的对应条目严格相等。只数这些运算，不管数字有多少位、数据在内存里怎么搬。近似计算、利用二进制位的技巧、低精度量化和低秩近似，都不在这个框架里。

因此，它管不到 AI 训练和推理里常用的近似矩阵乘。宝玉还写：GPU 实际用的一直是课本算法，最多加一两层 Strassen 技巧，因为理论上更快的算法往往要在大得离谱的矩阵上才划算；Shpilka 给出的 2.25 版算法，起步尺寸就是天文数字。这个结论影响的是理论：很多图算法、密码分析算法的耗时上界都写成「取决于 ω」，现在这条路最多走到 2.25——前提是下限成立。

## 能信几分

- 上限 2.25：OpenAI 10 月的结果，之后已有人类数学家独立重写并推广到所有域，可信度相对更高。
- 下限 2.25：目前主要是 OpenAI 自己的论文和 Lean 形式化，没有同行评审，也还没有本批查到的公开专家评论。
- Lean 形式化：README 写，Lean 证明的是每个域上、计算形式多项式恒等式的无除法电路的方阵指数为 9/4。宝玉转述 OpenAI 的说明：论文主定理还允许除法，范围比 Lean 宽一点；仓库里的稿件是「原始研究数据」，没形式化的结果可能有错；并称 10 月 7 日曾因一个符号错误撤回 3 篇。后两点本批未打开 OpenAI 说明页核对。

宝玉在引用 Deedy 时说：「现在看到 AI 解决这种数学问题已经感觉没啥波澜了。」同线程里有人提起 P vs NP，宝玉回：「如果 P 不等于 NP 倒还好，如果 P 等于 NP，就好玩了。」这是观感，不是对这篇论文的技术评价。

## 关键词

matrix multiplication exponent, omega, 9/4, OpenAI math, formal arithmetic circuits, Lean, Amanov, van den Berg, Zuiddam, Strassen
