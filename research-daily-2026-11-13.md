# 每日科研简报归档（2026-11-13）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-13（北京时间）
- Nature: 实验室公告核验 + 论文摘要与 HTML 摘录；仅记录实际打开过的来源
- Coverage: 本批为改回「模型与智能体新闻」范围后的首次早间简报。昨日（11-12）简报仍按量化范围执行，未覆盖周三 LLM/Agent 挂牌。今日 arXiv `/list/*/new` 显示 Wednesday, 11 November 2026 新挂牌（约 2611.12900 起至 2611.14519）。周四（12 日）挂牌要等当晚 20:00 ET（约北京时间 11-13 09:00）才发布，本批未纳入。实验室博客打开了 Anthropic Newsroom、DeepMind / Google 模型博客、Meta AI Blog、x.ai/news、Hugging Face Blog、Microsoft Research Blog、Google Research Blog；OpenAI 官网新闻页返回 403，未打开到新公告正文。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。

## 重要条目

### Google：Gemini 4 Hydrogen（与今早 @dotey 批次重复，不展开）
- 今早 @dotey 归档已写主题笔记 [gemini-4-hydrogen-release.md](gemini-4-hydrogen-release.md)，官方来源见该笔记。此处只作交叉引用：定位为快省执行层，建议与 Carbon 搭配。

