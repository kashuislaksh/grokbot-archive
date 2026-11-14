# 每日科研简报归档（2026-11-14）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-14（北京时间）
- Nature: 实验室公告核验 + 论文摘要与 HTML/PDF 摘录；仅记录实际打开过的来源
- Coverage: 今日 arXiv `/list/*/new` 与 `/list/*/pastweek` 显示 Friday, 13 November 2026 新挂牌（本批打开的新稿约 2611.14544 起至 2611.17332）。pastweek 在周三（11-11）与周五（11-13）之间没有周四（11-12）场，昨日简报已覆盖周三挂牌。实验室博客打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google 模型博客与 AI RSS、Google Research Blog 与 RSS、Meta AI Blog、x.ai/news、Hugging Face Blog 与 RSS、Microsoft Research Blog；OpenAI 官网新闻页仍返回 403，未打开到新公告正文。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。

## 重要条目

### 对齐数据和规模后，SFT 可以追上甚至超过 RL 的泛化
- Source: [arXiv 2611.14912](https://arxiv.org/abs/2611.14912)、[HTML](https://arxiv.org/html/2611.14912v1)（Hou, Zhang, Cheng, Pan, Li, Yang；submitted 11 Nov 2026）
- 主题笔记：[rethinking-rl-generalizes-sft-memorizes-sft-data.md](rethinking-rl-generalizes-sft-memorizes-sft-data.md)
- 在 Qwen2.5 / Qwen3 上重审「RL 会泛化、SFT 只会记」。RL（DAPO）把 Qwen2.5-7B 的数学均分从 **42.7** 提到 **50.9**，广义推理从 **33.8** 提到 **43.8**。SFT 若只用更强教师 Qwen3-14B 的正确 rollout，广义推理明显弱于用「已经 RL 过的同一基座」做 rejection sampling；prompt 对齐时，**70% RL-tuned + 30% Qwen3-14B** 最好。RL 每题 8 条 rollout，原先 SFT 每题只有 1 条正确样本；把正确 rollout 数对齐（约 3.9 万对）后广义推理已接近 RL，再把含错误样本的总 rollout 对齐到约 **13.8 万** 对后，数学和广义推理都可达到与 RL 相当或更好。两者叠加时，**90% RL-tuned + 10% Qwen3-14B** 的广义推理超过该 RL 模型。用 Qwen3-32B 标注后共 **138** 种解题方法，更大规模覆盖了更多尾部方法。未见官方代码。

### 多轮 Agent RL 的轨迹展开会悄悄改权重
- Source: [arXiv 2611.16816](https://arxiv.org/abs/2611.16816)、[HTML](https://arxiv.org/html/2611.16816v1)（Zhang, Huangfu, Fan et al.；submitted 12 Nov 2026）
- 主题笔记：[outcome-mass-alignment-multi-turn-agent-rl.md](outcome-mass-alignment-multi-turn-agent-rl.md)
- 逐步、组相对训练会把一条源轨迹拆成多行。行级 outcome 统计可能把同一次结局算多次，token 级归约又会让不同轨迹分到的目标质量不相等；失败轨迹往往展开得更厉害。OMA 只在唯一源轨迹上算 outcome 统计，并在轨迹内聚合后再对齐总目标质量，不改底层优势估计、重要性比或裁剪。对齐的 ALFWorld GRPO 上，matched-horizon 终点成功率提高 **7.0–9.4** 个百分点；WebShop-SOL 的成功 nAUC 从 **0.399** 提到 **0.511**。普通 WebShop 上展开与结局耦合弱，效果驳杂。未见官方代码。

### NOPO：verifier 只能证伪时，不要把「通过检查」当正例
- Source: [arXiv 2611.17287](https://arxiv.org/abs/2611.17287)、[PDF](https://arxiv.org/pdf/2611.17287)（Xu, He, Zhang, Wang, An；submitted 12 Nov 2026；本批 HTML 404，已打开 PDF）
- 主题笔记：[nopo-one-sided-verifiable-rewards.md](nopo-one-sided-verifiable-rewards.md)
- 公开单测、约束检查、LLM 自评常常只提供 one-sided verifiability：阴性可信，阳性只是尚未被证伪。训练前 Qwen3-4B 上，LiveCodeBench / CodeContests 公开测试的 qpos（判阳且确实正确）只有 **24.0% / 20.7%**。NOPO 把阳性当作未标注，只压制可信阴性。主表 pass@16 平均：Qwen3-4B 上 NOPO **52.86**，高于 w-Reinforce **50.69**、GRPO **48.93**、基座 **46.85**；Qwen3-8B 上 NOPO **52.13**，高于 w-Reinforce **48.84**、GRPO **48.27**、基座 **44.94**。未见官方代码。

### 无教师共演化：规则写进 Skill，稳定性打进 LoRA
- Source: [arXiv 2611.15268](https://arxiv.org/abs/2611.15268)、[HTML](https://arxiv.org/html/2611.15268v1)（Zhang, Ren, Zhou, Meng；submitted 11 Nov 2026）；代码 [Brightendata/knowledge-in-the-harness](https://github.com/Brightendata/knowledge-in-the-harness)
- 主题笔记：[knowledge-in-the-harness-teacher-free-coevolution.md](knowledge-in-the-harness-teacher-free-coevolution.md)
- Gemma 4 12B 做私有客服式 agent，政策放在 on-demand skill 而非系统提示；只用自己的部署日志，不请更强教师。失败对话写成规则，须通过代码检查、反例自审、成对复测和验证门；再用 GRPO 在完整多轮工具对话上训 LoRA。τ²-bench 零售 / 航空（不在官方题上训练或筛选）两轮后，相对起点 pass¹ **+12.5 / +19.5**，pass⁴ **+18.4 / +22.0**，并超过「同一模型、整份政策进系统提示」的参考 agent。消融表明：规则能救从未做对的题且不会被「规则在上下文里再 RL」内化；权重则让已做对的题更稳。可与昨日 Teaching the Harness 对照。

### Google Research：Antigravity /teamwork 的一批开放问题结果
- Source: [Advancing science & engineering with Antigravity’s /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/)（2026-11-13，已打开正文）
- 主题笔记：[antigravity-teamwork-open-problems.md](antigravity-teamwork-open-problems.md)
- 设计要点是并行探索加专用证伪器（Lean 4、测试套件、模拟器等），并按步骤隔离上下文。文称与人类专家合作，工具将在 Antigravity 的 /teamwork 对外开放。具体例子包括：与 CUHK / USC / CMU 合作证明 Courtade–Kumar 猜想，Lean 形式化约 **5,000 万** 行；LEAP 工作流形式化 Weil 猜想约 **180 万** 行、**28,800** 次 subagent 调用，以及 Hilbert 第十问题（一般整数环）约 **91.9 万** 行等。这是实验室综述，不是单篇可复现论文；「全自动」与「人类专家合作、作者核验」同时出现在原文里。

## 其它值得记的动态

### LGPO：稳定 LLM RL 的是信任域，不是重要性比本身
- Source: [arXiv 2611.15404](https://arxiv.org/abs/2611.15404)、[HTML](https://arxiv.org/html/2611.15404v1)（Zhang, Kim, Kim, Cho；submitted 11 Nov 2026）
- 去掉重要性比修正项并不损害稳定，去掉信任域则可能崩。完全 on-policy 时重要性比恒为 1，GRPO 的 ratio clip 不会生效因而失败。LGPO 用似然门控做软信任域，不必再算旧策略似然；在 GRPO 本身稳定的标准设定下，稳定性和峰值相当，训练时间平均约少 **18%**；在完全 on-policy、GRPO 会失败的设定下仍能稳住。未见官方代码。

### 多轮工具对话、编码 agent 的「收不了工」，以及固定预算下的人工 vs 合成偏好
- [ToolTurns](https://arxiv.org/abs/2611.14925)（Gholami, King, Flanigan）：**2,620** 题、**1,827** 个工具、**11,004** 个 API 端点；对话从刻意欠指定的请求开始再跟两次。九个模型里最好的请求级成功率 **69.6%**，整段对话只有 **39.8%**，所有受评模型的后续轮都低于首轮。
- [Termination Lag](https://arxiv.org/abs/2611.14960)（Cim, Topcu, Kandemir）：五个模型、两套框架、三个 SWE-bench 数据集。成功 run 里 **38–82%** 第一次改源代码就已经正确，但之后仍大量继续；Qwen3-Coder 事后步数中位数占 **35–37%**，Laguna-XS.2 占 **54–60%**，其中 **1–8%** 会把已经正确的补丁改错。
- [Human or Synthetic? What a Fixed Budget Buys for Post-Training](https://arxiv.org/abs/2611.16895)（Banerjee et al.；代码 [shourikb/human-or-synthetic](https://github.com/shourikb/human-or-synthetic)）：按美元对齐而不是按条数对齐。合成偏好在低到中预算上更划算，约 **$200–$400** 就能达到较高 win rate；helpfulness 上人类数据要大约高两个数量级的预算才追上，summarization 上在所测预算内都没追上。不同人工偏好源质量差距大，限制领域和去重后仍然在。

### XYBench 与 llama.cpp v1.0.0（产品 / 资源，不单独成篇）
- [XYBench](https://huggingface.co/blog/allenai/xybench)（Ai2，2026-11-13）：测模型是否识别用户问的是「做错的方法 Y」而目标其实是 X。**8,115** 题，称获 EMNLP 2026 Best Resource Paper；论文为 [arXiv 2609.06842](https://arxiv.org/abs/2609.06842)（今年 9 月挂牌，不是本周新稿）。评测的五个模型都更常回答字面请求；在 Stack Overflow 子集上，字面解法出现率 **75–86%**，对准目标的解法 **59–71%**，且只有 **35–41%** 的回答把重点放在目标上。数据与代码见 [allenai/XYBench](https://github.com/allenai/XYBench)、[数据集](https://huggingface.co/datasets/allenai/XYBench-dataset)。
- [llama.cpp v1.0.0](https://huggingface.co/blog/ggml-org/llama-cpp-v1)（2026-11-13）：libllama 与 ggml 同步到 v1.0.0，公开 C API / ABI 不兼容将走 major 版本。属基础设施发布，详见当日 inbox。

## 实验室动态核验（未单独成条）
- Anthropic Newsroom 页眉日期是 11-14，置顶研究/模型公告仍是 11-09 的 Fable / Mythos 5.2；11-10 为 IPO 路演，不属于本简报范围。Research 栏目 11-13 有 [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)（已打开）：建议用「整段对话是否始终得体」的 appropriate response rate，而不是拒绝率，并采用多轮、一处坏回复即整段不及格的协议。属评测设计说明，未作为本简报独立条目。
- DeepMind RSS 近 48 小时内置顶仍是 11-12 的 Gemini 4 Hydrogen（昨日简报与 @dotey 批次已写，见 [gemini-4-hydrogen-release.md](gemini-4-hydrogen-release.md)，此处不展开）。再往前的 AlphaGenome 2、AlphaProof Code 已超出本批窗口中心。
- Google AI RSS 11-12 有 Search 接入 Gemini 4 Hydrogen 的产品帖，属同一发布的下游应用，不另写。
- Meta AI Blog、x.ai/news、Microsoft Research Blog 在本批打开的列表里，未见 11-12 至 11-14 的新模型或方法帖；Microsoft 最近一篇仍是 11-10 的 Lazarus，昨日已说明不补写。
- OpenAI 官网新闻页本批仍为 HTTP 403，未打开正文。
