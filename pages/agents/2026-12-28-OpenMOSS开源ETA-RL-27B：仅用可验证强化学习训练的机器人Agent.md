# OpenMOSS 开源 ETA-RL-27B：仅用可验证强化学习训练的机器人 Agent

- Source: [Hugging Face OpenMOSS-Team/ETA-RL-27B](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)（模型卡；仓库创建于 2026-12-26 05:41 UTC）
- Captured: 2026-12-28 每日科研简报
- Evidence: official-release（已读模型卡 README；项目页 https://openmoss.ai/OpenETA/ 已请求但未整理正文。数字均为作者自报）

## 一句话

OpenMOSS 于 2026-12-26 以 Apache 2.0 发布 ETA-RL-27B：从 Qwen3.8-27B 微调的 27B 多模态具身 Agent，用端到端可验证强化学习训练，模型卡称在完全分布外的 VLABench 上从基座 23.89% 升到 76.00%。

## 模型卡要点

- 检查点为完整未量化 BF16，对应 RL Step 436，8 个 Safetensors 分片。
- 感知多视角 RGB/RGB-D 与机器人本体状态，对长程操作任务做推理，通过 Clean MCP 控制接口以及可选的 `robot_sdk/`，在开源编程 harness（`pi`、`codex`、`kimi_code`、`opencode`、`deepseek_harness`）中与仿真和真机环境交互。
- 配置为 `Qwen3_5ForConditionalGeneration`：48 层 GDN 线性注意力 + 16 层全注意力，BF16，最大上下文 262,144。配套草稿模型 ETA-RL-27B-DSpine 用于无损投机解码。
- 仿真结果均在纯 BF16、确定性离线验证器、5 个开源编程 harness 下评测。

### Full-Bench 438 任务（2,190 episodes）

| Benchmark | 划分 | 成功 / 有效 | 成功率 |
| --- | --- | ---: | ---: |
| LIBERO-Std（130 任务） | 域内 | 565 / 650 | 86.92% |
| LIBERO-Pro（160 任务） | OOD | 650 / 800 | 81.25% |
| LIBERO-Pro2（40 任务） | OOD | 172 / 200 | 86.00% |
| RoboSuite（11 任务） | 混合 | 41 / 55 | 74.55% |
| RoboTwin 2.0（50 个双臂任务） | 混合 | 165 / 250 | 66.00% |
| RoboCasa（47 个厨房任务） | 混合 | 143 / 235 | 60.85% |
| 合计（438 任务） | — | 1,736 / 2,190 | 79.27% |

同种子配对消融：去掉工作区验证标准（`no_criteria`）为 79.73%（+0.46 个百分点）；改回上游基准提示（`raw_prompt`）为 68.24%。

### VLABench 官方五条赛道（团队称 100% OOD）

| 模型 | 成功 / 有效 | 成功率 |
| --- | ---: | ---: |
| 基座（Step 0） | 59 / 247 | 23.89% |
| ETA-RL-27B（Step 436） | 190 / 250 | 76.00% |

模型卡写明：结果反映该 BF16 检查点在其标准化 Clean MCP 评测下的表现，不保证实体机器人或量化导出上相同。长程、接触丰富和紧公差操作仍然困难。部署真机前应先在仿真中验证，并保留独立的硬件安全边界和人工监督。

## 为何值得记

这是假期周末出现的开源机器人 Agent 权重，训练口径是 RLVR 而不是人类示范，并给出了分布外仿真对照。实体机器人效果未被本次核验。
