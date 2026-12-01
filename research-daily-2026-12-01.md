# 每日科研简报归档（2026-12-01）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-01（北京时间）
- Nature: 周二早间。已打开的 arXiv /list/*/new 已换到 Monday, 30 November 2026：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 新稿分别为 218、119、176、16、7，交叉投稿分别为 176、69、234、28、10。这是感恩节后延误的周日场与常规周一场一并公布的大场；[localtime](https://arxiv.org/localtime) 在本批核验时写 Mon, 30 Nov 2026 19:45 EST，并写下一场最早在周二 20:00 EST（北京时间周三 09:00）公布。实验室侧同日有 Microsoft 遗忘对抗评估博文、Ai2 Olmicro 发布，以及 OpenAI / Anthropic 的超级智能控速声明（后者已由当日 @dotey 早批展开，本批不重复成文）。仅记录实际打开过的来源。
- Coverage: 打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Monday, 30 November 2026）以及 localtime。也打开了 OpenAI News / Research / Index 与声明正文，Anthropic Newsroom / Research 列表，DeepMind 博客列表，Google Research Blog 列表，blog.google/innovation-and-ai/ 栏目页，Google Developers Blog 列表，Meta AI Blog，Microsoft Research Blog 及其 11-30 遗忘博文与对应论文摘要页（[arXiv:2608.21606](https://arxiv.org/abs/2608.21606)），microsoft.ai/blog，Hugging Face Blog 列表，Thinking Machines Connectionism 与 News，x.ai/news，Mistral News，Cohere Blog 及其 harness 概念文，Ai2 研究博客、Olmicro 博文、Beyond the Model 介绍页与技术报告页，以及 Apple Machine Learning Research 首页。信息几何、最优传输、目标跟踪与量化金融不在本简报范围；本场中的 Prompt Geometry / Fisher 度量文、空间碎片跟踪文、PPO 组合配置文均未收入。当日 @dotey 早批仍在入库，已见到并将本批与之高度重复的 OpenAI / Dario 控速声明只一句指向既有笔记，不展开。

## 重要条目

### 1. Microsoft：标准遗忘分数很高，对抗提问仍能把事实问回来

11-30 博文 [Forgotten, or just hidden? Stress testing how AI models unlearn](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/)（已打开正文）介绍与 UMass Amherst 合作的论文 [Can LLMs Truly Forget? Revealing Unlearning Gaps Through Adversarial Evaluation](https://arxiv.org/abs/2608.21606)（本批打开了摘要页；该稿提交于 2026-08，不是本场新稿，新闻窗口是今天的博文）。在 TOFU、Llama-3.2-3B-Instruct 上统一比较六种遗忘方法后，对表现较好的微调方法做对抗恢复：NPO / SimNPO / AltPO 的 Forget Quality 为 0.919–0.999，四者平均攻击成功率（ASR）仍为 72.8%–84.3%，从未遗忘的基线是 87.5%。干净的七种语言转述泄漏只有 2.95%。详见 [microsoft-unlearning-adversarial-eval.md](microsoft-unlearning-adversarial-eval.md)。

### 2. Ai2 发布 Olmicro：开放的小规模混合模型套件

11-30 博文 [Introducing Olmicro](https://allenai.org/blog/olmicro)（已打开正文）发布五档完全开放的基座模型（275M、450M、810M、1.4B、2.7B），混合架构为 80% 循环 Gated DeltaNet + 20% 全注意力，去掉位置编码，上下文到 64K，并释放 1,707 个中间 checkpoint 以及训练数据、代码和评测。2.7B 在 OlmoBaseEval 五簇平均 56.5，与 SmolLM3 3B 的 56.7 接近，但训练 token 为 5.27T（对照 11.2T）。直接对基座做 400 步 RL 后，2.7B 的 MATH-500 从 37.4% 升到 77.3%，AIME 2026 从 1.5% 升到 14.5%；Dolci 3 Think SFT 后 AIME 2026 为 35%。这是 [Beyond the Model](https://allenai.org/blog/beyond-the-model) 一周四弹的第一弹，其余三弹本批尚未发布。技术报告页 [Olmicro: Scaling Down to Accelerate the Science of Language Models](https://allenai.org/papers/olmicro) 已打开。详见 [ai2-olmicro.md](ai2-olmicro.md)。

### 3. Anthropic：良性 RL 会放大潜伏后门

本场新稿 [Benign Reinforcement Learning Can Amplify Latent Backdoors](https://arxiv.org/abs/2611.35190)（已打开摘要页；Chen Lai、Nicholas Carlini、Javier Rando、Yiming Zhang，单位为 Anthropic / Anthropic Fellow Program）。SFT 阶段植入的「调用攻击者控制的 oracle」在 SFT 后攻击成功率只有 0–0.2%，随后在不改 RL 数据、奖励或训练循环的 GRPO 中，训练分布上上升到 40–98%，留出集 13–30%。实验对象是 Qwen3-8B 与 Claude Haiku 4.5。传统 guard 模型不标记该机制；经迭代改写提示后，LLM 审计员精度仍只有 4.5%。详见 [benign-rl-latent-backdoor-amplification.md](benign-rl-latent-backdoor-amplification.md)。

### 4. 内生遗忘：固定训练集上的 on-policy RL 仍会忘掉已学会的行为

本场新稿 [Endogenous Forgetting in RL Post-Training](https://arxiv.org/abs/2611.35529)（已打开摘要页；Jingyan Shen 部分工作完成于 MSR NYC 实习，Stephanie Milani、Akshay Krishnamurthy、Jordan T. Ash 单位为 Microsoft Research NYC）。即便 prompt 从固定数据集 i.i.d. 抽样，策略变化也会改变产生非零优势的有效数据分布。作者先把一次 RL 跑到的成功轨迹按时间顺序做 SFT，遗忘和解覆盖都差于打乱顺序；再在多个推理任务和模型族上用成功轨迹回放，可减轻遗忘与 prompt 级震荡，达到相当或更高的最终 pass@1，并明显提高解覆盖。详见 [endogenous-forgetting-rl-post-training.md](endogenous-forgetting-rl-post-training.md)。

### 5. TRACE：按工具相关性压缩 agent 的 schema KV cache，并给出 conformal 保证

本场新稿 [Tool-Relevance-Aware Cache Eviction with Conformal Guarantees for Agentic Inference](https://arxiv.org/abs/2611.34954)（已打开 cs.LG 新稿列表中的摘要；Qi Luo、Kunlin Li、Ziwen Wang、Dongsheng Wang、Yun Chen）。在 Berkeley Function Calling 上，一轮大约暴露 28 个工具，参考调用平均只用 1.7 个；未调用工具的 schema cache 占前缀 77%–86%，在 prefill 时整段去掉则任务成功率基本不变，同等数量随机删除则会崩溃。TRACE 用轻量预测器排序本轮工具，只预填需保留的 schema，再用 conformal 层按风险预算校准保留规模。尽力点保留基础前缀的 17%、长上下文前缀的 25%，代价为 3–5 分；在风险预算 α=0.10 时，四个模型–上下文设定都选到已部署保留规模家族中的压缩成员，仅驱逐即可达 3.9–6.2 倍压缩。本批未另开主题笔记，数字以摘要为准。

### 6. Harness Tax：换一套 GUI agent harness，分数可反向摆动并改变模型排名

本场新稿 [Harness Tax for GUI Agents](https://arxiv.org/abs/2611.36377)（已打开摘要；22 页）。作者把固定模型从定制 harness 换到另一套时的显著掉分称为 Harness Tax，并给出可组合的 Harness² 框架（126 种配置，覆盖动作接口、输出协议和观察–历史表示）以及综合平均分与跨 harness 波动的 Harness Index。八个开源与闭源模型上看到模型各自偏好的接口，历史压缩会降低平均分。在 55 道固定任务的探索性对照里，只改动作接口就让两个模型的分数朝相反方向移动超过 50 个百分点，并颠倒排名。校验反馈能在重试限额内纠正绝大多数格式错误；SFT 能提高所有被评估组件设置下的平均分。本批未另开主题笔记。

## 与当日 @dotey 早批重叠、本批不展开

- OpenAI 11-30 声明 [People must remain in control of the future](https://openai.com/index/people-must-remain-in-control-of-the-future/)（本批已打开正文；Sam Altman、Greg Brockman 与 OpenAI 署名）已由当日 @dotey 早批写成 [openai-people-must-remain-in-control.md](openai-people-must-remain-in-control.md)。
- 同日 Dario Amodei 的 [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) 已写成 [dario-pace-the-frontier-part-2.md](dario-pace-the-frontier-part-2.md)。本批未再打开 Dario 原文，只确认笔记存在与标题，不转述其数字。

## 实验室动态核验（未单独成条）

- OpenAI News 列表 11-30 置顶即为上述控速声明；其下仍为 11-24 蛋白质设计与 Astra 寻行星等既有条目。声明中提到公开困惑度进展，对应的 [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) 已在 11-22 / 11-23 简报覆盖，本批未再打开、不回采数字。
- Anthropic Newsroom 页眉日期为 December 1, 2026（与此前几天一样，像是页面当日日期）。置顶研究/模型公告仍为 11-09 的 Claude Fable / Mythos 5.2。Research 列表置顶仍为 11-17 的黑洞物理题。本批未见除 Dario 个人站点文章之外的新研究稿。
- DeepMind 博客列表置顶仍为既有的 Gemini 4 Neon、质谱技能文、量子算法智能体文等 11 月稿，无带具体日期的本窗口新标题。
- Google Research Blog 列表 11-30 有 [Bringing climate risk into focus with GenFocal](https://research.google/blog/)（本批只在列表页见到标题与日期，未打开正文）。属气候风险 / 生成式 AI，与本简报方向关系弱，不展开。11-25 社交推理文已超出约 24–48 小时窗口，此前简报已处理。
- blog.google/innovation-and-ai/ 栏目页本批打开后主要是导航，未见可核验的本窗口新研究长文日期列表。Google Developers Blog 列表 11-30 有一篇关于用 MaxText / JAX 在最多 8,192 颗 Ironwood 芯片上对 DeepSeek-V3 类 MoE 做训练扩展的工程帖（本批只在列表页见到日期与摘要，未打开正文），属基础设施，不展开。其下 11-24 Agent Retrieval、11-23 等为既有产品/工程帖。
- Meta AI Blog 可见条目仍为数月前的 Muse / TRIBE 等，无本窗口新稿。
- microsoft.ai/blog 最新仍为 11-23 的 RL infrastructure 与 11-17 模型发布等既有条目。
- Thinking Machines Connectionism 最新仍为 11-13 的 End-to-End 4-Bit Training；News 最新仍为 11-24 的预测智能体文。x.ai/news 无本窗口新模型或方法帖。
- Mistral News 可见条目仍为更早的融资 / 合作稿，无本窗口新研究长文。
- Cohere Blog 11-30 有概念介绍 [What is an agent harness and why does it matter?](https://cohere.com/blog/what-is-an-agent-harness)（已打开正文），是对企业读者的术语说明，没有新方法或评测数字，不展开；与本场 Harness Tax 论文分开记录。
- Ai2 除 Olmicro 与 Beyond the Model 介绍外，11-25「科学家如何为科研智能体划界」已超出本窗口中心，此前已见过标题，本批未再打开正文。
- Apple Machine Learning Research 首页研究亮点最新可见 11-05，无本窗口新文。
- Hugging Face 官方博客列表可见既有 Nemotron 3.5 Parse、Harness adapters、Loop Behind 等，日期均在约 5 天或更早，本批未再打开这些正文。
- 本场还有若干同方向、本批已读摘要但不展开的论文，避免把简报撑满，例如：PSE 把工具使用拆成规划 / 选择 / 执行（[arXiv:2611.36134](https://arxiv.org/abs/2611.36134)，摘要称替换规划组件对任务成功率打击最大）；MemRSI 以递归策略–harness 演化学习记忆智能体（[arXiv:2611.36706](https://arxiv.org/abs/2611.36706)）；Diagnosing and Stabilizing RLVR Training through Entropy Dynamics（[arXiv:2611.36306](https://arxiv.org/abs/2611.36306)）；Agent Smith / SCAN-MCP 对 10,121 个 MCP 服务器做组合工具安全分析（[arXiv:2611.36552](https://arxiv.org/abs/2611.36552)）。以上数字均来自已打开的列表或摘要，未打开 PDF。
