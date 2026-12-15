# IBM Programmatic Inference：把请求编译成带检查与局部重试的程序

- Source: Hugging Face 博客 [Programmatic Inference: Compiling Requests into Self-Verifying Programs](https://huggingface.co/blog/ibm-research/programmatic-inference)（IBM Research，RSS 时间 Mon, 14 Dec 2026 21:49 GMT，即北京时间 12-15 05:49）；程序库 [generative-computing/mellea](https://github.com/generative-computing/mellea)（Apache-2.0）
- Captured: 2026-12-15 每日科研简报
- Evidence: 已读博文正文；未读论文或代码

## 一句话

模型可能答对了请求的实质，却漏掉可检查的要求，例如超出字数、顺序错误或合计对不上。Programmatic Inference 让一个程序生成器把请求编译成针对该请求的 Python 程序，程序里有模型调用和检查；执行器运行程序，检查失败时带着反馈重试对应的调用。

## 做法

- 两部分：程序生成器用轻量 LoRA 训练；执行器用 Granite 基座模型，不加适配器、不再训练。同一个 vLLM 服务的 Granite 基座承担两种角色，生成的 Python 在资源受限的沙箱中运行。
- 检查可以是 Python 校验器，也可以是模型判断。重试只针对出错的调用，程序和其他调用已完成的工作保留。
- 返回内容包括答案、程序和执行轨迹，显示检查了什么、重试了哪些调用、哪些检查仍未满足。轨迹看不出程序漏掉或理解错的要求；用完尝试次数后，返回答案仍可能不满足检查。
- 生成器的训练分两阶段，基座冻结：先用 SFT 学习写程序（3B 约 34,000 对指令—程序，8B 约 24,000 对，由 GPT-OSS-120B 生成并筛过），再用 GRPO，按执行、输出质量和程序质量信号成对比较程序给奖励。未训练时零样本生成的程序有 74%（3B）和 68%（8B）无法运行。

## 结果（作者自报）

- 在七个指令跟随基准上，与同一模型直接作答相比，平均分 3B 提高 4.7 分、8B 提高 5.3 分；3B 加 Programmatic Inference 达到直接作答的 8B 的指令跟随水平（平均 42.1 对 41.0）。十个基准合计，3B 为 47.2，与直接作答的 8B（48.4）相差 1.2 分以内。
- 收益集中在可程序检查的叠加要求：计数与长度类要求 3B 提高 12.1 分、8B 提高 10.9 分。
- 消融：执行器温度 0 时，不带修复的程序让指令跟随提高 2.0 分（3B）和 1.9 分（8B），修复再加 2.3 和 1.7 分。局部修复的收益与 Best-of-N、拒绝采样相当，额外生成的 token 更少。
- 对照：只对答案做微调、不经程序训练直接提示写程序、让模型自我批评并修改，都没有复现这些收益。

## 开放情况

博文称计划很快分享 ProgInf 适配器、运行端点的工具包以及与智能体 harness 的集成；Mellea 库本身已开源。

## 为何值得记

是一种把「检查与重试」从外层 harness 移进模型生成的程序里的后训练配方，兼有 SFT 与 GRPO 两阶段训练，并报告了小模型逼近更大模型的指令跟随结果。
