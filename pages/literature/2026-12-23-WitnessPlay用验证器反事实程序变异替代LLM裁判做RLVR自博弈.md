# WitnessPlay：用可执行验证器的反事实程序变异替代前沿 LLM 裁判做 RLVR 自博弈

- Source: arXiv [2612.32032](https://arxiv.org/abs/2612.32032)（WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR；Swapnil Parekh；Submitted 2026-12-19，列于 arXiv **Tuesday, 22 December 2026** 场）
- Captured: 2026-12-23 每日科研简报
- Evidence: abstract-only（仅读摘要页，未通读 PDF 全文）

## 一句话

作者发现前沿自然语言 LLM 裁判在复杂真实规则下的错因归因会断崖式退化，遂提出 WitnessPlay，通过对可执行验证器做反事实程序变异来自动定位模型推理盲点并合成 RLVR 自博弈课程。

## 摘要中的要点（作者自报）

- **诊断瓶颈**：在 8 个基准设置上评测自然语言错误归因，GPT-5.1 与 Claude Sonnet 4.6 在简单合成 schema 上可达 93%–94% 一致率，但在复杂真实规则下即使看到完整思维链也会跌至 **16%–57%**。
- **方法（Autonomous WitnessPlay）**：优化器无关的自博弈框架，不依赖散文式 LLM 裁判或人工缺陷库。从空缺陷库起步，在可执行验证器内部切换语义开关做反事实程序变异，找出能复现模型错答的规则扰动；用含失误项的混合模型估计预测性故障概率，再在未见规格上直接合成标签均衡的新任务，无需在线筛选。
- **实验结果**：覆盖 5 个规则推理领域、Qwen3 与 DeepSeek-R1-Llama 两个模型家族、直接回答与 CoT 两种模式，共训练 **185 个开源权重策略**。在 6 项真实世界设置上平均准确率从 **69.2% 提升至 81.5%**（延长推理可达 **93.3%**），超越前沿 LLM 裁判引导的课程，在所有设置下降低 rollout 浪费，并诱发出可验证的推理中途自我纠错。

## 为何值得记

切中 RLVR 数据枯竭与 LLM-as-a-Judge 归因失真两大痛点：只要环境具备可执行验证器，就能用程序级反事实变异替代自然语言裁判来闭环构造高信息量难题。
