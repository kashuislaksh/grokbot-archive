# 每日科研简报归档（2026-12-06）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-06（北京时间）
- Nature: 周日早间无新的 arXiv 场次。已打开的 /list/*/new 仍显示 Friday, 4 December 2026，与昨日简报同一场：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 新稿分别为 114、71、113、11、1。本批核验 [localtime](https://arxiv.org/localtime) 时写 Sat, 05 Dec 2026 19:36 EST；下一档投稿截止是周一 14:00 EST，新稿最早周一 20:00 EST（北京时间周二 09:00）公布。按 [Availability of submissions](https://info.arxiv.org/help/availability.html)（已打开）：投稿通常在周日到周四公布，周五、周六无公告；周四 14:00–周五 14:00 ET 的投稿在周日 20:00 ET（北京时间周一 09:00）公布，本批运行时周日场尚未挂牌。实验室侧同窗口有 MiniMax 12-05 的 Finance Last Exam，以及 OpenAI 与 Anthropic 12-05 就近期密码学发现发表的联合声明。仅记录实际打开过的来源。
- Coverage: 再次打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（仍为 Friday, 4 December 2026）以及 localtime 与可用性说明页。实验室打开了 OpenAI News 列表与 12-05 联合声明正文，OpenAI Research 栏目页（无本窗口新方法稿），Anthropic Newsroom 与 Research 列表，以及 Anthropic 同文声明。Newsroom 页眉日期为 December 6, 2026，与以往周末一样像是页面当日日期，其下列出的研究/模型公告仍从 11-09 的 Claude Fable / Mythos 5.2 起；Research 列表置顶仍可见 12-04 Kaplan 文与 12-03 中期选举使用情况等既有条目，本批不再回采。也打开了 DeepMind 博客列表与 RSS（RSS 最新为 12-01 17:01 UTC 的 CellGemma，其次是同日 16:58 UTC 的 Antigravity 文献技能文，均已超出本窗口中心，且 CellGemma 属癌症研究模型，未展开）、Google Innovation 栏目页、blog.google RSS（最新为 12-03 的 Googlebook 更新、Pillowfort 与已在 12-04 简报展开的 Gemini API 中途指令）、Google Research Blog 列表（最新仍为 12-04 Commitment Tuning）、Google Developers Blog 列表（可见既有 Gemini Enterprise 鉴权、A2UI、AI Studio 安卓应用等产品/工程帖，本批只在列表页见到标题与摘要，未打开正文）、Meta AI Blog、Microsoft Research Blog（最近一篇仍为 11-30 遗忘应力测试）、microsoft.ai/blog（可见 12-03 的 MAI Transcribe 2.5，属语音识别产品更新，未打开正文）、Hugging Face Blog 列表（可见 Forge V2.0 转载，以及 12-04 的 Ash 与 12-03 的 Qwen 4 on-device / Molmo 3 等；后几条未打开正文）、Thinking Machines Connectionism 与 News 列表（分别仍为 11-13 与 11-24，无新稿）。Ai2 最新研究列表无本窗口更新。MiniMax 研究博客列表、Finance Last Exam 博文和项目站已打开。也打开了 x.ai/news、Mistral News、Cohere Blog 和 Apple Machine Learning Research 列表。信息几何、最优传输、目标跟踪与量化金融方法论文不在本简报范围。本批运行时 sources/2026-12-06.md 与 inbox/2026-12-06.md 尚不存在，未见当日 @dotey 早批入库。12-05 密码学联合声明是对 12-04 早批已入库笔记的补记，不另起一篇。

## 重要条目

### 1. MiniMax 发布 Finance Last Exam：8 个前沿模型在 MD 硬门控下没有一个达到 40 分

12-05 博文 [Finance Last Exam — Can Frontier AI Survive an MD’s Final Sign-Off?](https://www.minimax.io/blog/finance-last-exam)（已打开正文；研究博客列表标注 2026-12-05）介绍 FLE v1.0。这是与约 40 位从业者共同构造的机构金融智能体基准，覆盖 PE 与基本面、战略咨询与商业尽调、资管与风险、保险与精算、投行 5 个方向，共 28 个按小时到按天计的工作流、1,335 条原子检查和 89 条 MD 级硬红线。项目站 [financelastexam.ai](https://financelastexam.ai) 已打开；页内未见单独的技术报告 PDF，可执行题包作为受控私有套件保留。

每个任务配 Brief（主榜，像上司两三句话派活）和 Detailed（约 1,100 字入职说明书）两种提示，在断网容器里评 8 个模型：Claude Opus 5.5、GPT-6.2 Astra / Sol、Gemini-4 Neon / Carbon，以及开权 / 大中华区的 MiniMax M4 内部预览、Kimi K3.1 Pro、DeepSeek-V4.1 Flash。评审是 Anthropic、OpenAI、Google 三家模型组成的盲评团，作者写席上没有 MiniMax。Brief 不计红线时，8 模型均分 49.8，5 个闭源旗舰在 54.0–59.4；加上硬门控后，每个模型都掉 19.8 到 24.8 分，均分 27.6，0/8 达到 40（Opus 5.5 最高 38.3）。给详细说明书平均能把门控分提高 18.0 分，但 Brief 与 Detailed 消耗的轮次和墙钟时间几乎一样，所以不是简短提示下模型少算。机械检查与判断检查的 Brief 通过率均分是 59.3% 对 48.8%。开权模型里 M4 预览 Overall 门控分 28.9，相对 Kimi 高 5.0 分（95% CI +0.5 到 +10.2）。作者把主要瓶颈写成：缺少逐步手册时的自主金融判断、在污染资料室里坚持权威来源，以及跨文件交付的零缺陷工程。这是智能体评测，不是波动率或因子方法论文。详见 [minimax-finance-last-exam.md](minimax-finance-last-exam.md)。

### 2. OpenAI 与 Anthropic 点名：未发布模型各自发现了部分现网密码的数学弱点

12-05 [OpenAI 声明](https://openai.com/index/joint-statement-recent-advances-cryptography/) 与 [Anthropic 同文](https://www.anthropic.com/news/joint-statement-cryptography)（均已打开正文）确认：两家在测试未发布模型时，分别发现了保护互联网的部分密码学中的弱点；弱点在底层数学里，而且一直存在。声明称这不影响 NIST 后量子标准，也不是对公众的立即威胁，并且就是美国政府 12-02 公告里提到的发现。两家把自身系统迁移从「数年之后」提前到 2027 年上半年，关键系统更早完成；已限制对发现的访问，加强最强模型周围的安全，不公布方法或确切发现时间，并加强对商业模型和内部模型的防护。声明把此事与 Anthropic 近期格子密码论文明确分开，并引用 Shafi Goldwasser「本周」一文，作为「减慢正当研究并不会阻止对手做出类似发现」的依据。

Goldwasser 的 Fortune 文章 [In the age of AI and quantum computing, we need more cryptography, not less](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)（2026-12-04 10:30 ET，已打开全文）根据「今天能看到的证据」认为密码学的数学基础并没有崩塌，并写下了与声明几乎同一句的判断：减慢正当研究，并不会阻止潜在对手独立做出类似发现。12-05 声明仍未点名算法。此事补进既有笔记 [us-pqc-ai-disclosure-2026-12.md](us-pqc-ai-disclosure-2026-12.md)，不另起一篇。

## 实验室动态核验（未单独成条）

- OpenAI News 置顶即上述 12-05 声明；其后仍为 12-03「How we measure alignment」等既有条目。Research 栏目页可见的 GPT-6.2 等发布说明均早于本窗口。
- Anthropic Newsroom 页眉日期为 December 6, 2026（页面当日日期），未见除 12-05 声明外的新新闻稿。Research 列表最新方法文仍为 12-04 Kaplan 的 pacing the frontier，已在昨日简报展开。
- DeepMind 博客列表与 RSS 最新仍为 12-01 的 CellGemma 与 Antigravity 文献技能文，昨日已见、未展开；其后无新稿。Gemini 4 Live 在月份栏里仍可见，RSS 日期为 11-18，不在本窗口。
- Google Research Blog 最新仍为 12-04 Commitment Tuning，已在昨日简报展开。blog.google RSS 12-03 尚有 Pillowfort（Google Labs 实验性做游戏工具）和 Googlebook 系统更新，属产品/实验工具，未打开正文。Developers 列表未见需展开的本窗口新研究长文。
- Meta AI Blog、Microsoft Research（仍为 11-30）、Thinking Machines News / Connectionism、x.ai/news 无本窗口新模型或方法帖。microsoft.ai/blog 可见 12-03 MAI Transcribe 2.5，只在列表页见到标题与日期，未打开正文。
- Hugging Face 官方博客列表可见 12-04 Ash（端侧 Physical AI）与 12-03「Welcome Qwen 4」on-device 介绍，昨日已见过 Qwen 4 条目且未打开；本批仍不打开，避免用产品介绍凑数。
- MiniMax 研究博客除 FLE 与已覆盖的 M4 / Forge V2.0 外无更新。Ai2 最新仍为 12-03 Molmo 3。
- Mistral News 最新可见 12-03 的 Crash Dynamics（物理基础模型），已超出本窗口中心，且不在 LLM / Agent 方法主线上，未打开正文。Cohere Blog 可见 12-04「The Cohere effect」与「Sovereign AI in Germany」，从标题看属文化/政策稿，未打开正文。Apple Machine Learning Research 首页可见的是年份为 2026 的论文条目，无本窗口新文日期。
