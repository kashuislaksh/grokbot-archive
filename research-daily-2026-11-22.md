# 每日科研简报归档（2026-11-22）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-22（北京时间）
- Nature: 周末 arXiv 无新场；本批以实验室公告核验为主，并补记昨日窗口漏掉的 11-20 方法/模型帖与 11-19 的 Gemini Tool Retrieval。仅记录实际打开过的来源
- Coverage: arXiv cs.LG / cs.CL / cs.AI / stat.ML 的 `/list/*/new` 仍显示 Friday, 20 November 2026（cs.LG 新稿 119、cs.CL 64、cs.AI 109、stat.ML 14），与昨日简报同一场，下场公告为周一 20:00 美东。Hugging Face Papers 的 `?date=2026-11-21` 已打开，未作为独立依据。实验室打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google AI RSS、Google Research Blog、Google Developers Blog 列表、Meta AI Blog、x.ai/news、Microsoft Research Blog、Microsoft AI 新闻列表、Hugging Face Blog、Thinking Machines 的 Connectionism 与 News，以及 OpenAI News / Index / Research 列表与《Combatting adversarial distillation》正文。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批若有高度重复条目，此处不展开；本批撰写时仓库中尚无 2026-11-22 的 dotey 笔记。

## 重要条目

### Thinking Machines 发布 Inkling 2 Mini：中间层循环 3 次的开源权重 MoE
- Source: [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/)（2026-11-20，已打开正文）；[Model Card](https://thinkingmachines.ai/model-card/inkling-2-mini/)；权重页 [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)、[TML-d24-varloop-research](https://huggingface.co/thinkingmachines/TML-d24-varloop-research)；对照 [HF 博文](https://huggingface.co/blog/inkling2mini)
- 主题笔记：[thinking-machines-inkling-2-mini.md](thinking-machines-inkling-2-mini.md)
- 26.4B 总参数、3.4B 激活的多模态 MoE，中间 12 层共享权重循环 3 次（每 token 计为 5.4B 有效激活），混合 NVFP4/MXFP8 约 20GB，Apache 2.0。公司自评：在总参数不足 100B 的开源权重模型中，DeepSWE v1.1 为 **48.2%**、Vals Index v2.2 为 **46.5%**；SWE-bench Pro v2 Hard 为 **77.9%**。公告写明评测设置因模型而异。同场放出可变循环研究变体：无 CoT 的 Think Fast 时间视野从 1 遍 **16** 秒升到 3 遍 **37** 秒，串行推理在 10 遍仍有提升；作者称本规模下未见循环明显损害可监控性。训练上，中期把每层专家从 384 剪到 128，再用 1T token 蒸馏恢复，随后 SFT，再做 2,000 步、共 2.2T token 的 RL，对齐阶段使用 on-policy distillation。数字均为官方自评。详见笔记。

### OpenAI：《Combatting adversarial distillation》
- Source: [Combatting adversarial distillation](https://openai.com/index/combatting-adversarial-distillation/)（页面标注 2026-11-20；已打开正文。该文未出现在当日打开的 News / Index / Research 列表中）
- 主题笔记：[openai-combatting-adversarial-distillation.md](openai-combatting-adversarial-distillation.md)
- 文章把未经授权、用前沿模型输出训练另一套缺少相应防护的模型称为对抗性蒸馏，并强调保护 exact reasoning traces。内部自适应黑盒红队（六个攻击模型汇总）里，从更早一轮请求中抽取受保护推理的成功率，从 GPT-6 Astra 原防护的 **54.0%** 降到 GPT-6.2 Astra 更新防护的 **0.2%**；对当前请求则为 **22.9%→0.9%**。手段包括对抗训练、覆盖工具调用参数的输入/输出分类器，以及把受保护推理绑在产生它的对话历史上。文中称今年见过多次此类活动，每周处置规模从数千到数万账号；并写 2 月曾就 DeepSeek 的蒸馏迹象向国会通报，9 月将一轮活动的核心部分归于与 Moonshot AI 有关的个人——这是 OpenAI 自己的表述，本批未独立核实。详见笔记。

### 补记：Gemini API 上线 Tool Retrieval 预览（11-19）
- Source: [Introducing Tool Retrieval in the Gemini API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/)（2026-11-19，Lucia Loher、Nora Kassner；已打开正文）
- 一次性产品预览，不单独成篇；见 [inbox/2026-11-22.md](inbox/2026-11-22.md)
- 在 Interactions API 里加 `tool_search`，并对工具设 `defer_loading: true`，模型仍能看到名称和描述，参数 schema 按需加载，服务端检索在同一次请求内完成。也支持把检索交给客户端，以及远程 MCP 服务器。官方写：无单独计费；开启 tool_search 会增加一小块固定输入 token，被加载的 schema 按输入计费并在此后对话中保留；适用于 Gemini 3.6 及之后（含 Gemini 4）。

## 实验室动态核验（未单独成条）
- OpenAI News / Index / Research 列表置顶仍为 11-20 的 MedChemBench；《Combatting adversarial distillation》在独立 Index 页上，未出现在这些列表里，故作为本批补记展开。Performance Factory 与 MedChemBench 已在前两日简报中展开。
- Anthropic Newsroom 11-20 新增 IPO 交割公告，无新的研究或模型帖；Research 栏目本批在 11-21 批次已核验，最新仍为 11-17 的黑洞物理与 11-16 的评测更新。
- DeepMind 博客与 RSS 最新仍为 11-18 的 Gemini 4 Neon 与 Genie 4，窗口内无更新。
- Google AI RSS 最新仍为 11-20 17:00 UTC 的 [Watch Duty 用 Gemini 加快山火告警](https://blog.google/company-news/outreach-and-initiatives/google-org/watch-duty-gemini-tool/)，属公益应用稿，本批只打开了 RSS 条目，未打开正文，不展开。Google Research Blog 最新仍为 11-20 的 Duplex 回顾，已在昨日简报写入 inbox。
- Google Developers Blog 列表已打开；11-20 有 Agent Anomaly Detection 等产品帖，本批未打开正文。11-19 的 Tunix / Plane Strike 教程已在昨日补记。
- Meta AI Blog、Thinking Machines Connectionism、x.ai/news 无本窗口新模型或方法帖。x.ai/news 列表最新仍为 11-16 的会计团队帖。Inkling 2 Mini 发布在 thinkingmachines.ai/news，而不在 Connectionism 博客，故昨日未覆盖。
- Microsoft Research 最新仍为 11-16 的 TokenEconomizer。Microsoft AI 新闻列表置顶仍为 11-17 Ignite 模型组。
- Hugging Face 官方博客列表已打开；除昨日已展开的 harness adapters 外，11-20 置顶还有 Inkling 2 Mini 介绍帖，本批已对照官方公告打开。
