# Karpathy 七仓库学习路径：从反向传播到通宵跑研究的智能体（兼转发热点核对）

- Source（中文转载）: [@F5Adon / adon](https://x.com/F5Adon/status/2116475548549669005)（2026-10-31 18:21 SGT / 10:21 UTC），约 **866** 赞、**1148** 收藏、~4.49 万浏览（抓取时）
- Source（英文原帖）: [@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2114787292590010870)（2026-10-26 18:32 UTC / 2026-10-27 02:32 SGT），约 **3808** 赞、**6072** 收藏、~22.6 万浏览（抓取时）
- Date: 2026-11-01（归档核对）
- Tags: Karpathy, micrograd, nn-zero-to-hero, minbpe, nanoGPT, llm.c, nanochat, autoresearch, LLM 学习路径, 开源
- 附带引用（**不归档正文**）：原帖 quote 了同作者更早的 X Article [Karpathy-Style Knowledge Stack: Hermes, MiniMax M3 and Obsidian](https://x.com/Mr_Buzzoni/status/2066904909849440434)——与七仓库无关的 Hermes/Obsidian 推广，仅作来源链记录。
- 视频：原帖与中文转载共用同一 24s 视频（`13_2114787208045510656`）；**F5Adon 帖内未署名原作者**，为未标注出处的中文翻译转载。

## 中文转载全文（意见，非已核实事实）

> 天哪，Karpathy 在 GitHub 上免费放了一个完整的 AI 学位课程
>
> 7 个仓库，306,741 星标，而且按正确顺序学习，它们会带你从反向传播到能通宵运行研究的智能体 。
>
> 每个仓库都是前一个的下一层。仓库地址👇

（配 24s 视频，内容抄自下方英文原帖。）

## 英文原帖全文（意见，非已核实事实）

> holy f\*ck, Karpathy put an entire AI degree on GitHub for free
>
> 7 repos, 306,741 stars, and in the right order they take you from backprop to agents that run research overnight
>
> each repo is the next layer of the one before
>
> 1. micrograd -> how a neural net actually learns
> backprop in about 100 lines of Python
> ↳ https://github.com/karpathy/micrograd
>
> 2. nn-zero-to-hero -> the video course
> his lecture notebooks, from one neuron to GPT
> ↳ https://github.com/karpathy/nn-zero-to-hero
>
> 3. minbpe -> how text turns into tokens
> the tokenizer every LLM starts with, in clean minimal code
> ↳ https://github.com/karpathy/minbpe
>
> 4. nanoGPT -> your own GPT
> the simplest repo to train and fine-tune one
> ↳ https://github.com/karpathy/nanoGPT
>
> 5. llm.c -> the same training with nothing hidden
> raw C and CUDA, no PyTorch underneath
> ↳ https://github.com/karpathy/llm.c
>
> 6. nanochat -> a full chat model end to end
> GPT-2 level training cost ~$43,000 in 2019
> here it's about $48
> ↳ https://github.com/karpathy/nanochat
>
> 7. autoresearch -> agents that do the research
> an agent edits the training code, trains for 5 minutes, keeps what improved and repeats all night
> ↳ https://github.com/karpathy/autoresearch
>
> train one GPT from scratch and you become the person who gets handed the AI project, along with the raise that comes with it
>
> the classroom half of the same degree, what Stanford actually teaches about AI, is below ↓

## 核实：七仓库表（2026-11-01 GitHub API）

七仓均存在于 `karpathy/` 下，**均未 archived**。星标合计 **308,285**（帖内写 306,741；相差约 **+1,544**，合理为发帖后继续涨星，非捏造数量级错误）。

| 顺序 | 仓库 | Stars | License | 最近 push | 一句话（据 README / GitHub description） | 备注 |
|---|---|---:|---|---|---|---|
| 1 | [micrograd](https://github.com/karpathy/micrograd) | **18,393** | MIT | 2026-08-03 | 极小的标量 autograd + 类 PyTorch 的微型神经网络库；反向传播约 100 行 Python | 描述与帖子一致 |
| 2 | [nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) | **25,142** | MIT | 2024-08-18 | YouTube 课程「Neural Networks: Zero to Hero」配套 notebook（从神经元到 GPT） | 偏课件合集；最近代码活动较旧 |
| 3 | [minbpe](https://github.com/karpathy/minbpe) | **10,961** | MIT | 2024-07-01 | 干净、最小的字节级 BPE tokenizer 实现（LLM 常用分词算法） | 与帖子一致 |
| 4 | [nanoGPT](https://github.com/karpathy/nanoGPT) | **64,298** | MIT | 2025-11-12 | 训练/微调中等规模 GPT 的最简最快仓库之一 | README **2025-11 起标明 deprecated**，建议改看 **nanochat**；仍留作历史参考 |
| 5 | [llm.c](https://github.com/karpathy/llm.c) | **31,332** | MIT | 2025-06-26 | 纯 C/CUDA 的 LLM 训练（不依赖 PyTorch / 大包运行时），复现 GPT-2/3 量级 | 与帖子「无 PyTorch underneath」一致 |
| 6 | [nanochat](https://github.com/karpathy/nanochat) | **59,193** | MIT | 2026-09-07 | 单机 GPU 节点上的端到端 LLM 实验架（分词→预训练→微调→评测→推理）；GitHub 简介写 “The best ChatGPT that $100 can buy.” | 见下方费用核对 |
| 7 | [autoresearch](https://github.com/karpathy/autoresearch) | **98,966** | README 写 MIT；**仓库无 LICENSE 文件，API `license` 为空** | 2026-03-26 | 在单卡上自动改 `train.py`、固定 **5 分钟**训练、按 `val_bpb` 取舍并通宵循环的研究智能体（简化版 nanochat） | 机制与帖子一致；许可文件缺失需注意 |

**「每个仓库都是前一个的下一层」**：教学叙事上大致成立（微积分式 autograd → 视频课 → tokenizer → GPT 训练 → C/CUDA 去框架 → 完整 chat 管线 → agent 改训练代码），但并非严格依赖链（例如可跳过 llm.c；nanoGPT 已被作者指向 nanochat）。

## 费用与机制核对

### nanochat「约 $48」与 GPT-2「2019 约 $43,000」

- **$48：与当前 README 一致**。nanochat README 写：在约 **$3/GPU/hr** 时，**8×H100** 节点约 **$24/hr**，**约 2 小时**训到 GPT-2 能力档 → **约 $48**；spot 可更低（文中举例可接近 ~$15）。排行榜里更短的 speedrun（约 1.65–3 小时）对应费用会随墙钟时间变化。
- **$43,000：社区估算，非 OpenAI 官方账单**。nanochat `dev/LEADERBOARD.md` / README 采用常见估算：OpenAI GPT-2 用 **32 块 TPU v3**、约 **168 小时**、当时约 **$8/chip-hour** → \(32 × 168 × 8 ≈ \$43{,}000\)。OpenAI 2019 公告未公布训练账单；Hacker News / Reddit 同期讨论与 Karpathy 文档同源口径。记为**有公开二次来源的估算**，不是发票级事实。

### autoresearch「训 5 分钟、留好的、通宵重复」

- **属实（按 README 设计）**：固定 **5 分钟墙钟**训练预算（不含启动/编译）；智能体只改 `train.py`；人改 `program.md`；指标 **val_bpb**（越低越好）；保留改进、丢弃退步，期望约 **12 次/小时、睡觉时约 100 次**。需要单卡 NVIDIA（作者测过 H100）；另有社区 macOS/Windows/AMD fork。

## 夸张度 vs 事实（把博主意见与核实分开）

| 说法 | 核实 |
|---|---|
| 「完整的 AI 学位 / entire AI degree」 | **营销话术**。这是 Karpathy 散落多年的教育/研究仓库合集，不是官方学位、也没有统一课程大纲或证书。 |
| 「306,741 星」 | **数量级正确**；2026-11-01 实测合计 **308,285**。 |
| 「按正确顺序 / each is the next layer」 | **合理学习顺序建议**，非硬性依赖；且 nanoGPT 已 deprecated。 |
| nanochat「约 $48」训到 GPT-2 级 | **与官方 README 口径一致**（8×H100 ~2h @ ~$24/hr）；实际费用随云价与排行榜时间变。 |
| GPT-2 2019「~$43,000」 | **估算**，见上；非 OpenAI 官方报价单。 |
| autoresearch 通宵改代码训 5 分钟循环 | **与 README 机制一致**。 |
| 「练一个 GPT 就能接 AI 项目还加薪」 | **纯意见/鸡汤**，无法核实。 |
| F5Adon 中文帖 | **未署名**翻制 Mr_Buzzoni 原帖+视频；仓库列表在视频里，中文正文未列出七链接。 |

## 为何值得记

- 高互动「学习路径」帖把 Karpathy 七个高星仓串成一条叙事；归档时应用实测星标、许可与 nanoGPT deprecated / nanochat 费用口径压一下「学位」「加薪」话术。
- 费用叙事（2019 ~$43K → 现在 ~$48 量级）来自 nanochat 自己的 speedrun/leaderboard 文档，便于以后引用时区分「仓库作者说法」与「云账单实测」。

## 传播补记（2026-11-04）

- [@wanerfu / 摆烂程序媛](https://x.com/wanerfu/status/2117483217528017362)（2026-11-03 13:05 北京时间）再次中文转载同一叙事：「7 个仓库，306,741 星标…从反向传播到通宵跑研究的智能体」；配约 24s 竖屏视频（media `7_2117483157809434624`，与早前转载同源题材）。
- 热度（2026-11-04 04:57 北京时间读取）：约 4.5k 浏览、44 赞、41 收藏、19 转发。
- 自回复 [2117483219608346748](https://x.com/wanerfu/status/2117483219608346748) 开始列仓（API 正文在第 3 条 minbpe 处截断；完整七链接仍以本文「核实」表与英文原帖为准）。
- **不另建笔记**：内容与上文 F5Adon / Mr_Buzzoni 路径重复；星标口径、nanoGPT deprecated、费用核对仍以 2026-11-01 核实为准。
