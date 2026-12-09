# 自我改进 Agent：提出改进容易，认出改进很难

- 论文（均为 arXiv 周三场，2026-11-18 挂牌；本批打开了 `/list/*/new` 列表摘要，未打开 PDF 或代码仓）：
  - [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219)（Shobhita Sundaram、Cansu Sancaktar、Phillip Isola；项目页在摘要中给出 https://ssundaram21.github.io/self-org/，本批未打开）
  - [Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses](https://arxiv.org/abs/2611.22299)（Deep Shah、Nehal Kathrotia，署名 Google）
  - [The Resolution Hypothesis: Agent Evolution's Key Is Identifying Improvements](https://arxiv.org/abs/2611.23068)（Yuanhao Zeng、Shaocheng Lan、Ao Lu、Kuang Yan、Heng Lin 等）
  - [Values Shape What Self-Improving Coding Agents Build](https://arxiv.org/abs/2611.23067)（Jason Liang、Dylan Waldner、Risto Miikkulainen）
- Captured: 2026-11-19 每日科研简报
- Confidence: 下文只记录列表摘要里写明的设定与结论。22299 与 23068 的具体基准分数摘要未给出；23219 的外部基准提升幅度摘要也未给出具体分数。

## 一句话

这四篇从不同角度讨论「Agent / harness 自我改进」：有的表明足够强的模型在不被规定改进环时也能自己组织学习；有的把可改的运行时拆开并加上验证门；有的则认为真正卡住进化的，是噪声评估无法稳定认出更好的候选。

## 各篇摘要里的要点

### 23219：还要不要手把手规定如何自我改进？

设定是游戏：冻结的 LLM 扮演学员，同模型的另一实例当老师。老师只得到「用文本改进学员」这一总目标、算力预算，以及观察学员、编辑提示或 skill 文件等工具，但**不被规定何时用这些工具**，也不能用真实世界数据。作者发现，足够强的模型会在这些条件下自己组织学习程序，其策略与自我调节学习和自生成课程的经典说法相近；学到的文本产物还能迁移到不同游戏时长、机制以及 3D 导航等外部基准。摘要未给出迁移幅度。

### 22299：自我改进的是 harness，而不只是提示

作者把 Agent 成败同时归因于模型权重和运行时软件（harness）：上下文与状态、控制流、动作接口、验证与恢复。框架配套一个四阶段环：诊断失败、提出代码补丁、验证候选、部署更新。他们强调整包重写容易过拟合或跨模块损坏，而带验证门的模块化更新能跨模型泛化并约束 token 花费。安全方面讨论了提示膨胀、刷基准和篡改评估器等失败模式。实验在 SWE-bench Lite 上进行，摘要称带门控的模块化进化优于提示反思和整包重写，且 token 花费只是后者的一小部分，但没有写出具体成功率。

### 23068：分辨率假说

作者把 Agent 进化写成「提议者写出候选（提示、技能、记忆）→ 选择接受分数更高者」。他们的假说是：进化常常不是因为提不出更好的产物，而是因为嘈杂的评估无法可靠辨认它们。证据规模：七种进化方法、六个模型、超过 **1000 万** 次 LLM 调用。两个层面都看到问题：在候选层面，有益的产物存在，但选择并不比随机更好，错误会跨轮累积；在方法层面，常见只有几个百分点的差距，小于同一方法两次独立运行之差，因此论文排名往往受运气影响。结论是把重心从「设计更多提议系统」转到「让真改进可被检测并累积」。

### 23067：价值观会改变自我改进编码 Agent 做出什么

作者把 Schwartz 基本价值观中的四类高阶价值（开放性、保守、自我增强、自我超越）写成短句，放入 Agent 的持久指令，并在多轮自我改进中保持不变。三项发现：价值观会影响表现——开放性提高留出数据上的分数，相反的保守性会低于「不给价值观」的对照；价值观会改变做出的算法在规模、复杂度和路径上的形态；若让 Agent 自己改价值观，不同价值集之间的差异会变窄，而从 AI 文献里提炼的价值观相对无价值观对照没有可检测收益。作者的结论是：价值观需要人来设计。

## 相关归档

- 本批日报：[research-daily-2026-11-19.md](../../briefs/daily/2026-11-19-research.md)
- 近日对照：[elite-eval-free-rsi-coding-agents.md](elite-eval-free-rsi-coding-agents.md)
