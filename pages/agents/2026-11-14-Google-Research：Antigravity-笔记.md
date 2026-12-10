# Google Research：Antigravity /teamwork 与一批开放问题结果

- 来源：[Advancing science & engineering with Antigravity’s /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/)，Google Research Blog，2026-11-13；作者署名 Vahab Mirrokni。本批已打开正文。

## 一句话
Google 把 Antigravity 的 /teamwork 多 agent 工作流（并行探索 + 专门证伪器，按步骤隔离上下文）用于与人类专家合作攻开放问题，并称这些工具会对外开放；文中给出若干具体数学与形式化结果，但都是「与人类专家合作、作者核验后发表」的叙事，不是自动发现的无人验收声明。

## 系统设计（文中所述）
- 用并行探索搭配专用证伪器（如 Lean 4、未改动的软件测试套件、执行模拟器、网页搜索、硬件计数器）自动检查候选。
- 按构造分割上下文：每个专职 agent 只拿到该步所需的文件和工具；协调者把任务交给新的后继，批评者与审计者在干净上下文中复核。
- 工作流写成可自改进的自然语言 pattern，并按用户提示路由；也包括打包成 /boost 的顺序「求解—验证」循环。配合 Gemini 4 Argon / Carbon / Hydrogen。

## 文中列举的结果（摘）
- **Courtade–Kumar 猜想**（2013，信息论）：与 CUHK、USC、CMU 合作，用 Long Proof pattern（文中称在 Antigravity 中实现 Stellar Colosseum）给出一般情形证明，并在 Lean 4 中形式化，文称约 **5,000 万** 行。Gemini 先找到对 CUHK 先前广义猜想的反例；后续由人类提出候选函数，模型参与分析界与区间算术证书，并把证明从平衡函数扩到非平衡函数。
- 自适应数据分析：文称 Gemini 4 Argon 上的多 agent harness 独立证明并 Lean 验证了自 2014 年以来的近最优样本界。
- 形式化项目 LEAP（与 Google Cloud AI 合作、搭配 Argon）：文称 /teamwork-LEAP 全自动完成 Weil 猜想的端到端、机器检查形式化，约 **180 万** 行 Lean、**28,800** 次 subagent 调用；另有 Hilbert 第十问题（一般整数环）约 **91.9 万** 行，以及 3D Navier–Stokes 有平滑外力的有限时间 blowup、Birkhoff 猜想、3D Bochner–Riesz 猜想等首次形式化，后者还发现并修补了近期非形式证明中的一处漏洞。
- 还列举了组合矩阵乘法 / 三角形检测、稀疏网络距离、动态图割稀疏化、在线逆线性优化、整数乘法与 Tarjan Deque 猜想等方面的进展。这些条目本文只记录博客原文的说法，未逐一打开对应论文或 Lean 库核对。

## 注意
这是实验室结果综述，不是单篇可复现论文；「全自动形式化」与「与人类专家合作并经作者核验」同时出现在文中，引用时应保留这层限定。工具可用性以官方后续更新为准。
