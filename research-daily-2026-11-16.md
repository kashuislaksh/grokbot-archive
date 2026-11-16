# 每日科研简报归档（2026-11-16）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-16（北京时间）
- Nature: 实验室公告与方法帖；仅记录实际打开过的来源
- Coverage: 今日 arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 仍显示 Friday, 13 November 2026 挂牌；cs.LG `/recent` 同样停在该场。Hugging Face Papers 的 11-14 / 11-15 / 11-16 日期页内容与 11-13 场重复，周末与周一早无新挂牌（arXiv 下场公告为周一 20:00 美东）。实验室博客打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google AI 博客与 RSS、Gemini 模型栏目、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog、Hugging Face Blog、OpenAI Release Notes 与 Science 栏目。Microsoft Research feed 本批 HTTP 500。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。

## 重要条目

### OpenAI 开设科学博客，首篇客座是格点上的标准模型候选定义
- Source: [Our new blog for science](https://openai.com/index/our-new-blog-for-science/)（2026-11-15）、[A step toward defining the Standard Model on a lattice](https://openai.com/index/step-toward-defining-the-standard-model/)（Nathaniel Craig，2026-11-15）、[Newsroom Science](https://openai.com/news/science/)、预印本 [arXiv:2610.09093](https://arxiv.org/abs/2610.09093)（2026-10-06，已打开摘要页）
- 主题笔记：[openai-science-blog-lattice-standard-model.md](openai-science-blog-lattice-standard-model.md)；开博客本身见 [inbox/2026-11-16.md](inbox/2026-11-16.md)
- 11-15 宣布新开科学博客，用于发布发现、方法和科研人员的使用经验。首篇客座作者是 UCSB / KITP 的 Nathaniel Craig（OpenAI 访问科学家）。他写：已有一套为标准模型做非微扰格点定义的策略，但当时未能在所需情形全部证明；GPT-6 Astra 对把该策略做成可工作的构造至关重要，建议了把力场搬到更细网格的方式，表明比较会收敛，并在细部证明上起主要作用。格点场论学者 Maarten Golterman、Andreas Kronfeld、Yigal Shamir 审看了证明并追问。作者把结果称为有限格距下的**候选**定义，并写明这更像原则上的答案：还需要专家对话，尚不能用于现实格点模拟，有限格距下的 reflection positivity 仍待查。对应预印本是 10 月的 *A gauge-invariant measure for lattice chiral fermions*。文中引用的 OpenAI Yang-Mills 存在性工作本批未打开。

### Thinking Machines：Inkling 2 Small 从预训练到最终 RL 用同一套原生 4-bit 前向
- Source: [End-to-End 4-Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)（Jack Cook 与 Thinking Machines Lab，2026-11-13）
- 主题笔记：[thinking-machines-end-to-end-4bit-training.md](thinking-machines-end-to-end-4bit-training.md)
- 昨日实验室扫描未覆盖 thinkingmachines.ai。作者写，Inkling 2 Small 是他们所知最大的、全程采用原生 4-bit 前向的模型：MoE 专家层前向用 NVFP4，反向用 MXFP8 并做再量化与随机舍入；数值格式从预训练一直用到最终 RL rollout，交付量化 checkpoint 时不必再校准。全程 NVFP4 会明显打伤 compute efficiency，只量化前向的权衡更好。最大作业上，相对全程 MXFP8，预训练墙钟加速 **8%**、RL 加速 **20%**；预训练大约损失 **2%** CE，RL 上称未见可辨的 reward 差异。最后 **16.6%** 的层保持 MXFP8。文中提到该模型在 GB300 NVL72 上预训练 **68** 小时，但明确说数值方案只是整栈改进中的一块。未见配套代码仓。

## 实验室动态核验（未单独成条）
- arXiv 与 Hugging Face Papers 仍为 Friday, 13 November 2026 场；11-14 简报已覆盖该场论文，本批不重复展开。
- Anthropic Newsroom 置顶研究/模型公告仍是 11-09 的 Fable / Mythos 5.2；Research 栏目最新仍是 11-13 的 [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)，昨日已写过，不重复。
- DeepMind RSS `lastBuildDate` 仍为 2026-11-12 的 Gemini 4 Hydrogen；Google AI RSS 同样停在 11-12。Google Research Blog 最新仍是 11-13 的 Antigravity /teamwork，此前已有笔记。Meta AI Blog、x.ai/news、Microsoft Research Blog、Hugging Face 官方博客（最新注明日期的仍是 11-13 的 SimReady / XYBench / llama.cpp v1.0.0）未见 11-13 之后的新模型或方法帖。OpenAI Release Notes 最新仍是 11-13 的 ChatGPT Wallet，昨日已写。
- 核对过美团 [LongCat-2.5 开源说明](https://tech.meituan.com/2026/11/10/Meituan-LongCat-2.5-Open-Source.html) 与 [Hugging Face 仓库及提交记录](https://huggingface.co/meituan-longcat/LongCat-2.5/commits/main)：官方开源与权重上传日期为 11-10，超出本批窗口，不展开。11-15 The Decoder 的报道是滞后转述。
