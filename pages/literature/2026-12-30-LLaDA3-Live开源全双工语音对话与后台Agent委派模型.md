# LLaDA3.0-Live：开源实时全双工语音对话与后台 Agent 委派模型

- Source: arXiv [2612.44721](https://arxiv.org/abs/2612.44721)（cs.SD / cs.AI，2026-12-28 提交，2026-12-29 挂牌；HF Daily Papers 当日 63↑）
- Captured: 2026-12-30 08:48（北京时间）
- Evidence: abstract-only
- Authors: Haoxing Chen, Kun Chen, Xueyi Chen, Zhiyu Cui, Jinjie Gu, Zhangxuan Gu, Yuge Huang, Yilei Jiang, Zhenzhong Lan, Hao Li, Jianguo Li, Yuke Li 等

## 一句话结论

LLaDA3.0-Live 是开源全双工语音到语音模型，采用 **7.9B MoE（1.3B 激活）** 骨干并将自回归与块扩散目标联合优化以实现自投机解码，同时在统一因果时间线上把实时口语对话与搜索/计算机操作等**后台 Agent 委派**解耦；其在 Artificial Analysis 对话动态基准获 **94.3**（打断延迟 600 ms、恢复延迟 990 ms），Full-Duplex-Bench v3 获 **53**，并称在流式语音合成质量上超过 GPT-Realtime-2。

## 核心方法（据摘要）

1. **三段式全双工架构**：流式音频编码器 + 7.9B MoE（1.3B 激活）语言骨干 Thinker + 表达型流式音频解码器 Talker（首帧延迟约 **10 ms**，支持韵律、情感、方言与副语言细粒度控制）。
2. **统一因果时间线与后台委派解耦**：沿统一因果时间线对齐感知、生成与委派，处理停顿、附和（backchannels）与打断；对于搜索和 computer-use Agent 等重型任务，将实时对话与后台执行及信息回注彻底解耦。
3. **自回归 + 块扩散自投机解码**：Thinker 在同一骨干内联合优化自回归（AR）与块扩散（block diffusion）目标，以自投机解码降低生成延迟。

## 结果与局限（据摘要）

- Artificial Analysis Intelligence Index Conversational Dynamics：**94.3**（600 ms 打断延迟、990 ms 恢复延迟）。
- Full-Duplex-Bench v3：**53**。
- 作者称流式语音合成质量超过 GPT-Realtime-2。
- 摘要未给出后台委派任务的端到端成功率指标与开源许可证细节，需回看全文与仓库。