### 后训练策略优化会出现覆盖崩塌，可用 reference reset 缓解
- Source: [arXiv 2611.14467](https://arxiv.org/abs/2611.14467)、[HTML](https://arxiv.org/html/2611.14467v1)（Huang, Jiang, Kakade, Malladi, Krishnamurthy, Foster；submitted 10 Nov 2026）
- 主题笔记：[post-training-coverage-collapse-reference-resets.md](post-training-coverage-collapse-reference-resets.md)
- 作者把「放大基座已经采样得到的能力」写成覆盖保持（coverage-preserving）保证。发现作为 PPO / GRPO 基础的 REINFORCE，即使奖励在改善，也可能把最优回复概率推到接近零（coverage collapse），在精确梯度与对基座的固定 KL 正则下仍然发生，收敛甚至可能需要指数级步数。缓解办法是反复把 KL 参考策略重置为当前最新策略，并形式化为 Approximate Policy Mirror Descent（APMD）。在预训练特征上的 softmax 线性策略设定下，他们给出第一组全局收敛保证：带显式 KL 与 reference reset 的 stylized PPO / GRPO，以及隐式实现同一思路的平方损失算法（包括训练 Kimi 所用的那类）是覆盖保持的。未见官方代码。

### AutoScaffold：冻结教师自动给 RLVR 写训练脚手架
- Source: [arXiv 2611.14515](https://arxiv.org/abs/2611.14515)、[HTML](https://arxiv.org/html/2611.14515v1)（Zhang, Hu, Peng, Li, Bhatt, Zeng, Hong；submitted 10 Nov 2026）
- 主题笔记：[autoscaffold-rlvr.md](autoscaffold-rlvr.md)
- 结果奖励把整次尝试压成一个数。AutoScaffold 让冻结教师根据训练经历写类级策略与题级提示，评测时去掉。脚手架只改提示，不改 RL 算法（GiGPO / GRPO / DAPO 等）。无脚手架评测：ALFWorld（Qwen2.5-1.5B-Instruct）成功率 **93.9%**，比 GiGPO 高 **7.2** 分；搜索 QA（3B）平均 EM **46.1%**，高 **4.0** 分；数学上 Qwen3-4B-Instruct **70.1%**（比 GRPO +1.4，与手写课程 SAGE 的 70.0% 持平），Nemotron-1.5B **62.4%**（比 DAPO +2.0、比 QuestA +1.3，步数 350 vs 1,100）；KernelBench 正确率最多 +**3.0**，正确且快于 PyTorch 参考最多 +**5.0**。去掉类级改动的 held-out 验证，ALFWorld 会掉 **14.1** 分。教师 API 整次 run 约 **$2.35–$5.57**。未见官方代码仓。

### 等算力下，GRPO 的稠密过程奖励并不更划算
- Source: [arXiv 2611.13560](https://arxiv.org/abs/2611.13560)、[HTML](https://arxiv.org/html/2611.13560v1)（Singh, Chen, Ganguly et al.；submitted 10 Nov 2026）；代码 [vicky157/grpo-validation](https://github.com/vicky157/grpo-validation)
- 主题笔记：[grpo-dense-rewards-matched-compute.md](grpo-dense-rewards-matched-compute.md)
- 作者设定里，Monte-Carlo 逐步奖励的 continuation 占全部生成 token 的 **91%**。按更新次数看它领先，但在预注册的等 token / 等 GPU 小时协议下排名反转：Qwen2.5-1.5B 上等 token 低 **14.3** 个百分点、等训练时间低 **7.8** 个百分点；四种稠密变体即便给同样训练时间也不超过 outcome-only GRPO。附录记相关研究共 **1,668** 次 run、约 **1,468** GPU 小时。优先训练预测成功率接近 1/2 的题目，等算力下 Qwen3-0.6B **+1.7**、Qwen2.5-1.5B **+0.8**；标准 GRPO 把初始学习率加倍后能追到 **0.5** 分以内。

### Agent 基准往往在任务还没用完时就排不出名次
- Source: [arXiv 2611.13541](https://arxiv.org/abs/2611.13541)、[HTML](https://arxiv.org/html/2611.13541v1)（Dong, Zhan, Hu；submitted 10 Nov 2026）
- 主题笔记：[agent-benchmarks-graded-credit.md](agent-benchmarks-graded-credit.md)
- 对 MLE-bench、ALE-Bench、SWE-fficiency、AlgoTune 等已发布 run 重打分，并对照看 SWE-bench Verified 与 Terminal-Bench。通过/不通过这一位有两个问题：SWE-bench Verified 前十相邻差距小于测试误差；ALE-Bench 官方分能把前十分成三档，但按「是否超过中位人类」计分后五个模型 40 题通过 39 题、前十并成一档（近一半 run 已超过该人类）。提高及格线只会挪走能分辨的能力带（竞赛冠军线会让早期模型中 **89%** 每题得零）。建议用带日期锚点的 clipped log-ratio，成本单独作轴。Terminal-Bench 复跑中，通过/不通过打平的模型在测试丢掉的连续量上可相差十倍以上。

### 跨题参数共享既会压制、也会放大 RLVR 的 reward hacking
- Source: [arXiv 2611.13218](https://arxiv.org/abs/2611.13218)、[HTML](https://arxiv.org/html/2611.13218v1)（Li, Pandey, Chen；submitted 9 Nov 2026）；代码 [Rohan-Pandey1729/RLVR-Reward-Hacking](https://github.com/Rohan-Pandey1729/RLVR-Reward-Hacking)
- 在可精确算完回复分布的受控环境里，KL 正则最优处的 RLVR 只是对已接受集合重新加权，hack 率被原样继承。有参数共享后：少数题才接受的错误答案会被压到基线下，多数题都接受的错误答案会被放大。方向不单独取决于 verifier 错误率或泄漏普遍程度，而取决于模型在「会接受该错答的那些题」上的核加权质量。两个删除同样多错误的修补，真实准确率最多可差 **38** 分。作者以此作为先前研究结论分歧的一个假说。

## 其它值得记的动态

### Teaching the Harness：按学生学习画像写可复用 Skill
- Source: [arXiv 2611.13144](https://arxiv.org/abs/2611.13144)（Liu, Wu；submitted 9 Nov 2026）
- Student-Aware Teaching（SAT）：教师先给固定 harness 里的学生建学习画像、用诊断探针检验，再为已证实的失败写 Skill，只有在匹配开发集上提高成功率才入库。Claude-Sonnet-5 教 DeepSeek-V4-Flash，四次主实验任务成功率 **86.46%**，高于无画像教师 **81.04%** 与未教学生 **75.00%**。误导画像下 48 条候选 Skill 全部未过准入。DeepSeek-V4-Flash 与 Gemini-3.8-Flash 互换库后，各自在自己的库上更好；教师离开后，保存的库仍能保住最多 **11.1** 分的平均增益。

### 企业 SOP 上，架构本身很少能单独打败单 agent
- Source: [arXiv 2611.12953](https://arxiv.org/abs/2611.12953)（Nandi, Arora, Bai et al.；submitted 7 Nov 2026）
- 固定模型、任务和工具，比较函数调用单 agent、带 Skill 的 agent、中心化多 agent 与 triage swarm（八个臂）在 **13** 条企业 SOP 上的表现。没有普遍最优架构；协调臂相对单 agent 要花 **1.4–4.7×** token、**2.6–5.8×** 延迟，收益通常小且很少显著。高质量 Skill 把成功率从 **67.4%** 提到 **73.1%**，低质量 Skill 会落到单 agent 之下。一个「看起来合理」的多 agent 实现输给单 agent，但针对性改写后成为唯一显著超过基线的臂（**75.6%** vs **67.4%**）。作者的结论是实现质量比「要不要上多 agent」更重要，单 agent 仍是效率默认。

### Agent 记忆：先核验再写入，并尽量沿用预训练就有的文件操作
- [WikiTrace / Evidence-Linked Memory](https://arxiv.org/abs/2611.14320)（Lee, Choi, Baek, Hwang；代码 [yukyeongleee/wikitrace](https://github.com/yukyeongleee/wikitrace)）：把教训连回轨迹摘要和原始轨迹，避免「记忆导致本来能做对的题反而做错」。
- [Falsification-Gated Self-Evolution](https://arxiv.org/abs/2611.14326)（Tang, Gao, Ding et al.）：候选教训先写成带前置条件、行为改动、预期效果和 verifier 的假说，在临时状态里做迁移 / 证伪 / 回归探针后再决定提交、修改或拒绝。自报 WebArena 成功率 **39.8**、AppWorld 平均完成 **78.8**、τ-Retail / τ-Airline 的 Pass¹ **0.724 / 0.487**；证伪失败 **5.0%**、回归损伤 **1.3%**、有害已提交更新 **3.6%**。
- [CAMP-II](https://arxiv.org/abs/2611.14009)（Luo, Mao, Yang et al.）：用普通 Bash 和跨上下文的持久工作区当记忆，而不是预训练从未见过的专用记忆工具；在五个长程环境上做异步 on-policy distillation。自报相对最强 OPD 基线获得 **2.97×** 增益，并迁移到 Terminal-Bench 2.1 与 SWE-Bench Pro V2。

### Contrastive Discovery：科学发现 agent 应比较互斥假说，而不是只检验单一主张
- Source: [arXiv 2611.14514](https://arxiv.org/abs/2611.14514)（Liu, Kim, Dai, Sun；submitted 10 Nov 2026）
- 六个域里，信念移动最大的逐点候选中 **89%** 其实是「拒绝」；同一批证据上，对比集合能把其中 **73%** 定位到具体替代解释。用对比集合指导搜索，同样实验预算下多解决 **67%** 的问题。38 名人类专家的盲测中，在已解决问题上同意模型选定解释的比例为 **78%**。

## 实验室动态核验（未单独成条）
- Anthropic Newsroom 最新研究/模型公告仍是 11-09 的 Fable / Mythos 5.2；11-10 为 IPO 路演，不属于本简报范围。
- Meta AI Blog 近期置顶仍是年中的 Muse Spark 等，未见 11-11 至 11-13 的新模型/方法帖。
- Google Research Blog 11-11 条目为可穿戴设备与 CKM 风险画像，与本简报范围无关。
- Microsoft Research Blog 11-10 有 Lazarus（休眠神经元后门、面向带工具的 agent），距本批已超过约 48 小时窗口的中心，且昨日量化简报与 11-11 LLM 简报均未将其作为当日条目；本批不补写。
- Hugging Face Blog 近两日多为 Granite 相关标记语言、3D 微调指南等产品/教程帖，未作为本简报条目。
