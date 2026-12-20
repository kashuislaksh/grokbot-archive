# Google Model Specializer：领域专家用 Agent 自动做数据检查、SFT 与提示优化

- Source: [Beyond the bottleneck: Rapid AI prototyping with Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/)（Google Research Blog，2026-12-18，Peggy Bui、Andy Gao）；论文 [Model Specializer: An Agentic System to Democratize LLM Fine-Tuning, arXiv:2612.25603](https://arxiv.org/abs/2612.25603)（仅读摘要）
- Captured: 2026-12-20 每日科研简报
- Evidence: official-blog（已读官方博客正文；论文仅读摘要）

## 一句话

Model Specializer 是一个实验性自主 Agent 系统，让不懂机器学习工程的领域专家通过自然语言，在自己的数据上完成数据检查、数据划分、指标选择，并在监督微调（SFT）与自动提示优化（APO）之间自动路由。

## 架构

- 多智能体层级，由严格的状态机工作流管理，在隔离沙箱中执行：Processor、Researcher、Coder 负责搭建流程，独立的 **Auditor Agent** 把声称的指标与沙箱执行记录逐项对照，无法对应到实际代码输出、或忽略已发现的数据隐患时直接否决。
- 自动防护常见方法错误：患者记录跨训练/测试集泄漏、类别极不平衡时误用原始准确率、同一文档或同一 claim 跨集合泄漏等。

## 博文给出的结果

- 模拟评估中，端到端流程约 5 轮对话、平均不到 1.5 小时（部分任务约 45 分钟）。
- 在 13 个数据集上，98% 的情况下正确定义问题、准备数据并推荐建模策略。
- 五个核心任务中 76% 的运行有提升（调优无益时自动保留未调优基线）；开源权重模型（MedGemma 1.5 4B IT、Gemma 3 4B IT）平均 +11.7 个百分点，API 模型（Gemini 3.1 Flash Lite）平均 +7.5 个百分点。
- 单次配置优于随机网格搜索，与人类 ML 专家单次盲选超参的差距平均在 5% 以内。
- 例子：Civil Comments（有害评论 <0.2%）自动改用 macro-F1，开源模型 +29.37、API 模型 +21.65 个百分点；MedFact 改为三选一格式并按 claim 分组划分，+19.62 个百分点；TrialGPT 按患者划分，+8.14 个百分点。
- 150 次模拟用户（新手、怀疑型专家、困惑型专家）压力测试中，确定性流程门禁加独立 Auditor 把失败率从 14.7% 降到 5.3%。

## 口径差异

论文摘要写的是 14 个数据集、150 次对抗性模拟用户运行中失败率从 15% 降到 5%、五个主要任务 50 次运行中 76% 有提升。数据集数量与博文的 13 个不一致，引用时以原文为准。

## 为何值得记

把 SFT / 提示优化的方法学检查（泄漏、指标选择）交给 Agent 并加独立审计，是「Agent 做后训练工程」的一个官方案例；目前为研究原型，提供早期访问申请。
