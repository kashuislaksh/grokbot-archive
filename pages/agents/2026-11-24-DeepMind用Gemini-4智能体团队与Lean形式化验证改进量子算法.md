# DeepMind：用 Gemini 4 智能体团队与 Lean 形式化验证改进量子算法

- Source: [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)（Google DeepMind，Sergey Shirobokov、Ben Jaderberg、Ryan Babbush，页面标注 November 23, 2026；已打开正文）
- Paper: [Discovering formally verified quantum programs with AI](https://arxiv.org/abs/2611.09822)（摘要页标注 November 16, 2026；已打开摘要与结果部分。正文作者还包括 Katerina Hristova、George Tsoukalas、Johannes Bausch 等）
- Code: [google-deepmind/formal-quantum-computation](https://github.com/google-deepmind/formal-quantum-computation)（已打开 README 与 GitHub API；Apache-2.0。已验证的发现在 `discoveries` 分支）
- Captured: 2026-11-24 每日科研简报
- Confidence: 资源数字以打开的博客正文为准；论文摘要给出了同一组结果的约数。本批未在真机上复现这些电路，也未通读 Lean 证明。

## 一句话

DeepMind 用多支独立的 Gemini 4 智能体团队，在 Lean 里按形式化规格搜索并证明量子电路的正确性与资源消耗。博客给出的已验证改进包括：惯性约束聚变相关电路的计算成本降为原来的 **11.8×**（纠错量子比特由 **5,650** 降到 **4,338**），光化学模拟约 **8×**，药物代谢相关的细胞色素 P450 模拟 **2.5×**（量子比特 **481→333**），某一 Grover 实现 **2.57×**，arcsin 子程序 **290×**。论文摘要把前三项科学应用分别写作 **12×、8×、2.5×**。作者同时开源 Lean 库、问题规格和已验证解。

## 方法

因为这类资源密集的量子电路既无法在经典机器上完整模拟，也跑不进今天的小型量子处理器，团队要求每个结果都在 Lean 中证明。研究者先写正确性与成本的规格，再启动多支互不共享工作区的智能体团队；各队想法经 Lean 核验后写入共享笔记本。博客写：每四小时，各队智能体会在一场「虚拟会议」上交换、辩论和比较想法。

打开的仓库 README 把项目分成两个 Lean 库：`QuantumComputation`（电路、量子 Hoare 逻辑、资源计数与已有算法的验证）和 `QuantumComputationSpecs`（规格与基准挑战）。论文中发现的程序放在 `discoveries` 分支，以便主框架可以更轻量地被依赖。仓库说明仍在活跃开发，下一步计划显式建模经典计算与控制流的成本。GitHub API 显示该仓创建于 2026-11-14，本批读取时的最近推送为 2026-11-23 16:21 UTC，许可证为 Apache-2.0。

论文还写到防护措施：智能体可以改工作区文件，因此可能削弱定理陈述、改定义或加公理；提交需经外部验证器对照冻结规格检查。团队之间通过 wiki（当前最佳已验证解、可复用引理、审过的笔记）和会议两种渠道协作；作者称最佳解来自跨团队合作，而不是单队独立完成。

## 博客与论文中的数字

博客列出的应用与数字（均为作者相对既有基线的已验证改进，不是硬件实测）：

- 惯性约束聚变中计算一项重要性质的电路：计算成本（量子比特与操作的综合度量）降为原来的 **11.8×**，所需纠错量子比特从 **5,650** 降到 **4,338**。
- 药物代谢与某些光化学反应的分子模拟：对一种常见光敏分子，称模拟成本降为原来的 **8×**；对分解多数人体药物的细胞色素 P450，称改进 **2.5×**，内存从 **481** 降到 **333** 量子比特。
- 基础算法与算术构件：某一 Grover 实现 **2.57×**，用于把数载入量子态的 arcsin 子程序 **290×**。

打开的论文正文与之相符，并给出更细的时空成本：聚变基线来自既有工作 Table 2 的 5,650 逻辑量子比特，时空成本为每次运行 **5.42×10^15**（对 500 次运行取平均），新解为 4,338 逻辑量子比特、成本降为 **11.8×**。非 Born–Oppenheimer 动力学的基线为 **4.98×10^15**，新解 **6.06×10^14**（约 8.2×）。P450 在纳入后续编译改进后，新解时空成本 **4.37×10^11**，降幅 **2.49×**。论文摘要把平行搜索写作最高 **2.57×**、量子算术 **290×**，科学应用写作 **12×、8×、2.5×**。

博客也写明：即便有这些改进，要在科学模拟中实际运行这些算法，所需资源仍可能超出第一代纠错量子计算机很可能提供的范围。
