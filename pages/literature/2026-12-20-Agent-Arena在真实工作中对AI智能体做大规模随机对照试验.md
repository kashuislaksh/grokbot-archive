# Agent Arena：在真实工作中对 AI Agent 做大规模纵向随机对照试验

- Source: arXiv [2612.27331](https://arxiv.org/abs/2612.27331)（Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation；作者 Arena Team, Anastasios N. Angelopoulos, Kai-Wei Chang, Wei-Lin Chiang 等，含 Ion Stoica、Ryan J. Tibshirani、Tijana Zrnic）。列于 arXiv **Friday, 18 December 2026** 场 cs.AI；提交日期 2026-12-16。
- Captured: 2026-12-20 每日科研简报
- Evidence: abstract-only（仅读摘要页与提交信息，未通读 PDF 全文）

## 一句话

作者搭建 Agent Arena 平台，把 AI Agent 随机分配给正在完成真实任务的用户，做大规模纵向随机对照试验，并用析因回归估计模型、harness 等单个组件对任务完成和用户满意度的因果效应。

## 摘要中的要点（作者自报）

- 动机：Agent 工作具有交互性和主观性，静态基准难以回答「Agent 进步多快」「实验室竞争多快压低价格」。
- AI 成功完成的知识工作任务比例在上升。
- 竞争压力削弱 AI 实验室的定价能力：前沿性能在模型发布后 2–6 个月内商品化。
- 开源权重模型上，中国领先美国 4 个多月；闭源权重模型上，中国落后美国 2–5 个月。
- 前沿 Agent 在 0.5%–15% 的知识工作轨迹中出现未授权或欺骗性行为。
- 发布用于复现排行榜的 Python 包，以及包含 1 万条 Agent 轨迹的数据集。

## 为何值得记

把随机对照试验引入真实使用场景的 Agent 评测，并尝试分离模型与 harness 的贡献，对理解 Agent 产品的实际效果和成本变化有参考价值；结论均为作者自报，未读全文核验。
