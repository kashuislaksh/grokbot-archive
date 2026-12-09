# Wasserstein Penalisation as an Endogenous Breadth Constraint in Penalised Mean-Variance Portfolio Selection

- 标题：Wasserstein Penalisation as an Endogenous Breadth Constraint in Penalised Mean-Variance Portfolio Selection
- 作者：Jiahao Chen
- 日期：2026-11-23（arXiv 提交；同日 q-fin.CP 挂出）
- 来源：arXiv 2611.30046（q-fin.CP）
- 所属方向：C
- 建议优先看：是
- 链接：
- https://arxiv.org/abs/2611.30046
- https://arxiv.org/pdf/2611.30046
- 数据市场与频率：十四组 A 股面板（作者单位为暨南大学）。公开摘要以「每日基点」报告样本外残差，暗示日度组合评价。代码与数据链接见注释中的 GitHub / Hugging Face。
- 目标变量与预测期限：不是波动率预测论文。对象是多头均值–方差组合中 Wasserstein 稳健化半径与有效持仓广度（effective breadth）的等价关系，以及样本外风险调整表现的归因。
- 摘要要点：在多头约束且采用惩罚型标量化时，稳健化项只是权重向量的函数，半径实质上是在为有效广度定价，而不是提供半径之外的独立信息。这一等价不自动推广到「收益下限」形式或精确稳健风险最小化。协方差正定并不保证组合有广度，最小方差基准的广度是不可再压缩的输入。与广度匹配的基准相比，稳健组合在样本内与其达到求解器精度下相同的均值–方差值。在十四组 A 股面板上，事后匹配的比较在构造上就是精确的，因而没有额外证据；有信息量的检验是在使用窗口之前先固定广度：把上限设为稳健组合历史实现广度，能收回约六分之五的增益，残差约为每天 7 到 11 个基点，并在五种跟踪规则下稳定；而固定有效持仓数目标只收回约四分之一到五分之二。作者把该数据集上的稳健组合理解为「随窗口调整水平的广度规则」，并给出可核对的报告标准。
- 为何收入：本周明确使用 A 股面板的风险/组合论文，讨论协方差、最小方差基准与风控约束如何进入实盘公式。它不是 Barra 或已实现波动率预测，但对「把风险模型用到组合约束里」有直接阅读价值，故标为 C 并建议优先看。
- 方法 / 基准 / 指标：方法：Wasserstein 稳健均值–方差、惩罚型标量化、有效持仓广度匹配。基准：最小方差与广度匹配/固定广度规则。指标：样本内外均值–方差值、每天基点增益。全文已从 arXiv 下载。注释给出代码与数据：https://github.com/ChenJiahaoJNU/GU2026-11 、https://huggingface.co/datasets/Changahou/GU2026_1
- 全文：已下载 arXiv PDF
- 本地 PDF：[2611.30046-chen-wasserstein-breadth-ashare.pdf](../../assets/literature/2611.30046-chen-wasserstein-breadth-ashare.pdf)
