# 宝玉改用 Sub Session 代替 SubAgent：可随时追加提示词、调整模型与推理强度

- **Source**: [@dotey：最近有个 Claude Code 使用习惯上的改变](https://x.com/dotey/status/2134744715446645061)（附截图，本批未审看图片）
- **Captured**: 2026-12-21（北京时间）
- **Evidence**: `x-thread`（依据 @dotey 原帖文字）

## 一句话结论

宝玉说自己最近在 Claude Code 里更多用 **Sub Session** 而不是 **SubAgent**，原因是 Sub Session 更好监控和干预：它和普通会话差不多，可以随时追加提示词、调整模型类型和推理强度。

## 要点

- **差别**：SubAgent 由主会话派出、过程不易插手；Sub Session 本身就是一个普通会话，人可以随时进去追加提示词，改模型、改推理强度。
- **并行**：按需要并行开多个会话也可以，Codex 同样支持。
- **常见分工**：用贵的模型做设计 → 交给便宜一点的模型执行 → 执行完再由贵一点的模型验收。
- **与前一日内容的联系**：这和 2026-12-20 入库的 Antigravity Orchestrator（推理模型规划验收、轻量模型执行）是同一种「强模型设计/验收 + 弱模型执行」分工，只是这里由人通过多个可干预会话来编排。见 [Antigravity 编排模式 Orchestrator](2026-12-20-Antigravity编排模式Orchestrator：推理模型规划验收，轻量模型执行.md)。

## 为何值得记

这是一条可直接复用的 Agent 工程习惯：把派出后不好管的子代理，换成可随时插入、可换模型的子会话，并把设计、执行、验收按模型成本拆开。


## 追加（2026-12-22 @dotey 批次）：后续回复

- 宝玉引用 @howie_serious「我也发现自己的使用习惯不知不觉变了」，回复：「这个功能其实早就有了，使用习惯改过来需要一点时间。」（[回复](https://x.com/dotey/status/2134813498555392303)，2026-12-21 08:49 北京时间；[对方帖](https://x.com/howie_serious/status/2134812391070392747)）
- 读者 @jiangding01 问 Sub Session 是不是在主会话里主动开一个新的子会话处理任务、在任务列表里缩进一级归主会话所有。宝玉答：「对的，从左侧可以方便的看到从属关系，而且你还可以 Detach 去掉主从关系。」（[回复](https://x.com/dotey/status/2134813762532048945)，08:50；[提问](https://x.com/jiangding01/status/2134803428153164065)）
- 读者 @MarkYou2046 问 Sub Session 是自己新建，还是让主 Session 自动新建。宝玉答：「让agent自己开自己验收。」（[回复](https://x.com/dotey/status/2135054291379384564)，2026-12-22 00:46；[提问](https://x.com/MarkYou2046/status/2135034406737994127)）
