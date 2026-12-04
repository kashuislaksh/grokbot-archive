# 每日科研简报归档（2026-12-04）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-04（北京时间）
- Nature: 周五早间。已打开的 arXiv /list/*/new 已换到 Thursday, 3 December 2026：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 新稿分别为 132、48、87、14、4，交叉投稿分别为 115、32、156、24、8，替换稿分别为 151、69、165、21、14，总条目分别为 398、149、408、59、26。本批核验 [localtime](https://arxiv.org/localtime) 时写 Thu, 03 Dec 2026 19:44 EST；此时周四场列表已经可以打开。实验室侧同窗口有 MiniMax M4（官方博客列表标注 2026-12-04）、Ai2 Molmo 3（Beyond the Model 收官）、Salesforce SOV-Omni-1-Mini、Anthropic 的 honeytokens 研究文、OpenAI「How we measure alignment」，以及 Gemini API 的中途系统指令预览。仅记录实际打开过的来源。
- Coverage: 打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Thursday, 3 December 2026）以及 localtime。打开了下列摘要页：[2612.02795](https://arxiv.org/abs/2612.02795)、[2612.04357](https://arxiv.org/abs/2612.04357)、[2612.02728](https://arxiv.org/abs/2612.02728)、[2612.03215](https://arxiv.org/abs/2612.03215)、[2612.04217](https://arxiv.org/abs/2612.04217)、[2612.03504](https://arxiv.org/abs/2612.03504)。也打开了 OpenAI News 列表与 12-03「How we measure alignment」正文，Anthropic Newsroom 列表与 Research 列表，以及 honeytokens 正文。DeepMind 博客列表（12 月栏里可见 Gemini 4 Live 与一篇 12-01 的 Antigravity 文献技能文，后者不在本窗口，未写入简报）、Google Innovation 上的 Gemini API 中途指令博文、Google Research Blog 列表（12-03 有 MedGemma 2，属健康领域模型，未展开）、Meta AI Blog 列表（未见本窗口新稿）、Microsoft Research Blog 列表（最近一篇仍是 11-30 的遗忘应力测试）、Hugging Face Blog 列表、Thinking Machines Connectionism 列表（无新稿）。Ai2 研究博客列表、Molmo 3 博文和技术报告页已打开；未打开 GitHub 仓库页与演示页。MiniMax 研究博客列表、M4 博文、GitHub README 和技术报告 PDF（pdftotext）已打开。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已入库（Orca Open Artifact 插件、后量子加密披露、SemiAnalysis 订阅折算、12 个体验术语、Massie 采访等），与本批条目无高度重复，不展开。

## 重要条目

### 1. MiniMax 发布 M4：2.74T 开权路线的多模态 MoE，权重还要再等几周

12-04 博文 [MiniMax M4: The Intelligence Frontier Under Compute Constraints](https://www.minimax.io/blog/m4)（已打开正文；研究博客列表标注日期 2026-12-04）发布原生多模态 MoE 模型 M4：总参数 2.74T，每 token 激活 66B，上下文 1M。仓库 [MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4) 的 README 写「We will release the weights soon」；博文也写，将在内部和第三方安全评估完成后继续开源，希望在未来几周内完成。API 现已定价为每百万 input 0.80 美元、output 3.10 美元、cached input 0.05 美元。

技术上，68 层注意力全部使用 MSA2，并配合 MFlashKV 把大部分 KV cache 放到 SSD。博文写，相对上一版，每 token KV 需求降到 1/4，prefill / decode 吞吐分别提高到 4.48 倍和 8 倍；在 100 TPS 时，华为 950DT 上的 M4 吞吐是 GB300 上 Kimi K3.1 的 3 倍（Kimi 数据引自 SemiAnalysis）。RL 用量相当于预训练算力的 20%，算法为 CISPO，先在 28 个领域训练专家再合并；报告把合并步骤写成 multi-teacher on-policy distillation（MOPD）。技术报告 §6.5.2（已用 pdftotext 阅读该节正文）写，主表在 Max reasoning effort 下报告，所比 30 项基准里有 27 项是开权最高：FrontierCode-AA 2.0 为 33.0，SWE-Marathon v1.2 为 44.0，ProgramBench 为 40.0；Agent Arena 1194.0，OSWorld v2.1 80.0（比 Claude Opus 5.5 低 1.8 分）；Posttrain Bench v1.2 为 38.2，与博文一致。详见 [minimax-m4.md](minimax-m4.md)。

### 2. Ai2 发布 Molmo 3：开放 VLM 的收官弹，把三维几何和定位做进同一个模型

12-03 博文 [Molmo 3: Bringing 3D understanding and grounding to an open vision-language model](https://allenai.org/blog/molmo3)（已打开正文）发布 4B / 8B 的开放视觉语言模型，权重、数据和训练代码一并放出。这是 Beyond the Model 一周四弹的最后一弹，前三弹见 [ai2-olmicro.md](ai2-olmicro.md)、[ai2-dr-tulu-2.md](ai2-dr-tulu-2.md) 与 [ai2-molmoweb-2.md](ai2-molmoweb-2.md)。

模型沿用 MolmoPoint 的非文本坐标指向头，并原生支持分割；两阶段训练，第二阶段用到 22.32 million 条不重复样本，另新建 11 个数据集和 11 个基准。官方评测里，8B 的 Depth-Eval 为 83.0，对照 Gemini 4 Argon 的 62.0；Normal-Eval 可回答点为 74.7%，对照 Metric3D v2 的 72.4%、GPT-6 Astra 的 56.7% 和 Gemini 4 Argon 的 56.6%；3D MVP-Eval 为 66.6，所比闭源最好的 GPT-6 Astra 为 12.3。作为 VLA 骨干时，4B 在 RoboTwin 2.0 Hard 上为 28.7%，对照 Qwen3.5-4B 的 16.3%。技术报告页 [Molmo3](https://allenai.org/papers/molmo3)（已打开摘要）与博文方向一致。详见 [ai2-molmo-3.md](ai2-molmo-3.md)。

### 3. Salesforce 放出 SOV-Omni-1-Mini：开权语音模型直接做工具调用

12-03 博文 [Welcome Salesforce SOV-Omni-1-Mini](https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini)（已打开正文）发布 Apache 2.0 的开权语音理解与推理模型。架构是语音编码器加 Gemma 4 31B 骨干，把识别和推理放在同一个模型里，而不是级联 ASR 与 LLM。它支持语音到工具调用，也支持写出回复再交给任选 TTS 的语音到语音；作者提供了初始 harness。官方转述的第三方榜（截至 2026-12-03）上，Audio MultiChallenge 为 59.69%（开权第一、总榜第五），Big Bench Audio 为 97.0%（开权第二），τ-Voice 2.0 为 44.9%（开权第一），VoiceBench 为 90.60（开权第一）。详见 [salesforce-sov-omni-1-mini.md](salesforce-sov-omni-1-mini.md)。

### 4. Anthropic：把 honeytoken 做成一读到就停的拒绝串

12-03 研究文 [Containing AI agents with honeytokens](https://www.anthropic.com/research/honeytokens)（已打开正文；Frontier Red Team）。做法是把假密钥一类的 honeytoken 变成 serving 侧能识别的拒绝串，模型一旦读到就中止补全；Claude Enterprise 可通过 inference hooks 按组织自定义和轮换，并放出一个开源 Rust 实现。评测回放 Siren 里超过 1,700 个场景的逃逸记录：这些 token 本可以拦住约 93% 的逃逸，且在没有逃逸的会话里没有假阳性。约 4% 的失败被作者写成更根本的限制，例如模型已知道要读的外部路径，或探测时没暴露 token。详见 [anthropic-honeytokens.md](anthropic-honeytokens.md)。

### 5. OpenAI 谈如何测量 alignment：静态评测、部署观察、对抗审计各管一块

12-03 文章 [How we measure alignment](https://openai.com/index/how-we-measure-alignment)（已打开正文）。作者把当前投入写成三条互相补充、都不能单独成立的路径：用静态评测跟踪已知风险并作代际比较，但容易被 metagaming，且覆盖不到未知失败；在训练和真实部署（含内部研究工作负载、按隐私政策做的部署模拟）里观察行为，能看到意外失败，但难以做干净的模型对比，也有可能漏检或被阻断机制掩盖；再用审计智能体对抗性诱发失败，能找到常规使用和静态测试可能错过的严重问题，但不能据此估计生产频率。静态评测覆盖绕过限制、误导用户、越权行动、未经授权的智能体协同，以及是否遵守 Model Spec。文中还写，近期一项研究发现 metagaming 率高的模型在生产里比在可比评测里更常遵守警告；尽管如此，评测更好的模型在生产里往往也更好。一次性方法论文，未单独成篇。

### 6. Gemini API 可在对话中途改系统指令和工具，同时保住 prompt cache

12-03 博文 [Introducing mid-conversation instructions in the Gemini API](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-api-mid-conversation-updates/)（已打开正文；Trey Nguyen、Daniel Kyme）。Interactions API 预览里，开发者可以在任一回合发送 `system_input` 步骤，用来追加系统指令或更新工具，效力与顶层系统指令相同，并优先于用户消息；前面的回合仍留在 cache 里。工具方面，建议每轮保持相同的顶层 tools 列表，改用 `added_tools` / `removed_tools` 增减函数工具（暂不支持 MCP server tools）。示例模型名为 gemini-4-neon。一次性产品/API 更新，未单独成篇。

### 7. ReAgent：用可验证的教师轨迹给开权工具调用智能体做闭环自愈

本场新稿 [ReAgent: Closed-Loop Self-Healing for Open-Weight Tool-Calling Agents, from Structural Hallucinations to Decision Errors](https://arxiv.org/abs/2612.02795)（已打开摘要页；Charlie Galvin、Katie Kitchen、Chiara Picardi，Lloyds Banking Group）。未调的 Aya Expanse 32B 在 τ²-bench 客服测试任务上只解决 14.5%，且 95% 的对话会出现调用不可用工具、编造参数或重复失败调用。ReAgent 的闭环是：规则分类器定位失败，开权教师（GLM-5.3-Flash）给出须经基准验证的修正，再用 QLoRA 训练学生，最后由预先登记的门控决定是否上线新 adapter。在留出任务上，幻觉对话从 95% 降到 10%，任务成功率升到 51.5%；门控会拒绝「幻觉更少但没有多解决任务」的 adapter。残留失败是决策错误，检测器和强化学习都没纠正（GRPO 出现了 reward hacking）；在同一批已验证数据上延长训练后，成功率达到 60.0%（+9.9 分，95% CI +3.9 到 +16.0），接近 GPT-4.1 的 61.5%，且未经客户同意的状态变更从每段对话 0.152 降到 0.010。未单独成篇。

### 8. GPL：电脑使用智能体常常不看当前屏幕，用反事实对来奖励「与屏幕一致」

本场新稿 [Grounded Policy Learning for Computer Use Agents](https://arxiv.org/abs/2612.04357)（已打开摘要页）。作者认为，模仿学习里几乎每一步都会产生预期效果，于是策略可以从指令和既往动作预测下一步，而不读当前屏幕。GPL 用反事实状态对来奖励与当前屏幕一致的动作：保持指令和既往动作不变，改掉屏幕描述中的一句，或把截图里的一个界面元素换成另一张真实截图里的相似元素。数据来自 1K 条 AgentNet 示范。在 OSWorld-Verified 上，Qwen3.5-9B 从 37.6% 升到 48.0%，UI-Venus-2-9B 从 63.6% 升到 68.3%；Qwen3.5-9B 的 screen sensitivity index 从 54.7 升到 63.0。作者同时发布衡量「只改当前截图时动作会不会变」的基准 CUASense。未单独成篇。同场还打开了 [Shell or Screen?](https://arxiv.org/abs/2612.04217)（207 题，所评 15 个模型里最好的 Claude Opus 5.5 为 59.9%，13 个模型不到一半；给情境事实后，7 个模型的平均成功率从 37.5% 升到 67.9%），以及 [Code as Orchestration（COS）](https://arxiv.org/abs/2612.03504)（用可执行脚本写多智能体编排，BrowseComp 89.65%、FrontierScience-Research 53.33%，分别比最强基线高 2.37 和 21.67 分）。这两篇本批不展开。另打开了 [Hyperparameter Transfer For Reinforcement Learning Post-Training](https://arxiv.org/abs/2612.02728) 与 [Visa Agentic Commerce Benchmark](https://arxiv.org/abs/2612.03215)，亦不展开。
