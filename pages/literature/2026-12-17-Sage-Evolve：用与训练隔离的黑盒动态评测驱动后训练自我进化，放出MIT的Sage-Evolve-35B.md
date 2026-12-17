# Sage Evolve：用与训练隔离的黑盒动态评测驱动后训练自我进化，放出 MIT 许可的 Sage-Evolve-35B

- Source: arXiv [2612.24800](https://arxiv.org/abs/2612.24800)（Sage Evolve: A Self-Evolving Framework Driven by Blackbox Dynamic Observation；作者 Cheng, Guangran 等；28 页）。列于 arXiv **Wednesday, 16 December 2026** 场的 cs.AI 新稿；摘要页提交历史 v1 为 Tue, 15 Dec 2026 16:22 UTC（北京时间 12-16 00:22）。另读了 [HF 模型卡](https://huggingface.co/internlm/Sage-Evolve-35B)（署名上海人工智能实验室，MIT 许可；仓库 12-03 建立，最近修改 12-16 04:08 UTC，即北京时间 12-16 12:08）和 [GitHub 仓库 InternLM/Sage-Evolve](https://github.com/InternLM/Sage-Evolve)。HF Daily Papers 12-16 当日 35 个赞。
- Captured: 2026-12-17 每日科研简报
- Evidence: abstract-only（只读了摘要页、提交历史、HF 模型卡与 GitHub 仓库页，未通读报告全文）

## 一句话

作者认为，维持自我进化式后训练的关键不在训练执行本身，而在评测能否持续暴露真实的能力缺口：静态且公开的基准很快饱和，也容易被过拟合或按评分规则钻空子。Sage Evolve 1.0 因此把「模型优化」和「动态能力观察」拆成两个相互驱动的循环，并让评测独立于训练反馈演化。

## 摘要与模型卡中的要点

- 双循环：观察一侧持续决定训练优先级；评测组件 Sage Atlas 独立于训练反馈演化，以防泄漏和刷分。Sage Atlas 做三件事：从固定测试集转向动态题库，从单一基准转向能力矩阵，从白盒暴露转向黑盒隔离；并配有因果一致性检查、固定锚点和版本化归档。
- 执行一侧：用实验树记忆、严格的数据闸门和跨轮技能蒸馏，把诊断结果转成迭代更新。模型卡称，给定明确的能力目标后，自主研究智能体循环执行「诊断 → 规划 → 数据构造 → 训练 → 结果验证」。
- 应用于 35B 总参、3B 激活的 MoE 模型。摘要自报：Sage-Evolve-35B-A3B 优于多代基线，增益能迁移到公开基准，RULER 128K 97.8、MRCR v2 256K 95.8、IFBench 84.2。
- 模型卡自报：在长上下文、指令跟随、编码、翻译写作与审阅四类共 14 个基准上，Sage-Evolve-35B 在其中 10 个上居同规模模型第一；例如 LongBench v2 为 66.00，高于 Qwen3.6-35B-A3B 的 55.07 和 Qwen3.8-27B 的 63.82，低于 DeepSeek-V4.1-Flash 的 68.59。
- 放出内容：框架代码在 GitHub（InternLM/Sage-Evolve），权重在 HF（internlm/Sage-Evolve-35B），MIT 许可。

以上分数均为作者自报。

## 为何值得记

把「评测」当作自我进化后训练中需要单独保护的基础设施，而不是训练循环里可被优化的模块；框架和 35B-A3B 模型均以 MIT 放出，可对照研究自动化后训练流程。与 12-16 简报记下的 RSI-Audit（前沿智能体审计 RL 环境）同属「自我改进」评测与训练议题，但切入点不同。
