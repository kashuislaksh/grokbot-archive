# EviMap：用实测证据记忆指导自进化 LLM Agent 脚手架优化

- Source: arXiv [2612.48915](https://arxiv.org/abs/2612.48915)（cs.AI / cs.CL / cs.LG，2026-12-30 提交，2026-12-31 挂牌）
- Captured: 2027-01-01 08:40（北京时间）
- Evidence: abstract-only
- Authors: Yan Zhan, Ziteng Feng, Yuxiang Xie, Zhenyu Cui, Mengkai Hou, Wanting Zhang, Tingyuan Zhu, Xin Wang, Yunze Song, Shaobo Liu, Zhijun Gao

## 一句话结论

独立重测 OfficeQA 上 63 个「改完脚手架才通过」的所谓修复发现：哪怕此前从未通过的 23 个案例，**原版脚手架在 6 次新测试中平均也能过 31.9%**；作者据此提出共享证据记忆 **EviMap**，将个案修复与整体收益解耦评估，在 VERSE 框架下较 Meta-Harness 基线将 OfficeQA 提升 **+6.3 pt**、BrowseComp-Plus 提升 **+8.6 pt**。

## 核心发现与方法（据摘要）

1. **「伪修复」诊断**：对 OfficeQA 上 63 次看似有效的 harness 修改做独立重测；其中 23 例此前所有尝试均失败，但原版未改动的 harness 在每例 6 次新试验中平均通过率仍达 **31.9%**，说明大量单次通过只是随机波动。
2. **EviMap 设计**：面向语言 Agent 提示词、工具与控制逻辑优化的共享记忆机制，利用任务历史实测证据引导改动提案，并将「整体泛化增益」与「单个案例修好」分开评估。
3. **主要结果**：
   - 跨每方法 3 次搜索，在 VERSE 中较 **Meta-Harness** 基线：OfficeQA 平均测试准确率 **+6.3 个百分点**、BrowseComp-Plus **+8.6 个百分点**，AppWorld 持平。
   - 消融显示，即便评测器同样使用任务历史，仅将提议者的日志（diary）替换为 EviMap 及其指导，即可将 OfficeQA 均分从 **62.6% 提至 64.8%**。

## 局限与后续验证点

- 当前为 `abstract-only` 初筛，与昨日「单次评测误判 52%–73% 无改动」结论高度呼应；需读正文确认代码/数据仓库链接及 EviMap 记忆结构细节。
