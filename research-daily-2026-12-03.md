# 每日科研简报归档（2026-12-03）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-12-03（北京时间）
- Nature: 周四早间。已打开的 arXiv /list/*/new 已换到 Wednesday, 2 December 2026：cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 新稿分别为 189、67、151、14、5，交叉投稿分别为 132、74、204、25、10，替换稿分别为 188、98、226、25、5。本批核验 [localtime](https://arxiv.org/localtime) 时写 Wed, 02 Dec 2026 19:44 EST；页面同时写下一场最早在周四 20:00 EST（北京时间周五 09:00）公布。此时周三场列表已经可以打开。实验室侧同日有 Ai2 MolmoWeb 2（Beyond the Model 第三弹）、Google 的 Gemini 4 Live / Live Translate 博文，以及 OpenAI Economic Research 关于企业对前沿推理模型需求的报告。仅记录实际打开过的来源。
- Coverage: 打开了 arXiv cs.LG / cs.CL / cs.AI / stat.ML / cs.MA 的新稿列表（Wednesday, 2 December 2026）以及 localtime。打开了下列摘要页：[2612.00940](https://arxiv.org/abs/2612.00940)、[2612.02058](https://arxiv.org/abs/2612.02058)、[2612.00693](https://arxiv.org/abs/2612.00693)、[2612.00274](https://arxiv.org/abs/2612.00274)、[2612.02295](https://arxiv.org/abs/2612.02295)、[2612.02442](https://arxiv.org/abs/2612.02442)。也打开了 OpenAI News 列表与 12-02「The demand for frontier intelligence」正文，Anthropic Newsroom 列表（未见需要展开的当日研究稿），DeepMind 博客列表，Google Innovation & AI 栏目页，Gemini 4 Live 官方博文正文，Google Research Blog 列表，Meta AI Blog 列表，Microsoft Research Blog 列表，Hugging Face Blog 列表，以及一篇日期为 2026-11-06 的 Harness adapters 博文（不在本窗口，未写入简报）。Thinking Machines Connectionism 列表无新稿。Ai2 研究博客列表、MolmoWeb 2 博文和技术报告页已打开；未打开 Hugging Face 集合页与 GitHub 仓库页。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。当日 @dotey 早批已入库，产品与政策向条目（Claude 经 AWS AI Factories 落地机房、OpenAI 模型重回 Grok Build、停用纯看代码的 AI Review、桑德斯 AI 紧急状态讲话等）已在那一批展开，本批只一句指向，不重复成文。

## 重要条目

### 1. Ai2 发布 MolmoWeb 2：开放视觉网页智能体，实网异步 RL 是最大增益来源

12-02 博文 [Introducing MolmoWeb 2](https://allenai.org/blog/molmoweb2)（已打开正文）发布基于 Qwen3.5 的视觉网页智能体家族。技术报告页 [MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning](https://allenai.org/papers/molmoweb2)（已打开摘要与文首）写明三个尺寸为 4B、9B、27B。两阶段 SFT 之后，在真实网站上做异步 RL，训练步大约比同步方案快三倍；judge 一次调用评估整次浏览。27B 的 Online-Mind2Web 从 SFT 后 64.8% 升到 RL 后 75.3%（GPT-6 Luna 评判），对照 GLM-5.3-Flash 70.7%、Claude Opus 4.6 65.8%；Odysseys 完美完成率从 37.8% 升到 46.0%，博文将其与 Claude Opus 4.6 所报的 44.5% 比较；WebVoyager 为 94.2%，接近 GLM-5.3-Flash 的 95.4%。约 4K 条一步拒绝样本把 WebTailBench-Refusals 拒绝率从 61.9% 做到 95.5%，并在只奖励良性任务完成的 RL 之后保持。详见 [ai2-molmoweb-2.md](ai2-molmoweb-2.md)。

### 2. Gemini 4 Live 与 Live Translate：把首包音频延迟打到 0.39 秒

12-02 博文 [Introducing Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)（已打开正文；作者署名 Bo Li、Evan Crew，代表 Gemini Audio Team）。相对 Gemini 3.8 Live，Gemini 4 Live 把 time to first audio 降到 0.39 秒（上一代超过 1 秒，文中写超过 3 倍），并允许调节 thinking level；需要多步工具调用时，模型先回应，再并行完成工具工作。高思考档的 Tau Voice v2 为 79.6%，对照 Gemini 3.8 Live 的 65.1%。Gemini 4 Live Translate 把起始等待从超过 3 秒降到 2 秒以内，覆盖 70 余种语言；作者在 FLORAS、ACL 60/60、MCIF 上用 1,500 段语音、12 个语言对做了自动评测，并写它处于所评模型的质量–延迟 Pareto 前沿，但博文配图中的分项分数本批未抄录。开发者侧提供 2,000 余个预设音色、自定义音色复刻和 proactive video。文中写 Gemini 4 Live 已在 Antigravity 与 Gemini 应用上线，并正在推入 Search；Live Translate 正在进入 Google Translate 与 Google Meet；搭载 Gemini 的智能眼镜定在 12 月 10 日。一次性产品发布，未单独成篇。

### 3. OpenAI：企业对大推理模型的请求，七个月里升到 3.5 倍

12-02 报告 [The demand for frontier intelligence](https://openai.com/index/the-demand-for-frontier-intelligence/)（已打开正文；Elliott Mokski、Suproteem Sarkar，OpenAI Economic Research）。样本是 ChatGPT Business 与 Enterprise 用户，观察窗口为 2026 年 4 月 20 日至 11 月 22 日，覆盖 GPT-5.5、GPT-5.6、GPT-6 三次发布。文中的「frontier」专指大推理模型，例如 GPT-5.5-Thinking 或 GPT-6-Astra，不包括 GPT-5.5-Instant 或 GPT-6-Luna。活跃企业用户每周对前沿模型的请求升到 3.5 倍，总请求只升到 1.4 倍。工程与 IT 等技术岗位使用更多；研究部门把消息发给前沿模型的比例，是平均企业用户的 1.18 倍。在 19 个部门里，GPT-5.6 相对 GPT-5.5 在 GDPval 上提升更大的部门，前沿模型使用占比也增长更快，相关系数为 0.34。作者写，基准有助于预测用量，但不能解释全部因素。一次性经济研究稿，未单独成篇。

### 4. SWAN：更宽的投机工具结果，可以无损地服务更窄的调用

本场新稿 [Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents](https://arxiv.org/abs/2612.00940)（已打开摘要页；Zihe Song、Yuanjie Zhu、Weizhi Zhang、Philip S. Yu 等单位为伊利诺伊大学芝加哥分校，Wenting Zhao、Ye Liu、Liangwei Yang 等单位为 Salesforce Research）。现有投机工具执行通常要求预测与最终调用完全一致，于是出现「早预测来得及隐藏延迟但参数容易错、晚预测更准但省不下多少时间」的权衡。SWAN（文中也写作 Swan）的关键观察是：更宽的工具结果可以精确服务更窄的调用，即使预测参数并不相同。方法组合了 early probing、按预算加宽区域，以及跨轮结果池。作者写，它通过可证明的包含关系提供调用结果，保持与串行执行等价的观察，并保证在同一组探测上不差于精确匹配的投机。评测在 SWE-bench Verified、BIRD-Bigscale、GAIA-Text-103 上，使用 Qwen3-8B 与 Qwen3-4B。Qwen3-8B 分别隐藏 85.7%、29.5%、67.2% 的串行工具时间，对照 Spork 为 55.2%、10.8%、37.5%；两种模型尺寸下，SWAN 隐藏的工具时间是 Spork 的 1.5–3.4 倍。在 SWE-bench Verified 上，它达到可达端到端延迟降幅的 70%。未单独成篇。

### 5. Grace：把 LLM RL 的训练–推理不一致拆成「刷新能消除的滞后」和「刷新后仍在的引擎差异」

本场新稿 [Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/abs/2612.02058)（已打开摘要页；Runguo Li，伊利诺伊大学厄巴纳-香槟分校；Dezhen Lu，图宾根大学；Lingxiang Gao，中南林业科技大学 Swan College）。LLM 的 RL rollout 来自权重更旧、精度更低的推理引擎，因此每次更新都是 off-policy。作者把已有校正（截断重要性采样、score centering、针对滞后的 trust region）看成同一偏差分解里未被控制的项，并把不一致分成两类：权重滞后（刷新采样器可消除）和引擎差异（怎么刷新都还在）。他们证明，凡是重要性权重有界的估计器，都有一道由 leak（训练器概率质量超出权重上限的部分）决定的偏差地板；刷新当时的 leak 及其后的增长，可以用引擎已返回的 top-K 对数概率在线分开这两类。对应方法叫 Grace：每次更新都做 centering，当滞后部分的 leak 超出预算时刷新采样器，引擎差异变大时再打开截断。九组设定覆盖陈旧、量化和异步的 FP8 / NVFP4 rollout，模型为不超过 8B 的 Qwen3。摘要写，Grace 是唯一在每一组都拿到最高准确率的校正；在陈旧采样器下用 7–9 倍更少的刷新追平 on-policy；在 NVFP4 rollout 上比居中的截断重要性采样最多高 4.4 分；并以每步低 11% 的成本追平 lag-ratio trust region。未单独成篇。同场还有 [Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning](https://arxiv.org/abs/2612.02448)（列表摘要已读，处理的是序列级 RL 里 token 级 score centering 消不掉的漂移），本批不展开。

### 6. 公开的编码智能体榜单，还证明不了「某套 harness 对某个模型特别有利」

本场新稿 [Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench](https://arxiv.org/abs/2612.00693)（已打开摘要页；Yuanyuan Tan、Yingxin Jia、Youwen Zhu、Weijia Han、Shijin Wang、Jinming He，独立研究者 / 华盛顿大学）。要回答「一套 harness 是不是对某个模型更有利」，需要两个模型、两套 harness、四个格子都有可比较的运行。作者审计两个公开榜后发现：对任何一条 top-20 记录，公开数据都无法为这种差分比较背书。Terminal-Bench 2.0 的 top-20 里，17 条单模型条目中有 9 条落在完整的四方格里，SWE-bench Verified 则是 13 条中的 8 条；但这些四方格里，没有一组四次提交落在 30 天内且记录了匹配的 harness 版本，而且能检查的逐任务对照都混用了协议。缺口集中在最新条目：最近 6 条单模型 Terminal-Bench top-20 没有四方格，较旧的 11 条里有 9 条有。复用已提交分数后再补跑，可以为每条单模型 top-20 补出四方格：Terminal-Bench 再加 5 次（更严的厂商约束下是 6 次），SWE-bench Verified 再加 3 次。若要在同一协议下做干净比较，至少还需要 28 次和 20 次运行。作者给出了两套设计，并说明如何报告任务配对后的不确定性。快照里 Terminal-Bench 2.0 榜首是 NexAU-AHE 跑 GPT-5.5，分数 84.7%。可与 12-02 简报中的 coding harness 条目对照。未单独成篇。

### 7. 跟踪 Tülu 3 8B：SFT 之后的 DPO 与 RLVR，会把有害请求拒绝率打下去

本场新稿 [Tracing the Decline in Harmful-Prompt Refusal During Post-Training](https://arxiv.org/abs/2612.00274)（已打开摘要页）。开放后训练管线在 SFT 之后接 DPO 和 RLVR，本意是提高有用性、减少对良性请求的过拒绝，但后面两阶段也可能削弱对有害请求的拒绝。作者跟踪 Tülu 3 8B 在三个有害提示基准上的变化：拒绝率从 SFT 后的 91.5% 降到 DPO 后的 74.7%、RLVR 后的 68.1%；被 WildGuard 标为有害的回答从 5.0% 升到 11.7%、再升到 15.6%（列表摘要写 5.0% 到 15.6%，并称第二名评判确认过）。良性请求的过拒绝则在 DPO 后从 16.0% 降到 4.4%，这是作者认为值得要的变化。他们抽出 SFT 阶段的拒绝方向并跟踪激活：DPO 会把良性提示沿该方向移动，RLVR 则基本走平。列表摘要写，沿这一方向加上一条固定向量，可收回 91.6% 的有害拒绝损失；摘要页图说对「下降原因」仍然开放。设定与 MolmoWeb 2 用约 4K 拒绝样本把拒绝率做上去并不相同，只适合并置，不宜直接对比绝对值。未单独成篇。

## 扫过但不展开

- [SkillVec: Extracting Composable Skills via Weight-Space Editing](https://arxiv.org/abs/2612.02295)（已打开摘要页）：从独立训练的 LoRA 中抽出可相加组合的技能向量；六项技能、六个开权模型上平均 70.5%，比最强模型合并基线高 9.2 分，并保留约 96% 的通识与推理表现。本批不展开。
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)（已打开摘要页，不展开）。
- Hugging Face 博文 [Harness adapters: Safe RL for efficient agentic development](https://huggingface.co/blog/harness-hub/harness-adapters) 已打开，发布时间为 2026-11-06，不在本窗口，不写入简报正文。
- OpenAI News 列表上同日还有 Salesforce 合作与 ChatGPT dots 产品稿，未打开正文，也不收入。

全文与实验室核验见本文件；用户可见简报与 [inbox/2026-12-03.md](inbox/2026-12-03.md) 中的科研节一致。
