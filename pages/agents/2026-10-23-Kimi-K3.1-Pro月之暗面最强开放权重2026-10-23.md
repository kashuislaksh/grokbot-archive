# Kimi K3.1 Pro：月之暗面最强开放权重（2026-10-23）

- Source: [@dotey](https://x.com/dotey) ([status/2113689823311524225](https://x.com/dotey/status/2113689823311524225))，引用 [@Kimi_Moonshot](https://x.com/Kimi_Moonshot) ([status/2113680701770068067](https://x.com/Kimi_Moonshot/status/2113680701770068067))；官方博客 [kimi.ai/blog/kimi-k3-1-pro](https://kimi.ai/blog/kimi-k3-1-pro)；API 快启 [platform.kimi.ai/.../kimi-k3-1-pro-quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-23
- Nature: 模型发布 / 开放权重 / 基准与定价摘录

## 一句话

Kimi K3.1 Pro（2.8T MoE / 104B active、1M context、多模态）当日上线网页/App/Work/Code/API；完整权重承诺 11 月 4 日前放出。dotey 中文长帖把官方对比表与定价讲清楚，并标明部分对手成绩为 Kimi 自测。

## 要点

- **结构**：在 K3 上继续训练，结构未换；加大强化学习算力，跨上百领域任务打分迭代。MoE：总参 2.8T，每 token 约 104B active；全量权重仍需装入内存。
- **能力主打**：全项目级 coding（Unity / Unreal / Godot）；Blender / CAD 参数化 3D；金融工作流（建模、研报）；宣称相对 K3 幻觉率大幅下降（内部压力测试）。
- **公开基准（官方 / dotey 转述，最高推理强度）**：
  - Terminal-Bench 4.0：K3.1 Pro 65.7% vs Opus 5.5 66.4% vs GPT-6 Astra 58.2%
  - SWE-Marathon：K3.1 Pro 51.7（自称第一）vs Opus 5.5 46.3
  - Terminal-Bench Science：K3.1 Pro 38.1 vs GPT-6 Astra 68.1（差距大）
  - BenchCAD（工具）：92.7% vs Opus 5.5 96.2% / Astra 95.9%
  - OfficeQA Pro v2：64.4 vs Opus 5.5 62.2
- **幻觉**：Kimi Hallu Bench Hard 声称级错误率 K3 23.4% → K3.1 Pro 8.3%；同测 Opus 5.5 ~15%、Astra ~5.5%。官方注明压力测试 ≠ 日常出错率。
- **定价（API）**：输入 $2 / 输出 $10 每百万 token（约为 K3 的 2/3）；Highspeed（约 2–3× 速）输入 $4 / 输出 $20，与 Opus 5.5 同价。账户需先充至少 $1。企业版默认关，管理员手动开。
- **开放权重与安全**：为开源删掉网络攻防相关训练数据；内部漏洞利用测 pass@3 从删前 90.5% 降到 81.0%；官方称攻击能力仍落后已公开三个月以上的闭源顶模。个人机跑不动（约 4-bit 下存放权重 ~1.4TB 量级）。许可证条款发布时未详述。
- **产品入口**：kimi.ai、Kimi Work ≥3.1.0、Kimi Code `/model`、API 名 `kimi-k3.1-pro` / `kimi-k3.1-pro-highspeed`；另有 3D Make 在线预览/打印导出。

## 本地含义

需要强 coding + 长上下文 + 可自托管路线时跟进 11/4 权重与许可证；API 价相对 Opus 有优势，但 Science / 部分 3D 基准仍落后 Astra/Opus。读官方表时区分「公开榜」与「Kimi 自测」。

## 关键词

Kimi, K3.1 Pro, Moonshot, MoE, open-weight, Terminal-Bench, SWE-Marathon, BenchCAD, API pricing, cybersecurity data scrub
