# Agent 使用实践清单

- Source:
  - [@dotey 多 Loop / Agent Manager](https://x.com/dotey/status/2115162837844889943)
  - [@dotey 培养 Agent KPI](https://x.com/dotey/status/2115175958768488768)
  - [@Stephan_Talk 多 Agent 管理经验](https://x.com/Stephan_Talk/status/2115275382303953140)（[@dotey RT](https://x.com/dotey/status/2115275551208284204)）
  - [@dotey AGENTS.md worktree 不遗留](https://x.com/dotey/status/2115314783503196605)
  - [JimLiu/baocut AGENTS.md](https://github.com/JimLiu/baocut/blob/main/AGENTS.md)
- Related notes: `dotey-multi-loop-agent-manager.md`, `agents-md-worktree-cleanup.md`, `manus-ai-native-org-transformation.md`
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-28
- Confidence: 实践归纳（自 @dotey / Stephan / baocut 线程 + 本对话蒸馏；非产品公告）

## 一句话

把「管一堆 Agent」当成常态：任务粒度控在小时级、并行约 3–4 窗、前期对齐 + 端到端验收、用 AGENTS.md / Skill / 知识库培养 Agent，并写死 worktree 用完即清。

## 实践清单

### 1. 角色：人从 IC → Manager of Agents

- [ ] 拆任务、对齐预期、提供支持、验收结果、合并产出、为结果背锅
- [ ] 不是甩手掌柜：Agent 异步跑，人持续分派与验证
- [ ] 注意力稀缺 + Agent 耗时长 → 必须并行，而不是单线程干等

### 2. 任务粒度：小时级最舒服

- [ ] 默认按**一下午 / 一晚上**量级拆（小时级）
- [ ] **勿**切到几分钟级——上下文切换会把自己切晕
- [ ] **勿**默认按「整天」扔出去——天级任务易跑歪、幻觉与压缩放大；必要时可作上限，但不是默认
- [ ] 设计与调研多花时间，跑起来后少微操

### 3. 并行节奏：约 3–4 个窗口

- [ ] 同时开约 **3–4** 个 Agent 窗口（与当前长程能力绑定；将来若按天稳定交付可放大）
- [ ] 异步通知到达后：先做完手头检查点，再切过去——别一完成就打断自己
- [ ] Agent 可以挂起等你；人只在当前「线程」阶段性事务做完才切注意力

### 4. 前期对齐 + 中间里程碑

- [ ] 开工前：Plan / 文档 / 原型对齐共识，再放跑
- [ ] 中间设小里程碑，不要等到 deadline 才第一次看
- [ ] 与预期不一致时尽早人工介入，小改比重开便宜

### 5. 验收：端到端证据 > 绿单测

- [ ] 给 Agent **明确验收标准** + 可调用的检验工具
- [ ] 要端到端证据（录屏、产物、形式化证明等），「多少单测绿了」说明不了质量甚至 spec 遵从度
- [ ] 有标准与工具时，Agent 可自我纠错、自我修正；对不齐再人工介入

### 6. 培养 Agent（对应「培养人」KPI）

- [ ] 沉淀知识库与可复用 Skill
- [ ] 持续优化 **AGENTS.md**（项目约定、完成门、清理规则）
- [ ] 把「Agent 理解项目 / 执行特定任务更快」当成管理指标，而不只看单次交付

### 7. Worktree 不遗留（写进 AGENTS.md）

- [ ] 任务完成 = 必须删该 worktree **及其分支**；专用 cargo / build target 一并删
- [ ] 删除前二选一：已合并进 `main`；或不合并 → 提交未提交改动 → 打 `archive/<worktree名>` tag → `git worktree remove` + `git branch -D`
- [ ] 编排会话负责收尾它派生的 subagent worktree
- [ ] 确需保留（待裁决 / 冲突）须在最终回复**点名路径与原因**，不得默默留下
- [ ] 参考：baocut AGENTS.md「强制完成门」写法

### 8. 犯错成本与介入常态

- [ ] Agent 犯错成本多为小时级，多数小改即可，不必推倒重来
- [ ] 频繁介入、耗注意力是当 Manager 的代价——接受并优化流程，而不是退回单线程

## 我们怎么用

本清单是改善自身 Agent 运行方式的**现行标准**：开多 loop、写 AGENTS.md、设验收时对照勾选。之后 digest 若出现新的实践要点（新 KPI、新清理规则、新并行上限等），再回写本文件，而不是另起散记。

## 关键词

Agent Manager, 多 Loop, AGENTS.md, worktree, 小时级任务, 端到端验收, Skill, 培养 Agent
