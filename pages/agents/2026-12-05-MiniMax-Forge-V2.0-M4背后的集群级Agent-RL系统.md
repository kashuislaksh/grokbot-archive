# MiniMax Forge V2.0：M4 背后的集群级 Agent RL 系统

- Source: [Forge V2.0: Cluster-Scale Agentic RL Systems and Algorithms Behind MiniMax M4](https://www.minimax.io/blog/forge-v2)（2026-12-04，已打开正文；研究博客列表亦标注 2026-12-04）。
- Captured: 2026-12-05 每日科研简报
- Confidence: 架构、吞吐和算法数字均来自已打开的这篇官方博文。本批没有打开配套代码仓库，也没有复现实验。M4 模型卡与评测见既有笔记 [2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md](2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md)。

## 一句话

Forge V2.0 把 MiniMax 的 Agent RL 框架推到 3T 参数、1M 上下文和约 1 万张加速器：用预测式调度、按位对齐的训练–推理栈，以及 Domain-Expert RL + MOPD 的 CISPO 配方，支撑 M4 的后训练。

## 要解决的问题

V1.0（随 M2.5 发布）先打通了黑盒和白盒智能体的端到端 RL。V2.0 面对的是另一档规模：开发期间每天有数十个 Domain-Expert RL 与 Multi-Teacher On-Policy Distillation（MOPD）任务在约 1 万张加速器上并行。作者把目标写成三件事：训练稳定性、RL 在配方和系统两侧的数值正确性，以及每卡的 rollout / 训练吞吐。

整体上仍是 colocated rollout-and-training，并保留 Partial Rollout。新的核心件包括：预测式调度 + Encode–Prefill–Decode（EPD）拆分、把长尾轨迹送到低延迟的 Fast MegaEngine、把 Vision Encoder 拆成推理和训练共享的节点池、把 harness 与任务编排抽到独立框架 AFlow，以及统一的 Checkpoint Service 和可抢占的备用节点池。

## 系统侧的主要做法

AFlow 维护一张覆盖外部 harness 和 sandbox 的全局会话表，用模型预测剩余工具耗时和工具输出长度，每 5 秒报给 Forge。全局 RL 调度器按预填和解码的成本模型，在前瞻窗口里净收益过线时主动切换 P/D 角色。M4 上就地热切换只要 5–10 秒。相对固定 P/D 拆分，有效 rollout 吞吐（单位时间完成的轨迹数）提高 51%；相对滞后的被动切换提高 13%。

长尾方面，Semi-Async 只在训练窗口里留一小片算力给 Fast MegaEngine，让未完成的掉队轨迹继续做工具调用和解码。Fast MegaEngine 为 M4 做了多 batch 常驻 megakernel，并融合稀疏注意力、MoE 和 DSpark 投机解码。在 DSpark 接受长度为 5 时，单请求超过 835 tok/s，32 并发合计 4,550 tok/s；生产长程智能体负载上，长尾推理时间约降 60%，端到端 rollout 加快 1.2×–1.3×。

MOPD 一次运行可能有 40 多个领域专家同时打分。Checkpoint Service 事先把权重预热进分布式内存，切换时经 RDMA 拉分片；又因专家都从同源 checkpoint 微调，差量稀疏，压缩后只占完整 checkpoint 的 1%–10%，3T 模型专家切换延迟低于 10 秒。常规模式按队列深度切换，一旦训练 batch 被少数未打分轨迹挡住，就改成抢占式清空 FIFO 窗口头部。

训练和推理的前向输出分布在生产配置下按位对齐：先做 batch invariance，再逐模块对齐量化器和核。原则是优先保住 rollout 性能。对齐相对未对齐的效率比为：训练 87.50%、推理 97.25%、端到端 95.64%。Tree-MSA 把一条轨迹的各分支合成前缀树，按重路径优先展平；在已经有 V1 前缀合并的 AutomationBench 上，奖励曲线与基线一致，后期单步训练加速达到 1.77×。Rollout 记下的专家路由直接驱动下一步的 EPLB：训练侧做跨节点 Expert Shuffle 和节点内临时复制，推理侧随权重同步重排。相对无 EPLB 基线，训练效率约提高 15%，Decode 吞吐提高 18%，小 EP 配置下 Prefill 提高 6%。

M4 的草稿模型 DSpark 若在 RL 中冻结，Coding RL 上期望接受长度会从前期 10 步均值 4.42 滑到后期 4.23；朴素在线共训几乎没有挡住这一漂移。Rollout Anchor Replay 只在真实被拒绝后的锚点上训练草稿，把 EAL 锁在 4.4 到 4.6。若 ViT 在 RL 中冻结且预处理按位对齐，训练可复用 rollout 已算好的嵌入，多模态 RL 吞吐提高 5%–10%。

容错上，每轮结束异步快照，回滚最多一轮；推理实例把当前步权重的 HBM 句柄交给本地 holder，进程崩溃后大约 7 秒原地恢复，端到端（含检测）不到一分钟，sandbox 连接和已生成前缀保留。备用节点平时当低优先级 rollout 跑，并把主机内存和 SSD 贡献给全局存储池，故障时再加入目标任务。

AFlow 通过兼容 OpenAI / Anthropic 的 Inference Gateway 接入外部 harness，无需改 harness 代码，并自动把可训练轮次与压缩、摘要一类旁路调用分开。M4 期间同时训过 Claude Code、Codex、OpenCode、MiniMax Code 等，日常生产跑过 40 多组 harness-任务组合和数百万个 sandbox。

## 算法与数值配方

后训练仍是两阶段：从共享 SFT checkpoint 出发，各轨道并行训练领域专家（多数做领域 RL，部分垂直领域混用 RFT 或 SFT），再经 MOPD 合并。技术报告里最终交付的是 28 个专家，但中途训练、替换和合并过更多。两边都用 CISPO；MOPD 把优势换成裁剪后的专家–学生 log-prob 差，只在学生采样到的 token 上做监督。因为不必做任务级奖励校验，超过 97% 的生成 token 进入有效梯度。

只惩罚思维长度会诱发 reward hacking：模型把单轮思考切短，再靠更多工具轮补上。他们改成对思维长度和交互轮次一起、相对组内低分位数惩罚，并让最大惩罚小于正负奖励差，以免翻转样本排序。结果是单轮更完整、总轮次明显下降，DeepSWE v1.1 各 effort 档通过率提高，输出 token 大约只用原来的 80%。

长上下文专家（192K 甚至 512K）若一开始就跑全长 MOPD，前半段的小偏差会把后半段推离专家熟悉的状态分布。Staged Horizon Expansion 先在 32K 左右的短前缀上训，需要时再扩到 64K 或 128K。在 DeepSWE v1.1、ProgramBench 和 AutomationBench 上，前缀阶段用全长 10%–15% 的加速器时间就能补上对专家差距的 80% 以上，再扩窗口用不到 40% 的算力即可达到或略超专家上限；从一开始跑全长，即使用掉 2.5 倍以上算力（文中写保守估计）仍落后。

精度方面，从 1M 上下文的 mid-training 起做量化感知训练：routed MoE 专家和 MSA2 indexer 的 Q/K 用 block-scaled FP4，注意力投影、共享专家和 MSA2 主分支用 FP8，反向用反量化 BF16 GEMM。若从小学习率、已量化权重冷启动，单步 FP32 更新小于半个 NVFP4 量化箱，384 个 routed 专家的 4-bit 码字几乎不翻转。修复是从高精度 SFT master 初始化，并在向 rollout 同步时用随机舍入。优化器是 2D 主干矩阵用 Muon，Embedding、Norm 和 LM Head 用 AdamW。AdamW 的 \(\varepsilon\) 从预训练/SFT 常用的 \(10^{-15}\) 提到约 \(1\times 10^{-7}\)，以避免未采样的约 20 万词表行把残差放大成有效步长；Muon 动量从 0.95 降到 0.80，稳态专家–学生 logprob 差距从 \(-0.060\) 收到 \(-0.048\)。博文在这一节之后结束，没有另写总结段。

## 限度

数字全部来自 MiniMax 自家生产负载和内部基准（AutomationBench、DeepSWE v1.1、ProgramBench、Coding RL 等），本批未独立复核。M4 的对外评测数字以 [2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md](2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md) 为准。AFlow 支持的第三方 harness 名称是博文自述，不代表这些产品官方参与了训练。

## 相关归档

- M4 模型发布：[2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md](2026-12-04-Also-seen-Vercel-AI-Gateway更新写M4已上架.md)
- 当日汇总：[research-daily-2026-12-05.md](../../briefs/daily/2026-12-05-research.md)
