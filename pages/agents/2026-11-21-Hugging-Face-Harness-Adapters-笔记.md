# Hugging Face Harness Adapters：在真实 Agent 循环里为指定 harness 训练 LoRA

- 来源：[Introducing harness adapters: adapt your favorite model to your harness to improve performance and cost](https://huggingface.co/blog/harness-adapters-at-scale)（页面标注 Published November 20, 2026；署名 Lewis Tunstall，博文列表还列出 ybelkada、burtenshaw、SaylorTwift、lysandre 等；已打开正文）
- 产物合集：[harness-hub/qwen38-27b-harness-adapters](https://huggingface.co/collections/harness-hub/qwen38-27b-harness-adapters)；轨迹桶：[harness-hub/harness-adapters-trajectories](https://huggingface.co/buckets/harness-hub/harness-adapters-trajectories)
- Captured: 2026-11-21 每日科研简报
- Confidence: 分数、p 值和效率数字均来自这篇官方博文，属作者自评；本批未打开评测轨迹或独立复现。

## 一句话

冻结 Qwen3.8-27B 的权重，在 pi、Hermes Agent、OpenCode 里用 GRPO 各训一个 LoRA，也可合并成一个 super-adapter：在自己的 harness 和两项编码基准上同时提高 pass@1、减少工具调用；换到另一套 agent loop 和业务自动化题时，增益基本消失。

## 做法

- 与常见「在训练框架里重写一层 AgentLoop」不同，这里让目标 harness 按上线时的方式跑，通过 proxy 记录它实际产生的 token 再交给训练器。最终镜像里的版本是 Pi 1.5.2、OpenCode 2.2.7、Hermes Agent v0.22.6。
- 训练用 TRL 的 `AsyncGRPOTrainer`、OpenEnv 与 Harbor，数据和 rollout 走 Hugging Face Jobs。
- 任务来自 SWE-smith、SWE-Gym/TaskTrove，以及 Repo2RLEnv 的 Tasksmith；先用 `openenv validate` 做语义和可复现检查，再用基座模型筛掉「每次都对或每次都错」、对 GRPO 没有学习信号的题。
- 三个专项 LoRA 之外，还把它们合成一个不变即可在三个 harness 下运行的 super-adapter。训练过程中用 safeagents 插件检查工具调用：三次训练一共检查了 **130 万** 次，拦截 **647** 次。累计训练 **598** 步、**78,114** 条样本、**1.67 亿** token。

## 文中给出的结果

- 介绍里的对比：Qwen3.8-27B 在 pi + Terminal-Bench 2.1 上为 **39%**、平均每题 **2.9K** token；加上该 harness 的 LoRA 后为 **55%** pass@1、平均 **1.5K** token。文中把大部分增益归因于少推理、少调工具、第一次就做对。
- 评测设定：Terminal-Bench 2.1 全部 **89** 题（每题 1 小时、100 步），SWE-bench Pro 最难 **51** 题（每题 2 小时、100 步），每题 token 上限 **131,072**；各 harness 用默认配置，温度 **0.8**、thinking off、每题一次。作者强调不同 harness 的结果不可横向对比（例如 Pi 不保留先前推理轮）。
- SWE-bench Pro 最难 51 题：pi **39.2%→64.7%**（+**25.5**，15 题新解出、2 题丢失，p = 0.002），hermes **29.4%→43.1%**，opencode **35.3%→51.0%**。
- Terminal-Bench 2.1：pi +**16.3**（16 对 2，p = 0.001），hermes +**14.1**（19 对 7，p = 0.03），opencode 总体 +**6.0**，在未用于选择 checkpoint 的 66 题上 +**13.6**（12 对 3，p = 0.035）。
- 效率：在「适配器和基座都解出」的题上，SWE-bench Pro 的每题工具调用减少 **56–72%**，Terminal-Bench 2.1 减少 **53–70%**。
- Super-adapter：三个 harness 上也超过基座（SWE-bench Pro +**6 到 +18** 个百分点，Terminal-Bench 2.1 +**5 到 +10**），工具调用同样减少 **53–73%**。thinking off 时它保留的专项增益较少，尤其是在 pi 下；thinking on 时，在六组 harness–基准组合里的五组超过同 effort 的基座。
- 交叉转移：把 pi 适配器放到 OpenCode 上，Terminal-Bench 2.1 为 **44.8%→54.0%**（OpenCode 专项是 **46.4%→52.4%**）；放到 Hermes 上为 **46.3%→56.1%**（专项 **44.7%→58.8%**），两边工具调用都约减 **45%**。
- 分布外：300 道 AutomationBench、使用该基准自己的 agent loop。基座 **23.0%**，pi **27.0%**，opencode **25.3%**，merged **23.7%**，hermes **17.7%**。作者认为除 hermes 外差异大致在噪声内：这套训练既没有清楚迁过去，也没有明显把模型训坏。

## 相关归档

- 本批日报：[research-daily-2026-11-21.md](../../briefs/daily/2026-11-21-research.md)
- 可与昨日不改权重、只演化 harness / 记忆的 [GUARD / ARISE](../literature/2026-11-20-不改权重的harness自我改进：GUARD与ARISEarXiv周四场.md)，以及同场 [2611.25380](https://arxiv.org/abs/2611.25380) 对照
