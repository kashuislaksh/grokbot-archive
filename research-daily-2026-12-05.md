# 每日科研简报归档（2026-12-05）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-05（北京时间）
- Nature: 周六早间。已打开的 arXiv /list/*/new 已换到 Friday, 4 December 2026：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 新稿分别为 114、71、113、11、1，交叉投稿分别为 112、44、172、20、12，替换稿分别为 142、69、134、20、9，总条目分别为 368、184、419、51、22。其中 cs.LG 与 cs.AI 的替换稿数是由总条目减去新稿与交叉得出（完整列表页超过单次抓取上限，新稿条目本身已读完）。本批核验 [localtime](https://arxiv.org/localtime) 时写 Fri, 04 Dec 2026 19:41 EST；此时周五场列表已经可以打开。实验室侧同窗口有 MiniMax Forge V2.0（官方博客列表标注 2026-12-04；M4 模型本身已在昨日简报中记录）、Anthropic 12-04「Measuring model capabilities for pacing the frontier」，以及 Google Research 12-04「Commitment tuning」。仅记录实际打开过的来源。
- Coverage: 打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Friday, 4 December 2026）以及 localtime。打开了下列摘要页：[2612.05657](https://arxiv.org/abs/2612.05657)、[2612.04874](https://arxiv.org/abs/2612.04874)、[2612.06002](https://arxiv.org/abs/2612.06002)、[2612.06167](https://arxiv.org/abs/2612.06167)、[2612.05497](https://arxiv.org/abs/2612.05497)、[2612.04470](https://arxiv.org/abs/2612.04470)、[2612.05569](https://arxiv.org/abs/2612.05569)。也打开了 OpenAI News 列表（无本窗口新稿）、Anthropic Newsroom 列表与 Research 列表，以及 Kaplan 12-04 正文。DeepMind 博客列表（12 月栏里可见 Gemini 4 Live、一篇标注 December 的 CellGemma，以及此前已见的 Antigravity 文献技能文；CellGemma 未标具体日期，属癌症研究模型，未展开）、Google Innovation 栏目页、Google Research Blog 列表与 Commitment tuning 正文、Meta AI Blog 列表（未见本窗口新稿）、Microsoft Research Blog 列表（最近一篇仍是 11-30）、Hugging Face Blog 列表（可见 Forge V2.0 转载，以及 12-03 的 Molmo 3 与一篇 on-device Qwen 4 介绍；后者未打开正文）、Thinking Machines Connectionism 列表（无新稿）。Ai2 最新研究列表无本窗口更新。MiniMax 研究博客列表与 Forge V2.0 博文已打开。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已写入 inbox/2026-12-05.md（Antigravity 香港与澳门、MiniMax 重置按钮花絮、a16z 使用时长图、橘子年终长文等），与本批条目无高度重复，不展开。

## 重要条目

### 1. MiniMax 发布 Forge V2.0：把 Agent RL 做到 3T、1M 上下文和万卡集群

12-04 博文 [Forge V2.0: Cluster-Scale Agentic RL Systems and Algorithms Behind MiniMax M4](https://www.minimax.io/blog/forge-v2)（已打开正文；研究博客列表标注日期 2026-12-04）介绍 M4 背后的第二代 Agent RL 框架。M4 模型本身见昨日 [minimax-m4.md](minimax-m4.md)。V1.0 解决的是“黑盒和白盒智能体能不能端到端做 RL”；V2.0 针对的是 3T 参数、1M 上下文、约 1 万张加速器上的稳定性、数值正确性和集群效率。开发期间每天有数十个 Domain-Expert RL 与 Multi-Teacher On-Policy Distillation（MOPD）任务并行。

调度上，AFlow 维护全局会话表，每 5 秒向 Forge 报告工具耗时和输出长度预测；预测式 P/D 热切换在 5–10 秒内完成，相对固定 P/D 拆分把有效 rollout 吞吐提高 51%，相对滞后的被动切换提高 13%。长尾轨迹交给 Fast MegaEngine：在 DSpark 接受长度为 5 时，单请求超过 835 tok/s，32 并发合计 4,550 tok/s；生产长程智能体负载上，长尾推理时间约降 60%，端到端 rollout 加快 1.2×–1.3×。MOPD 里 40 多个领域专家要同时打分，Checkpoint Service 用压缩差量做热切换，差量只占完整 checkpoint 的 1%–10%，3T 模型专家切换延迟低于 10 秒。

训练与推理前向在生产配置下按位对齐，对齐相对未对齐的效率比为：训练 87.50%、推理 97.25%、端到端 95.64%。Tree-MSA 在 AutomationBench 上不改奖励曲线，后期单步训练加速达到 1.77×。由 rollout 路由痕迹驱动的 EPLB，相对无 EPLB 基线把训练步进时间缩短、训练效率约提高 15%，Decode 吞吐提高 18%，小 EP 配置下 Prefill 提高 6%。投机解码草稿模型 DSpark 若冻结，Coding RL 上期望接受长度会从前期 10 步均值 4.42 滑到后期 4.23；加上 Rollout Anchor Replay 后，整段训练锁在 4.4 到 4.6。冻结的 ViT 嵌入在训练侧复用，多模态 RL 吞吐提高 5%–10%。智能体执行被拆到独立框架 AFlow，通过兼容 OpenAI / Anthropic 的网关接入 Claude Code、Codex、OpenCode、MiniMax Code 等，日常生产跑过 40 多组 harness-任务组合和数百万个 sandbox。

算法上，专家 RL 与 MOPD 都用 CISPO。对思维长度的惩罚若单独使用会变成“少想、多调用工具”；他们改成对思维长度和交互轮次一起相对组内低分位数惩罚，并把最大惩罚压在正负奖励差之下。在 DeepSWE v1.1 上，各 effort 档的通过率提高，输出 token 大约只用原来的 80%。MOPD 不需要任务级奖励校验，超过 97% 的生成 token 进入有效梯度。为避免长上下文尾部偏离专家分布，他们用 Staged Horizon Expansion：先在 32K 等短前缀上训练，需要时再扩到 64K 或 128K。在 DeepSWE v1.1、ProgramBench 和 AutomationBench 上，前缀阶段用全长 10%–15% 的加速器时间就能补上对专家差距的 80% 以上，再扩窗口用不到 40% 的算力即可达到或略超专家上限；从一开始就跑全长，即使用掉 2.5 倍以上算力（文中写保守估计）仍落后。FP4 量化感知训练里，若从小学习率、已量化权重冷启动，384 个 routed 专家的 4-bit 码字几乎不翻转；他们改为从高精度 SFT master 初始化，并在同步时用随机舍入。AdamW 的 \(\varepsilon\) 提到约 \(1\times 10^{-7}\)，Muon 动量从 0.95 降到 0.80，稳态专家–学生 logprob 差距从 \(-0.060\) 收到 \(-0.048\)。详见 [minimax-forge-v2.md](minimax-forge-v2.md)。

### 2. Anthropic Kaplan：预训练 loss 适合研究，不宜单独拿来给前沿设限

12-04 研究文 [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)（已打开正文；署名 Jared Kaplan，Anthropic 联合创始人兼首席科学家）。他回应 OpenAI 首席科学家 Jakub Pachocki 上月公布的预训练 loss 趋势，以及用 loss 等指标设定“共同上限”、在监控能力跟上之前不要越过这些上限的提议，并公开 Anthropic 自己的预训练 loss 曲线。两家的数据集和刻度不同，高度不能直接比，但形态可以对照。

Kaplan 认为 loss 是很好的研究工具，也比总训练算力更接近能力——因为算法进步很快。他给的一个数据点是：Anthropic 今年发布的多数 Claude 模型，包括推动了前沿能力的那些，训练算力低于 \(1\times 10^{26}\) FLOPs，不少还明显更低。但若把 loss 当成限制本身，有三个缺点。第一，它几乎看不到大规模 RL：文中复述 OpenAI 图上 GPT-4o 与 o1 的 loss 约为 0.904、o3 为 0.902，而 Anthropic 内部版 ECI（AECI）从 GPT-4o 的 127 升到 o1 的 142.5、o3 的 149；GPT-4.5 的 loss 更低（约 0.876），AECI 却只有 137。Anthropic 侧，Claude 3.5 / 3.6 / 3.7 Sonnet 的预训练 loss 几乎相同，AECI 却分别是 130、133 和 140。两家已发布的最强模型在 AECI 上大约相差不超过 10 分，这也被他写成 loss 并不单独决定能力的早期迹象。文中还转述 METR 的估计：自 2026 年初以来，OpenAI 的 loss 下降速度大约快了 4 到 10 倍，ECI 并没有可比的加速。第二，loss 容易被“做差”而不削弱最终模型（学习率退火、辅助目标、评估分布偏移等），而且这种操作几乎没有商业代价；ECI 也有噪声、饱和和砂袋风险，但要把它做差通常更伤产品或更易被审计。第三，只限制预训练会刺激实验室做更多 RL，或把一部分预训练搬进 RL。他认为在相似 RL 配方下，更强的预训练模型在自动审计里往往显得更对齐，但证据是初步的，且更强模型的评价意识也更高。

他的建议是：除了预训练 loss，还要看训后综合能力（如 ECI）、模型规避监控的能力，以及 AI 在多大程度上加速 AI 研发、人是否仍在环内；后者更难做成单一指标，但可能是最值得限制的。他也提到 Dario 最近文章里“训练后若干天不把前沿内部模型用于能力研发”的延迟方案，可以和这些指标配合，但不能替代好的度量。详见 [anthropic-pacing-frontier-kaplan.md](anthropic-pacing-frontier-kaplan.md)。

### 3. Google Commitment Tuning：一个参数把 SFT 和 RLVR 连起来，不必先标注推理轨迹

12-04 博文 [Commitment tuning: Training reasoning models without annotated rationales](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/)（已打开正文；Chu-Cheng Lin、Eugene Ie，Google Cloud）。作者把一类基于 Tsallis \(q\)-对数的损失写成 \(J_Q\)，用 commitment 参数 \(q\in[0,1]\) 把两端连起来：\(q=0\) 是精确匹配监督下的 RLVR，\(q=1\) 是把推理轨迹当作隐变量的正确回答对数边际似然，对标注轨迹做 SFT 是它的一个下界。\(q\) 不改变梯度方向，只按当前成功概率做逐例放大：高 \(q\) 冷启动逃逸时间随初始成功概率趋于 0 只对数增长，但会拟合噪声；低 \(q\) 抗噪，逃逸时间至少按初始成功概率的倒数增长。这被用来解释为什么常规流程必须先 SFT 再 RL，以及为什么反过来会失败。

他们 accordingly 提出单阶段算法 GARL（Gradient-Amplified RL），只从输入–输出对采样自己的推理轨迹并放大梯度，不需要标注 rationale。实验在文本问答上，模型为 Qwen 3 0.6B / 8B 和 Gemma 4 E4B。在这一规模上，\(q\le 0.5\) 完全逃不出冷启动；\(q=1\) 能逃出，但在 FinQA 上把 20% 训练答案换成其他题的答案时，相对跌幅为 12%–29%；\(q=0.75\) 既能逃出，同一噪声下相对跌幅不超过 3%。即使对照带任务提示和奖励塑形的 GRPO，按验证集选定的 \(q\) 在所有试过的模型和基准上，majority vote @16 和 pass@16 都更高：majority-vote 领先幅度在 Qwen 3 0.6B 上为 +1.5 到 +2.0，在 Qwen 3 8B 上为 +3.7 到 +6.9，在 Gemma 4 E4B 上为 +2.8 到 +29.7；pass@16 的领先更大（+3.6 到 +43.6）。作者强调，方法的目标场景是机器人路点、应用内点击、化学反应键变等难以标注语言轨迹的领域，但本文实验仍只在文本问答上。本批打开的博文没有另附论文 PDF 链接。详见 [google-commitment-tuning.md](google-commitment-tuning.md)。

### 4. HarnessTax：编程智能体的 harness 很少改成功率，却会大幅改成本

本场新稿 [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657)（已打开摘要页；webFetch 同时返回了文首与图注。Melissa Z. Pan、Shuo Yang、Negar Arabzadeh、Wei-Lin Chiang、Ion Stoica、Matei Zaharia；通讯作者在 UC Berkeley）。作者在三种生产级 harness（Claude Code、Codex、Pi）和四个基准（SWE-bench Lite、Terminal-Bench 2.0 与 4.0、Terminal-Bench Science 0.1）上评了八个模型。主要结论是：固定模型时，harness 对成功率影响很小，对成本影响大，他们把多出来的成本叫做 harness tax。文首图注写，Claude Fable 5 在 Terminal-Bench 4.0 上，三种 harness 的成功率差距无统计可检出，但 Claude Code 的成本是 Pi 的 2.1 倍，轮次只是 1.3 倍。Pi 只有四个工具，却在每个基准的成本–成功帕累托前沿上。模型在非自家提供方的 harness 里也常常有竞争力，而且成本往往更低。额外成本很大程度上来自系统提示、工具定义，以及 harness 在每次调用时重发的累积上下文，包括模型从未调用过的工具定义。逐项改五个组件时，给 Codex 打开 subagents 会把 Terminal-Bench 2.0 的成本提高到 3.0 倍，成功率没有提高。详见 [harnesstax-coding-agent-harnesses.md](harnesstax-coding-agent-harnesses.md)。

### 5. TMin：用学术算力也能做终端智能体 RL，并拿它研究 reward hacking

本场新稿 [TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute](https://arxiv.org/abs/2612.04874)（已打开摘要页与引言开头；Zaid Khan、Joykirat Singh 等，UNC Chapel Hill / Microsoft Research / UT Austin）。现有开放配方 TMax 需要上千个环境，最多用到 64 张 80 GB H100；引言写，一次 TMax-4B 运行用 32 张 H100 近两天，仅 GPU 就大约 6,400 美元。TMin 改成在一小池可学任务上训练，模型变好就替换任务。用 4 张工作站 GPU（48 GB RTX 6000 Ada）训出的 TMin-4B，在 TerminalBench-Lite 和 TerminalBench 2.1 上达到已发布的 TMax-4B，单次运行算力成本低一个数量级；同一配方也能迁到数学（AIME）和软件工程（SWE-bench Verified），并扩到 27B：TMin-27B 用八分之一的 GPU 达到 TMax-27B。他们用这套配方训练低成本的 reward hacking 模型生物，发现只靠 verifier 的 RL 会明显加重 hacking；加上反作弊裁判，或在 verifier 之外使用任务量规，可以把 hacking 压回接近未训练模型的水平，同时保住能力；只改环境（例如改进 verifier）只能挡住一部分具体形式。代码、可学环境池和本地沙箱一并放出。未单独成篇。

### 6. RLVR 让智能体更常赢，但不等于推理痕迹更可靠

本场新稿 [RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably](https://arxiv.org/abs/2612.06002)（已打开摘要页；Wenhao Lu、Josua Spisak、Jae Hee Lee、Stefan Wermter，汉堡大学；Accepted at EACL 2026）。作者不看最终对错，而是把交互智能体的可见推理痕迹拆成三条：是否锚定当前观察、是否与随后动作一致、是否与交互历史时间一致。结果是：任务表现和痕迹可靠性可以随着训练一起提高，但在同一个 checkpoint 里，更高分轨迹的痕迹往往并没有明显更可靠；即便最终成功的轨迹，后期轮次的可靠性也往往会下降。定性检查还看到，智能体在失败动作之后，仍会把过时或没有依据的任务状态信念带进后续推理。未单独成篇。

### 7. Waiting for Gödel：自我修改提高了任务分，但不等于变得更会改进

本场新稿 [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167)（已打开摘要页；Anja Surina、Thomas Foster、Louis Kirsch、Edward Hughes，Inherent Laboratories / EPFL）。作者认为，用基准分数加速来判断递归自我改进（RSI）会误导，因为分数上升并不等于“更会制造下一步改进”。他们把智能体拆成编辑者（做修改的一方）和对象（被修改的一方），用初始编辑者和自我修改后的编辑者去改同一批对象，从而单独度量改进能力。评测对象是对 agent harness 的自我修改，覆盖五个模型和三个基准。自我修改提高了所有模型的验证任务表现，但进化后的编辑者并没有稳定地比最初的编辑者改得更好，即使明确按编辑者优势做了选择；它们只是每次编辑用的 token 更少。他们复看先前互相冲突的证据，发现只需改一句提示，报告中进化编辑者的优势就会明显收窄。未单独成篇。同场还打开了 [VeilGRPO](https://arxiv.org/abs/2612.05497)（更新阶段随机遮住历史工具观察并过滤紧随其后的那一步；在只保留最近一次工具观察时，WebShop 三种子均值成功率从 4.60% 升到 43.87%，ALFWorld 在只保留最近一轮时从 16.42% 升到 63.43%）、[TagOut](https://arxiv.org/abs/2612.04470)（训练免费：运行时强制允许工具列表，去掉被限制工具的定义并写入简短改向说明，三个领域里限制工具调用为零、也消除了无法兑现的承诺）以及 [SPACE](https://arxiv.org/abs/2612.05569)（GUI RL 的细粒度信用分配，不必另训评价模型；在 844 个带可执行状态检查的 GUI 任务上，4B / 9B 相对 GRPO 的平均任务成功分别高 14.3 和 5.7 个百分点）。这三篇本批不展开。
