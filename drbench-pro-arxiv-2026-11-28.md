# DRBench Pro：面向专业深度研究智能体的知识覆盖基准（arXiv:2611.34852）

- Source: [DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents](https://arxiv.org/abs/2611.34852)（Han Huang、Yuchen Yan、Xingyu Wu、Yijun Li、Chao Deng、Jie Liu、Jin Ma、Yongliang Shen；arXiv 周四 2026-11-26 新稿，Submitted 25 Nov 2026。本批打开了摘要页，未打开 PDF。摘要 comment 给出项目页 https://zjureal.com/DRBenchPro/ 与代码 https://github.com/ZJU-REAL/DRBenchPro ，本批未打开）
- Captured: 2026-11-28 每日科研简报
- Confidence: 题目规模、量规数量和最高覆盖率来自已打开的摘要。摘要未点名「表现最好的智能体」是哪一个，也未给出 16 个系统的分项表。整体覆盖是广度与深度的几何平均。昨日周四场未展开，故补记。

## 一句话

现有深度研究基准多半打报告质量；DRBench Pro 把「报告覆盖了哪些研究方向、挖得有多深」当成主评测目标。

## 设定与主要数字

- 用 Wikipedia 自动建造本地知识树，再从子图生成研究问题和有证据支撑的量规；每条量规对应树中的一条关系，从而保留被评知识的结构。智能体只拿到研究问题本身。
- 广度按主要研究方向算，深度按相关知识链算，二者几何平均作为整体覆盖。
- 基准包含 **144** 题，覆盖 **24** 个领域，共 **44,102** 条量规。
- 评了 **16** 个深度研究智能体，广度和深度上各有长短；表现最好的整体覆盖为 **57.04%**。
- 摘要称量规判定与人工标注接近，且智能体排名在所试的度量配置下保持稳定。
