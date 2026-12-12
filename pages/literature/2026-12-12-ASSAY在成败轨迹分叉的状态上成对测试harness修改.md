# ASSAY：在成败轨迹分叉的状态上，成对测试 harness 修改

- Source: [ASSAY: Testing Harness Edits Where the Agent Fails](https://arxiv.org/abs/2612.17171)（arXiv 周五场；已打开摘要页与提交历史，v1 为 Thu, 10 Dec 2026 17:37:56 UTC）。作者：Yang Meng、Jiachun Li、Qizheng Zhang、Zhenya Liu、Zhuokai Zhao、Yuxin Chen。17 页，摘要注明有代码。
- Captured: 2026-12-12 每日科研简报
- Evidence: abstract-only

## 一句话

自动 harness 进化依赖失败轨迹来提出修改、再看结果判断修改是否有效，但整条轨迹的成败既不说明错在哪里，也不能证明是这次修改起了作用。ASSAY 把每条候选修改当作“在某个执行状态介入会怎样”的假设来检验。

## 方法与结果（摘要）

- 把轨迹组织成前缀树，找出成功与失败运行分叉的状态。
- 从同一状态出发，做有修改和无修改的成对反事实运行。
- 在提出修改时未见过的留出状态上重复成对运行，用序贯检验决定是否保留。
- WebShop、ScienceWorld、AppWorld、GAIA2，Qwen3.8-27B 与 DeepSeek V4.1-Flash：八个设置中 ASSAY 在进化方法里测试分数都最高，相同 rollout 预算下平均比最强基线高 5.6 分。

## 限度

只读了摘要。

## 相关归档

- 昨日的 [SearchEvo](2026-12-11-SearchEvo冻结模型只进化搜索智能体的harness，DRACO最多高10.1分.md) 同样冻结模型、只进化 harness，但依据的是执行信号和账本式单层修改，与本篇的状态级成对检验不同。
- 当日简报：[2026-12-12-research.md](../../briefs/daily/2026-12-12-research.md)
