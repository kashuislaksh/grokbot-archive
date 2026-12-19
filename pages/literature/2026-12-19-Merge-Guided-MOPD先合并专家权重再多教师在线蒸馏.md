# Merge-Guided MOPD：先合并专家权重再做多教师在线蒸馏，收敛提速 4–8 倍且恢复率达 100%+

- Source: arXiv [2612.28478](https://arxiv.org/abs/2612.28478)（Merge Once, Then Distill: Rethinking When to Use Expert Weights in Multi-Teacher On-Policy Distillation；作者 Yongxian Wei, Jiafei Lyu, Saiyong Yang, Chun Yuan, Li Shen）。列于 arXiv **Friday, 18 December 2026** 场 cs.AI。
- Captured: 2026-12-19 每日科研简报
- Evidence: abstract-only（仅读列表与摘要页，未通读 PDF 全文）

## 一句话

多教师在线蒸馏（MOPD）通常从 SFT 模型冷启动，收敛慢且难完全恢复各领域专家能力；本文先合并专家权重作为学生初始化并复用作在线参考，仅 25 步就跑赢全量训练基线，最终平均恢复率突破 99.9%–102.5%。

## 摘要中的要点（作者自报）

- **关键观察**：若先对多领域专家做强权重合并（weight merge）作为学生初始点，普通 MOPD 只需极少步数即可超越从 SFT 起步的完整训练基线；但强初始化带来新问题——当合并后的学生在某些题上已追平或超过单个教师时，直接模仿教师会给正确回答打负优势（negative advantages），反而侵蚀已有优势。
- **方法（Merge-Guided MOPD）**：以合并模型初始化学生，并在训练中复用该合并模型作为在线参考（online reference），结合三项设计：① 融合合并模型 token 偏好的领域代理教师；② 保留专家停机行为的 stopping correction；③ 对已验证正确的学生回答做选择性降权，减少误罚。
- **实验结果**：在 **SmolLM3-3B** 与 **Qwen3-4B** 上，从强合并起步仅 **25 步**普通 MOPD 即超越全量训练的 Open-MOPD（**8×** 步数加速）与 IM-MOPD（**4×** 步数加速）；完整的 Merge-Guided MOPD 达到 **102.49%** 与 **99.96%** 的最终平均专家恢复率，分别领先 Open-MOPD 与 IM-MOPD **14.31** 和 **11.02** 个百分点。

## 为何值得记

多领域专家蒸馏合并（MOPD）已成为当前大模型后训练整合数学/代码/通用能力的标配环节（如 MiniMax-M4、Nibbling 等均采用）；「先 Merge 初始化 + 防负优势倒退」是一个清晰可落地的训练提速技巧。
