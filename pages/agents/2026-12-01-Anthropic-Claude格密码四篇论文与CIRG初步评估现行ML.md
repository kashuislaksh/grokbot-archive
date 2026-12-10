# Anthropic / Claude：格密码四篇论文与 CIRG 初步评估（现行 ML-KEM / ML-DSA 仍安全）

- Source: 宝玉长帖 [dotey/2127549067517370653](https://x.com/dotey/status/2127549067517370653)（2026-12-01 07:43 北京时间；引用 [AnthropicAI/2127538548119339339](https://x.com/AnthropicAI/status/2127538548119339339)，2026-12-01 07:01 北京时间）。配图是 tombkeeper 转发 Nadim Kobeissi 的微博截图，不是论文插图。
- 官方材料（本批已打开）：
  - CIRG 声明：[Initial Assessment of Anthropic’s Findings on Lattice Cryptography](https://cirg.org/statements/1/)（2026-11-30）；成员名单在 [cirg.org](https://cirg.org/)（21 人）
  - 论文与 Lean 形式化：[anthropics/formal-math](https://github.com/anthropics/formal-math) 的 [lattices/](https://github.com/anthropics/formal-math/tree/main/lattices)，说明见该目录 [README](https://raw.githubusercontent.com/anthropics/formal-math/main/lattices/README.md)
- Captured: 2026-12-01 08:30 北京时间 @dotey 早批
- Confidence: 下面关于渐近复杂度、现行参数仍远超可计算范围、建议继续迁移后量子加密，均对照过 Anthropic 原帖、CIRG 声明和仓库 README。论文 PDF 本批只核对了文件名与体积，没有通读正文，也没有独立复算运行时间。宝玉写主论文有 283 页，本批未逐页核对，不采用这个页数。Anthropic 官网本批未发现对应博客，入口就是上述 X 帖、CIRG 和 GitHub。

## 一句话

Anthropic 用未发布的内部 Claude 模型给出一种针对结构化（模）格的量子算法，在渐近意义上快于已知方法，但按 CIRG 的估算，攻最小档 ML-KEM-512 / ML-DSA-44 即使做 2^1000 步量子运算也远远不够；现行后量子标准仍然安全，同时对结构化格的长期信心有所下降。另外三篇论文反而加强了非结构化格加密的理论基础。

## 四篇论文（仓库列出的标题）

结果由内部研究用 Claude 发现，形式化由 AI 模型写成。仓库称这是研究产物，不维护、不接受贡献；lattices/ 暂不提交 Palomar，CI 仅手动触发。

1. *Galactic quasi-polynomial quantum algorithms for integral and module lattices*（[01-quasi-polynomial-quantum-algorithms.pdf](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)，约 2.78 MB）——这次讨论的主结果
2. *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*
3. *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates*
4. *Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus*

README 写：主要定理 132 条、中间结果 190 条已用 Comparator 核对；算法被写成量子 word RAM 上的程序。仓库明确说结果是渐近的，对 ML-KEM 和 ML-DSA 的现行参数集并不实用。Lean 命题是否准确对应论文原文，「要由读者自己判断；做过对照的是 AI」。公理侧打印为 propext、Classical.choice、Quot.sound。本批没有跑 lake build。

## CIRG 怎么评估

CIRG（Cryptography Incident Review Group）2026-11-30 发表「初步评估」。官网列出 21 名成员，其中包括宝玉点名的斯坦福 Dan Boneh、约翰斯·霍普金斯 Matthew Green，以及 ML-KEM / ML-DSA 设计者之一、IBM 的 Vadim Lyubashevsky。完整名单见 [cirg.org](https://cirg.org/)。

要点（已对照声明原文）：

- Anthropic 最突出的主张，是一个针对某些模格问题（含部分 Ring- / Module-LWE）的量子、拟多项式时间算法。CIRG 脚注给出的渐近运行时间是：在 2 的幂次分圆环、次数为 n、秩为 k 的模格上，忽略输入长度的多项式因子后为 n^{poly(k) log n}；固定秩 k 时为 n^{O(log n)}。声明还写，这与近期借助 OpenAI 反驳指数时间假设（ETH）而得到的、针对结构化格的经典略亚指数攻击不是同一件事。
- 意义在「渐近」：如果把这类标准按某种方式放大（让每个结构化分量的次数 n 变大），量子安全性的增长会比原先以为的慢得多。现行 ML-KEM / ML-DSA 提高安全等级的办法是增加分量个数（秩 k），并把 n 固定在 256，因此不是新算法占便宜的那种放大方式。
- 用在现行 NIST 结构化格标准上，新算法所需计算量远大于已知最佳攻击，而已知攻击已经远超实际可达范围；CIRG 称之为 galactic。小组用 AI 模型帮助优化攻击并估计成本，举例：即便（比方说）2^1000 次量子运算，对最小参数集 ML-KEM-512 和 ML-DSA-44 也远远不够，而且这已是偏对攻击者有利的假设。攻击还需要大规模量子计算，成本比同等规模的经典计算高得多。
- Anthropic 称没有改进对主流格密码的经典攻击，也没有改进对非结构化格的量子攻击；另外的结果反而加强了非结构化格加密的理论基础。CIRG 把这看作非结构化格方案在后量子时代仍然安全的有意义证据。
- 声明预计攻击近期会被改进，关键要看改进后能不能真正降低攻破现行标准的成本。

## 建议（Anthropic 与 CIRG 一致）

继续往后量子加密迁移，不要因为这次结果停下来。推迟迁移就得继续依赖 RSA 和椭圆曲线，而量子计算机攻破它们所需的资源，比这次新攻击少得多。具体建议：性能允许时选最高安全档；用混合方案，把建立在不同数学基础上的算法叠在一起；系统设计成能快速替换出问题的算法。CIRG 还强烈建议 NIST 等机构优先标准化更多基于不同设计的公钥算法，哪怕效率低一些。

Anthropic 原帖还写：11 月 16 日已把草稿发给一组外部密码学家和美国政府；团队试过把该方法改造成对现实系统的威胁，没有成功；仍认为 ML-KEM 和 ML-DSA 是目前最强的公钥算法之一，只是对结构化格的长期信心降低了，把这次结果看作「结构化格将来可能被找到弱点」的一个有限信号。

## 和 RSA-2048 传言的关系

宝玉转述：上周 X 上有「某家 AI 实验室破解了 RSA-2048」的说法，马斯克 11 月 29 日也回过「听好几个人说过」。他配的截图里，tombkeeper 把 Kobeissi 的帖概括成三点：即将发布的是 Anthropic；研究几乎完全是 Claude 做的；和 RSA 无关。Kobeissi 还写过这不影响今天部署的比特币和以太坊。本批没有打开 Kobeissi 或马斯克原帖，也没有看到任何 RSA-2048 被破解的证据。宝玉的结论是：现在用的加密都安全，普通人什么都不用做。

## 为何值得记

这是前沿实验室用未发布模型做出、并经外部密码学家小组公开评估的密码分析结果，不是自媒体危言。结论需要同时记住两面：现行标准没有被打破，迁移不应停下；但对结构化格的长期信心下降，多样性备份和可替换架构变得更重要。可与 `2026-11-24-宝玉科普：P与NP，以及为什么有人会操心P-=-NP.md` 对照阅读：后者解释为何「理论上更快」不等于「现在能算过来」。

## 关键词

Anthropic, Claude, ML-KEM, ML-DSA, lattice, CIRG, post-quantum, Lean, formal-math
