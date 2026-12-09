# Ai2 DR Tulu 2：在自建模拟搜索环境里直接 RL 出的开放深度研究智能体

- 来源：[Introducing DR Tulu 2: An open deep research agent trained in diverse simulated environments](https://allenai.org/blog/dr-tulu2)（December 1, 2026；已打开正文）
- 技术报告页（已打开）：[DR Tulu 2: Scaling Simulated Environments for Deep Research Agents](https://allenai.org/papers/dr-tulu2)。作者为 Zijian Chen、Gonçalo Faria、Jingming Zhuo、Rulin Shao、Shashank Gupta、Dongfu Jiang、Luke Zettlemoyer、Pang Wei Koh、Noah A. Smith、Faeze Brahman、Pradeep Dasigi、Akari Asai；单位为 Ai2、滑铁卢大学、华盛顿大学、卡内基梅隆大学。
- 模型卡（已打开）：[allenai/DR-Tulu2-4B](https://huggingface.co/allenai/DR-Tulu2-4B)。写明 Apache 2.0，从 Qwen3.5-4B 直接做 RL，没有 SFT，也没有教师蒸馏；上下文 128K，每次 rollout 最多 150 次工具调用。模型卡列出代码仓库 `github.com/allenai/dr-tulu2`，本批未打开该仓库页。
- 系列：[One week, four new tools to help researchers study and build AI](https://allenai.org/blog/beyond-the-model)（11-30 已打开；本批未再通读）。DR Tulu 2 是 Beyond the Model 一周四弹的第二弹，第一弹是 11-30 的 Olmicro，见 [ai2-olmicro.md](ai2-olmicro.md)。
- Captured: 2026-12-02 每日科研简报
- Confidence: 分数、成本和训练设定均来自已打开的官方博文，并与技术报告摘要、模型卡交叉核对。属官方自评，本批未独立跑评测。

## 一句话

Ai2 用 DR-Anything 自动从文档集合构造可完全自持的模拟搜索环境，把深度研究智能体的长程 RL 从每次训练约 5000 美元的搜索 API 费用里解脱出来；由此训练的 4B 模型 DR-Tulu2-4B 在十项基准中的九项上领先已评的开放 DR 智能体，并与大两个数量级的通用模型接近。

## 为什么要在模拟里训练

博文写，现有开放 DR 智能体（包括第一代 DR Tulu）通常在训练时通过商业搜索 API 访问实网。一次尝试常常超过 100 次搜索，单次训练大约会产生 1000 万次查询；第一代 DR Tulu 仅搜索 API 费用就约 5000 美元/次，第三方速率限制还会变成比算力更紧的瓶颈。

DR-Anything 事先收集目标网页，训练时在本地提供检索：实验里模拟侧搜索 API 花费 17.52 美元，对照实网 4,548 美元；单次 rollout 平均等待搜索 0.8 秒，对照 186 秒。技术报告摘要写，本地检索把每次 rollout 的搜索等待缩短了 233 倍。训练问题少到 100 道，也足以在一个新的深度研究任务上把智能体做上去。

先前开放 DR 智能体常用 16K–64K 上下文，有的每次尝试只有约 10 次工具调用。DR-Tulu2-4B 在 128K 上下文、每次最多 150 次工具调用的设定下训练。

## DR-Anything 怎么构造环境

输入是一份文档集合和一组种子（名称、事实、或用户点过的文档），输出三块：

- 训练问题与评分标准：由一个已有的 DR 智能体在集合里检索，再写出短题的参考答案或长报告的评分细则。
- 更接近实网的文档库：先为每个问题生成可能的查询，把每个查询的前 10 条实网结果补进集合，避免智能体只在「干净的支撑文档」里练习。
- 检索器：环境使用更弱、更便宜的 BM25。作者写，与更强检索器相比，较弱检索器会倒逼智能体发展更强的找信息能力。

文中科学环境的例子：从种子「capybara 的生理参数」出发，智能体检索 35 次、读 17 页，从 50 篇文档收集 75 条事实，据此写出问题与 20 条评分项，再模拟 11 条查询并补进 73 页实网页。

三个训练环境分别对应不同技能：General Web（跨源串联证据）、Finance（长财务文档）、Science（把研究发现写成报告）。智能体有两个工具：`search`（返回前 10 条片段）和 `webterminal`（取回全文，并用 grep、head 等命令行工具查看）。

## 训练与迁移结果（官方数字）

从 Qwen3.5-4B 出发，按 General Web → Science → Finance 的顺序做 RL。与所评的其他开放 DR 智能体不同，作者没有用 SFT 去蒸馏教师轨迹，而是直接做 RL，看单靠练习能长出哪些研究技能。

- 模拟可以达到甚至超过实网训练。同一批问题训练 200 次更新后，在实网上：BrowseComp 37.3 对 34.4，FinSearchComp 53.5 对 49.1，FrontierScience-Research 23.7 对 22.7；三项平均 38.2 对 35.4。作者据此写「未观察到 sim-to-real gap」。模拟侧的搜索 API 成本包含构造环境时的检索；训练本身走本地搜索。
- 更真实的文档库有用：在 General Web 问题上，用 DR-Anything 补进的检索网页训练，BrowseComp 实网成绩高于只在 Wikipedia 或只在支撑文档上训练。
- 收益主要来自学会「怎么查」。九项基准平均（因与 BrowseComp 题目重叠，这里排除 BrowseComp-Plus）：不给搜索时，DR-Tulu2-4B 为 7.9，起点模型为 6.9；给搜索后分别为 48.8 和 31.4。对照 GPT-6.1 Sol 为 37.3 / 65.7。
- 分阶段训练会外溢。十项基准平均：起点 30.8，General Web 后 42.7，Science 后 44.3，Finance 后 49.3。Finance 阶段不仅把 FinSearchComp 从 52.4 提到 57.8，也把其余九项都提高了，其中包括 FrontierScience-Research 的 28.8 到 39.0。

## 与其他系统的对照（官方自评）

十项基准中九项走实网搜索，BrowseComp-Plus 使用固定文档集合。实网评测时，作者把 Hugging Face 从搜索结果和页面阅读中排除，因为若干基准托管在那里。BrowseComp 与 FinSearchComp 报准确率，FrontierScience-Research 报细则通过率（五次运行平均）；DeepResearch Bench II 按细则评长报告。Tongyi-DR 使用 Qwen3-30B-A3B 页面摘要器。

- 在已评的开放 DR 智能体里，DR-Tulu2-4B 在十项中的九项领先。唯一例外是 BrowseComp-Plus：带独立摘要器的 Tongyi DeepResearch 高 0.5 分（53.6 对 53.1）。给基线加上 30B 摘要模型，平均分提高 2.0 到 11.7 分；DR-Tulu2-4B 直接读页面，不另挂摘要模型。
- 相对最强开放对照「带页面摘要器的 Tongyi DeepResearch」，十项平均高 9.7 分；相对用 Nemotron 3 Super 120B-A12B 搭建的 DR 智能体，平均高 8 分以上。技术报告摘要还写：胜过规模接近其 10 倍的专用智能体，并与规模接近其 100 倍的通用模型相当。
- 同一起点 Qwen3.5-4B 的 QUEST-4B / ABSeeker-4B，无摘要器平均为 32.4 / 24.2，有摘要器为 35.4 / 35.9；DR-Tulu2-4B 平均 49.3，在每一项基准上都比起点模型高 5.7 到 28.2 分。
- 与 Qwen3.5-397B-A17B（49.3 对 50.2）相差 0.9 分；并在 BrowseComp-Plus、FrontierScience-Research、DRB-II 和 GAIA 上超过这个更大的模型。

博文还举了 FrontierScience-Research 的个例（ALS 相关蛋白、RAS 突变癌细胞的靶点问题），这里不把单题 10/10 当作系统结论。

## 限度

这是官方自评和开放配方，不是对闭源深度研究产品的全面对照。模拟训练「没有 sim-to-real gap」的表述，依据是同一问题集、200 次更新后在三项基准上的比较。模型卡写明它是带搜索与 webterminal 的深度研究智能体，不面向开放式编程等其他智能体用途，也不应只靠参数知识答题。Beyond the Model 后两弹本批尚未见到正文。

## 相关归档

- 本批日报：[research-daily-2026-12-02.md](../../briefs/daily/2026-12-02-research.md)
- 同系列第一弹：[ai2-olmicro.md](ai2-olmicro.md)
