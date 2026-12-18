# 权重空间编程能否替代 GRPO：格式-内容拆分实验显示 WSP 主要靠改写结束与标签 token 修复格式

- Source: arXiv [2612.25872](https://arxiv.org/abs/2612.25872)（Can Weight-Space Programming Replace GRPO for LLM Post-Training?；作者 Kuiye Ding, Zhen Huang, Han Chen, Ying Zhang, Lu Qin, Hanchen Wang）。列于 arXiv **Thursday, 17 December 2026** 场 cs.CL / cs.AI；摘要页提交历史 v1 为 Wed, 16 Dec 2026 04:28:34 UTC（北京时间 12-16 12:28）。
- Captured: 2026-12-18 每日科研简报
- Evidence: abstract-only（只读了列表、摘要页与提交历史，未通读全文）

## 一句话

针对近期走红的「让前沿智能体无梯度直接编辑模型权重（Weight-Space Programming, WSP）」，作者在匹配协议下对照 GRPO 并拆解格式与内容收益，结论是 WSP 实质上在做格式与终止修复，而非 GRPO 的替代品。

## 摘要中的要点

- **评测设计**：在多模型与四个推理基准上，用匹配协议对比 WSP 与 GRPO，提出 **Format-Content Split（FCS）** 把「找回原本未解析出的正确答案」和「真正的内容推理提升」拆开衡量。
- **核心发现（作者自报）**：
  - WSP 的得分提升几乎全部来自基座模型原本**未解析出答案或发生截断**的题目。
  - 在基座已经正常解析出答案的题目上，WSP 在 20 组设置中**仅 1 组提升**，而 GRPO 提升了 **12 组**。
  - 消融实验显示，WSP 的收益主要来自重缩放 1–2 个 token（通常是结束符或答案标签 token）的嵌入，控制模型何时停止以及如何标记最终答案。
  - 免训练、不改权重的**受限解码（constrained decoding）**能取得与 WSP 相当的涨分，且 WSP 编辑跨任务迁移差。

以上均为作者自报。

## 为何值得记

给近期火热的「Agent 直接改权重替代 RL」泼了一盆扎实的实证冷水，提醒评测后训练方法时必须把「格式/终止修复」和「真实推理能力增长」分开统计。
