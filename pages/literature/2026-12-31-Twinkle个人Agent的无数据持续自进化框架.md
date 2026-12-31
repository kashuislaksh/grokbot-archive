# Twinkle：个人 Agent 的无数据持续自进化（Agentic RSI）框架

- Source: arXiv [2612.46397](https://arxiv.org/abs/2612.46397)（cs.AI，2026-12-29 提交，2026-12-30 挂牌）；开源代码 [GitHub: modelscope/twinkle](https://github.com/modelscope/twinkle)
- Captured: 2026-12-31 08:42（北京时间）
- Evidence: abstract-only
- Authors: Junming Liu, Zhicheng Zhang, Gongsheng Li, Yuze Zhao, Yingda Chen

## 一句话结论

提出并开源面向个人 Agent 的无标注数据递归自改进（data-free agentic RSI）框架 **Twinkle**：单一共享策略在隔离、带工具的可执行环境中同时扮演命题者与求解者，配合知识树课程覆盖与局部嵌入种子采样抑制「知识偏好坍缩」，无需人工题库即可让 Qwen3 Instruct 三个尺寸在 10 项基准均涨分（4B 全 10 项均涨，均值 **+1.73 pt**），并在 100 名用户历史微调上取得均值 **+3.33 pt** 的配对增益。

## 核心方法（据摘要）

1. **单策略双角色自博弈**：共享策略在带工具的隔离可执行环境中交替担任 proposer（出题/造验证）与 solver（解题），降低为个人 Agent 人工编写任务与验证器的成本。
2. **反坍缩覆盖课程**：为避免自主探索反复停留在模型熟悉主题（knowledge preference），引入基于知识树的覆盖导向课程初始化、局部嵌入空间种子采样以及用户提供上下文。
3. **参数化记忆模块（Memory Pendant）**：探索性引入通过学习型 token 级路由器耦合的参数化记忆模块，并在报告中记录了历史训练失败案例、参数化记忆权衡以及端到端工程审计（`pr-world-smoke-3`）。

## 主要结果（据摘要）

- 无需人工标注题解集，自进化后的 Qwen3 Instruct 三个尺寸在 10 项推理、知识与代码基准上均取得更高平均分；其中 **4B** 模型在全部 10 项基准上均实现提升，平均 **+1.73 个百分点**。
- 在衍生自 PersonalWAB 的四选一预测任务中，在其他用户上训练的共享适配器可提升同用户上下文准确率；按每位用户自身历史单独微调在 **100 名用户**上取得 **+3.33 个百分点**的平均配对增益。

## 局限与后续验证点

- 当前为 `abstract-only` 初筛，建议关注正文第 21 页技术报告中关于失败案例与 Memory Pendant 权衡的具体细节，以及 Twinkle 开源仓库的实际可复现性。
