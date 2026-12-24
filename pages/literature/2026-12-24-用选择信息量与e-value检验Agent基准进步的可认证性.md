# Agent 基准的进步有多少可被严格认证？选择信息量与 e-value 审计

- Source: arXiv [2612.36344](https://arxiv.org/abs/2612.36344)（How Much of Agent-Benchmark Progress Is Certifiable?；列于 arXiv **Wednesday, 23 December 2026** 场，cs.AI / stat.ML；开源代码见 [certifiable-agent-progress](https://github.com/ChatterjeeAyan/certifiable-agent-progress)）
- Captured: 2026-12-24 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

将榜单调优与模型筛选量化为选择比特数 $b$，给出在 $n$ 个环境上认证 Agent 基准真实提升的精确下界，并用该工具审计 SWE-bench Verified、SWE-bench Multilingual 与 ALFWorld。

## 摘要中的要点（作者自报）

- **理论界限**：基准分数同时用于「建系统」和「发榜单」，因此报告收益本质上是选择后的收益。在 $n$ 个环境与 $b$ bits 选择信息下，若每个环境都呈正收益，可严格认证的最小增益精确为 $c(2^{(b+log_2(1/delta))/n}-1)$（$c$ 为单环境最大可能损失），由乘积 **e-value** 达到且任何有效认证器都无法绕开 $b/n$ 项。
- **SWE-bench 审计结论**：
  - **SWE-bench Verified** 最高分累计上涨 74.8 分：对「同环境新任务」严格成立（15.0 bits 公开提交对比下保底 **61.9 分**，100 bits 下仍保底 35.3 分），但**相邻榜首记录在 15.0 bits 下无法区分**。
  - 若要外推到「**新代码仓库**」，Verified 仅含 **12 个仓库**，最多只能承受 **7.7 bits** 的选择预算；相比之下 **SWE-bench Multilingual（41 个仓库）** 对新仓库可认证所有 ≥25 分的提升（91 组模型对中有 11 组通过）。
- **ALFWorld 预注册实验**：在 72 个场景中，22–32 分的大幅提升全部 6 次通过认证并在封存场景成立，但约 10 分的小幅提升未通过；探索性分析表明，把同样 72 个任务分散到更多环境场景中，可认证比例可从 **0%** 提升至约 **70%**。

## 为何值得记

为 Agent 评测基准设计给出清晰统计指导：刷榜时代，**增加独立环境/仓库数量 $n$** 比在同一批仓库里堆更多题目更能防止过拟合榜单、提高进步的可认证性。
