# 每日科研简报归档（2026-11-24）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-24（北京时间）
- Nature: 周一 arXiv 新场已公布；实验室窗口出现多篇 11-23 公告。仅记录实际打开过的来源
- Coverage: 本批打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML 的新稿列表（页面与 RSS 一致：Showing new listings for Monday, 23 November 2026；新稿分别为 96、58、87、7，交叉 75、33、127、14，替换 133、51、137、29）。Hugging Face Papers 的 date=2026-11-23 与 date=2026-11-24 已打开，列表看起来相同，未作为独立依据。实验室打开了 Anthropic Newsroom / Research 与《Working with AI》正文，DeepMind 博客列表与量子算法正文（并打开了对应预印本摘要页和 GitHub README），Google AI RSS、Google Research Blog 列表与 DeepCrossAttention 正文、Google Developers Blog 列表、Gemini API 文件切片正文，Meta AI Blog，x.ai/news，Microsoft Research Blog，microsoft.ai/news 与 Rocket 正文，Hugging Face Blog 列表与《How to build and maintain an agentic evaluation》正文，Thinking Machines 的 Connectionism 与 News，以及 OpenAI News / Index / Research 列表与 Shirudo 正文（并打开了 GitHub README）。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批（黄仁勋复职、Antigravity 额度与 Carbon、Qwen3.5 自改权重论文、Wang 超级智能长文、GLM-5.4、P/NP 讲解、Claude Code 桌面 Tab）以及用户手动归档的卡兹克多模型协同长文与谷歌 OKF 笔记，与本批实验室/论文条目无高度重复，此处不展开；自改权重一文见 language-models-rewrite-own-weights.md。

## 重要条目

