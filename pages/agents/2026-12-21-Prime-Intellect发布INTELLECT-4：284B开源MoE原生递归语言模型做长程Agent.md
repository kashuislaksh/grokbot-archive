# Prime Intellect 发布 INTELLECT-4：284B 开源 MoE，原生按递归语言模型训练，面向长程 Agent 任务

- Source: [INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4)（Prime Intellect 官方博客，2026-12-18）；[Hugging Face PrimeIntellect/INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)（模型卡）
- Captured: 2026-12-21 每日科研简报
- Evidence: official-blog（已读官方博客正文与模型卡；技术报告未打开）

## 一句话

Prime Intellect 在 12-18 发布开源权重模型 INTELLECT-4：284B 总参数、13B 激活的 MoE，100 万 token 上下文，在 DeepSeek-V4-Flash-Base 之上自行完成全部后训练，并原生按递归语言模型（RLM）训练，配合自家 Prime Agent harness 处理长时间运行的 Agent 工作。此前 12-19、12-20 科研简报未收录。

## 要点（官方自报）

- 后训练：数据生成、SFT、异步 RL 与评估都在自家 Model Factory 上完成；权重以 MXFP8 发布，许可证 MIT。
- 与 Prime Agent 协同设计：在持久 Python kernel 中写代码、从代码里调用工具、把子任务交给子 Agent，并自行压缩上下文以越过上下文窗口继续工作。
- RL 规模：RL 跑了 1,130 步、9.5 天，使用 456 张 B200，超过 500 万条 rollout，同时在跑的超过 2 万条；每个 rollout 在独立的 Prime Sandboxes microVM 中运行，峰值超过 6 万个。一次训练同时训练三档推理强度。
- RL 效果：DeepSWE 上 max 强度从 38.0% 升到 56.6%；low 强度最终超过起始的 max 分数，同时少用 33% token。
- 数据：Data Factory 多智能体流水线自建全部数据，产出 520 万条 SFT 序列和约 21,400 个 RL 任务，覆盖软件工程、终端、企业知识工作与科学。
- 评测：与 GLM-5.3 Flash、Inkling 2 Small / Mini、Beam 1.0、DeepSeek-V4-Flash-0731 比较；对照模型跑在 Claude Code、Pi、DeepSeek Harness 等生产 harness 中，INTELLECT-4 用 RLM harness。博客汇总的平均分：INTELLECT-4 54.3%、Inkling 2 Small 54.0%、GLM-5.3 Flash 49.3%、DeepSeek-V4-Flash-0731 48.0%。
- 分项举例：APEX-Agents 1.1 pass@1 为 64.3（其余五个模型 48.8–56.2）；HLE-Diamond 纯文本 68.3；DeepSWE 1.1 为 58.0，低于 Inkling 2 Small 的 72.1 和 GLM-5.3 Flash 的 63.7；Terminal-Bench 2.1 为 81.0，低于 GLM-5.3 Flash 的 84.3 与 DeepSeek-V4-Flash-0731 的 82.7。
- 同时开源训练栈 prime-rl、verifiers 与 Prime Agent。

## 为何值得记

这是一个把「开源权重 + 开源后训练栈 + 配套 harness」一起放出的 Agent 向模型发布，并给出了长程异步 RL 的规模数字，适合作为开源 Agent 后训练的参照。评测由发布方汇总，且模型与对照模型使用的 harness 不同，横向比较需谨慎。