### DeepMind：Gemini 4 智能体团队在 Lean 里改进并证明量子算法
- Source: [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)（2026-11-23；已打开正文）；论文 [arXiv:2611.09822](https://arxiv.org/abs/2611.09822)（摘要页标注 2026-11-16；已打开摘要与结果部分）；仓库 [formal-quantum-computation](https://github.com/google-deepmind/formal-quantum-computation)（已打开 README）
- 主题笔记：[deepmind-quantum-agents-formal-verification.md](deepmind-quantum-agents-formal-verification.md)
- 多支独立的 Gemini 4 团队按形式化规格搜索量子电路，结果须通过 Lean 证明。博客给出的已验证改进：聚变相关电路计算成本 **11.8×**、纠错量子比特 **5,650→4,338**；光化学模拟约 **8×**；P450 模拟 **2.5×**、量子比特 **481→333**；某一 Grover 实现 **2.57×**，arcsin **290×**。论文摘要把三项科学应用写作 **12×、8×、2.5×**。数字均为相对既有基线的已验证资源估计，不是硬件实测；博客写明实际科学模拟仍可能超出第一代纠错机器的能力。详见笔记。

### Anthropic：58 家企业客户的 66 场访谈
- Source: [Working with AI](https://www.anthropic.com/research/working-with-ai)（2026-11-23，Nathan Wilmers、Maxim Massenkoff、Peter McCrory；已打开正文。报告 PDF 未打开）
- 主题笔记：[anthropic-working-with-ai.md](anthropic-working-with-ai.md)
- 样本是正在采用 AI 的美国企业客户，不是随机总体。受访者称价值主要来自提高产出而非砍成本。只有 **2** 家见到自动化彻底取消岗位并导致有人失业，**5** 家因员工不采用 AI 而将其调离或解雇；约 **三分之二** 的公司因 AI 减少招聘，**9** 家削减外包/离岸合同，**10** 家因 AI 增加了招聘。给出估计的 **6** 家创业公司称，若无 AI 平均需要 **4** 倍员工。作者认为高价值用法通常伴随组织重组。详见笔记。

### Microsoft AI：用 Rocket 对 3 万亿参数的 MAI Base 2 做长程 RL
- Source: [RL infrastructure at Microsoft AI](https://microsoft.ai/news/rl-infrastructure-at-microsoft-ai/)（2026-11-23；已打开正文）
- 主题笔记：[microsoft-ai-rocket-rl-infrastructure.md](microsoft-ai-rocket-rl-infrastructure.md)
- 从基座模型经 RL 爬升，不从第三方模型蒸馏；与 MAI Code 2 是分开的工作。Rocket 是异步 GRPO：文中例子里采样器每 **4** 步同步一次权重，一组中最快 rollout 需等最慢的 **7.6 小时**。MAI Base 2 对占参数 **95%** 以上的 MoE 专家权重使用 MXFP8，本地/全局注意力为 **5:1**，只量化全局注意力 KV。仅恢复学习器约 **五分钟**，官方估计一次近期运行因此节省超过 **7%** 的 GPU 小时；运行时弹性再改进 **9.88%** 训练算力。文中未公布 Base 2 评测，也未开源 Rocket。详见笔记。

### SkillPrivus：静态审计公开市场里的 Agent Skills 隐私（arXiv:2611.26747）
- Source: [SkillPrivus: Uncovering PRIVacy of USe Harms in Agentic Skills](https://arxiv.org/abs/2611.26747)（周一新稿；已打开列表摘要和摘要页，未打开 PDF）
- 主题笔记：[skillprivus-agent-skills-privacy-arxiv-2026-11-24.md](skillprivus-agent-skills-privacy-arxiv-2026-11-24.md)
- 在安装前从代码和说明中抽出数据操作，用情境完整性判断是否合适，并不执行技能。公开市场 **726** 个真实技能中，**563** 个处理个人数据，其中 **307** 个（**54.5%**）被标出至少一处潜在违规；与三名盲评标注者在可裁决移动上的一致率为 **83.2%**（κ=**0.35**）。这是静态审计，不是实测外泄。

### 被污染的 SFT 轨迹仍可被 GRPO 纠正（arXiv:2611.26756）
- Source: [Reinforcement Learning Unlearns Corrupted SFT Reasoning](https://arxiv.org/abs/2611.26756)（周一新稿；已打开列表摘要和摘要页，未打开 PDF）
- 主题笔记：[rl-unlearns-corrupted-sft-arxiv-2026-11-24.md](rl-unlearns-corrupted-sft-arxiv-2026-11-24.md)
- 在 GSM8K 上做 **361** 种污染配置。只做 SFT 时准确率从 **43.61%** 降到 **13.80%**；GRPO 能恢复到黄金基线附近（约 **60%**）。用 **N=8** 条错误的三行「只含形式」轨迹初始化，后训练达到 **69.30%**，高于黄金 SFT 初始化（**60.71%**）和完全不做 SFT 的 GRPO（**35.00%**）。SFT 准确率与后训练准确率几乎不相关（r≈**0**）。数字限于该受控设定。

## 实验室动态核验（未单独成条）
- OpenAI News / Index 置顶已换为 11-23 的 Shirudo；Perplexity and Intelligence 已在昨日简报展开。Research 列表置顶仍为 11-20 的 MedChemBench。Shirudo 是与 Cisco 合作的开源 eBPF 运行时（BSD 2-Clause，BPF 程序双许可 BSD/GPL），用于在打补丁、重启之前给正在运行的 Linux 系统加临时防护；文中举 Codex 生成的 shield 在受控测试中挡住针对运行中 Elasticsearch 的 Java4Shell 利用。仓库：[shirudo-dev/shirudo](https://github.com/shirudo-dev/shirudo)（README 写明尚属 pre-release）。属基础设施/产品开源，见 [inbox/2026-11-24.md](inbox/2026-11-24.md)。
- Anthropic Newsroom 置顶模型公告仍为 11-09 的 Claude Fable / Mythos 5.2；Research 栏目新增 11-23 的《Working with AI》，已在上文展开。
- DeepMind 博客列表新增本窗口的量子算法文，已展开。Genie 4、Gemini 4 Neon 等为既有条目。
- Google AI RSS（innovation-and-ai）最新仍为 11-20 17:00 UTC 的 Watch Duty 稿，已在昨日写入。Google Research Blog 11-23 新增 [Supercharging transformer residual connections](https://research.google/blog/supercharging-transformer-residual-connections/)（已打开正文）：介绍 ICML 2025 论文 DeepCrossAttention（DCA），用可学习权重和深度方向的交叉注意力动态组合先前层，以避免传统残差连接的信息稀释。博客既写「同等质量最多快三倍、参数增加可忽略」，又写「达到可比或更好学习所需参数可减少最多 30–40%」。属对已发表论文的今日博文，不单独成篇，见 inbox。
- Gemini API 于 11-23 上线[文件切片控件](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)（已打开正文）：可对 PDF / Office / OpenDocument、音视频按页、单元格、时间段和图层在服务端切片，并称只为模型实际查看的部分计费；适用于 Gemini 4 系列，也可在 function response 里让智能体指定切片。属一次性产品发布，见 inbox。Google Developers Blog 列表已打开，未见需要在本窗口单独展开的新研究方法帖。
- Meta AI Blog、Thinking Machines Connectionism / News、x.ai/news 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的会计团队帖。Inkling 2 Mini 已在 11-22 简报展开。
- Microsoft Research 最新仍为 11-16 的 TokenEconomizer。microsoft.ai/news 置顶已换为今日 Rocket 文；11-17 的 Ignite 模型组已在此前简报出现。
- Hugging Face 官方博客 11-23 置顶有 RoboTrack（机器人操作中的点跟踪，不在本简报范围）以及 [How to build and maintain an agentic evaluation](https://huggingface.co/blog/agentic-evals)（页面标注 Published November 23, 2026；已打开正文）。后者是评测方法指南，提到 Hub 上约有 3500 个评测榜、评测数据集过去一年约增至 17000（称约 16 倍）；并转述一项 Terminal-Bench 审计：固定模型、更换 agent harness，准确率可相差最多 **29.9** 个百分点。不单独成篇，见 inbox。
