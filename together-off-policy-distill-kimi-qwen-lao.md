# Together AI：用 off-policy distillation 把 Kimi-K3.1-Pro 的老挝语写进 Qwen3.8-27B

- Source: 宝玉转发 [@dongxi_nlp](https://x.com/dongxi_nlp/status/2126229151468118065)（2026-11-27 08:18 UTC）→ [@togethercompute](https://x.com/togethercompute/status/2126025460416921661)（2026-11-26 18:49 UTC）及其 X Article [Distilling Kimi-K3.1-Pro into Qwen3.8-27B: Teaching a model a new language](https://x.com/i/article/2125832444305678336)（本批由 X API 读到正文；该 article URL 在展开时返回 404）
- 宝玉转发帖：[dotey/2126490811982655853](https://x.com/dotey/status/2126490811982655853)（2026-11-28 09:38 北京时间）
- Captured: 2026-11-29 08:30 北京时间 @dotey 早批
- Confidence: 方法选择、FLORES-200 分数、泰语回归、数据量、美元成本和 LoRA 设定，均以已读的 X Article 正文为准。本批没有打开 Together 的 cookbook 仓库或 Post-Training 控制台去复核代码与账单，也没有下载或评测模型。文中 chrF++、脚本比例和 gap closed 都是作者自评。

## 一句话

Qwen3.8-27B 被要求把英语译成老挝语时，常常写成泰语。Together AI 用 Kimi-K3.1-Pro 当老师，做不共享分词器时也能用的 off-policy distillation（本质是以老师文本为靶的 SFT），在约 3,800 条老师译文上把学生做到老师分数的 93%，并靠混入泰语数据保住已有能力。全部实验他们写合计 260 美元。

## 差距是什么

在 FLORES-200 老挝语测试集（1,012 句）上，Qwen3.8-27B 的 chrF++ 是 **5.5**，输出里只有 **11%** 是老挝文；Kimi-K3.1-Pro 是 **47.5**。作者强调：对 chrF++ 来说，泰语答案和老挝语参考几乎没有重叠，所以这个低分首先是「写错了语言」，不是完全不懂意思。他们另用老师把系统输出再译回英语做 round-trip，基座模型那批泰语输出得到 64.6，略高于人类老挝语参考的 64.0。

## 为什么走 off-policy

文中把蒸馏分成两种。On-policy distillation（他们指向 Thinking Machines 的相关文章）要学生先生成、老师给每个 token 打分，实际上需要老师在学生 token 上的 logprob，通常也要求共享分词器。Kimi 和 Qwen 分词器不同，所以他们改用 **off-policy distillation**：老师生成文本，学生对着这些文本做 SFT，最简形式只需要老师的文本。老师侧因此只是普通的 serverless chat；Kimi-K3.1-Pro 不必占一套训练资源。

步骤是：收集英语源句 → 让 Kimi-K3.1-Pro 翻译，并关掉 thinking → 丢掉目标文字占比不够的译文 → 在 Qwen3.8-27B 上训 LoRA，边训边在留出集上打分。关掉 thinking 的理由是：在 300 句老挝语测试上，开 thinking 的老师是 43.5，关掉是 47.3，而且 token 大约多 8 倍。

## 最容易踩的坑：教会老挝语，却把泰语写丢

对照实验用 945 条 FLORES dev 的**人类**老挝语参考、不经过老师。老挝语 chrF++ 在 25 step 内从 6.7 升到 43.3，但泰语从 46.7 掉到 11.7，跑完是 5.3，泰语输出里泰文比例变成 0%。模型学到的是「被要求翻译时就写老挝语」，而不是「写被要求的那种语言」。若只看老挝语分数，这次反而像「赢家」。

只用老师的老挝语译文，损伤会慢很多，但第三轮泰语仍滑到 44.3，300 句里有 17 句写成了老挝语。再混入约 1,000 条老师的泰语译文后，两次混合实验的泰语收在 47.4 和 47.8，全程不低于 47.3。作者把它写成持续学习的教训：教新东西时，要混入能保护旧能力的数据——这里就是最容易和老挝语搞混的泰语。

## 结果、设定和费用

约 950 条老挝语时，人类参考学生是 44.7，两个蒸馏学生是 41.8 和 41.9。作者认为一部分差距来自指标本身偏向人类参考风格。把老师对 3,000 句维基英语的译文加进去，老挝语训练集从 965 放到 3,834，老挝语分数到 **44.3**，达到老师的 **93%**，相对基座到老师的差距合上了 **92%**（(44.3 − 5.5) / (47.5 − 5.5) = 0.92），并且测试句 100% 写成老挝文；round-trip 是 65.7。更多数据也优于更多遍数：4 倍数据训 1 个 epoch，在 300 句上是 43.2，较小的老挝语+泰语集训 3 个 epoch 是 41.3。

训练在 Together Post-Training 上，LoRA rank 64（文称是 Qwen3.8-27B 的上限）、alpha 128，峰值学习率 1e-4，batch 16。老师 4,000 条老挝语译文花费 7.46 美元（文中单价：Kimi-K3.1-Pro serverless 输入 2 美元/百万 token，输出 10 美元/百万 token）。全部实验合计 260 美元（按 B200 计）。最好的老挝语 run 占用资源 46 分钟。代码指向他们的 post-training cookbook 里 `recipes/distillation/` 下的几个脚本；本批未打开仓库。

## 为何值得记

宝玉原样转发，说可以跟着学蒸馏的基础技术。这篇把「分词器不同就走 off-policy / SFT」「先筛老师数据」「教新语言时要保护近邻语言」写得很具体，而且费用和步数都交代了。以后若要做小模型补一种语言或补一个窄技能，可以回到这篇对照，而不是只记一个模型名。

## 关键词

off-policy distillation, SFT, Kimi-K3.1-Pro, Qwen3.8-27B, Lao, Thai, FLORES-200, chrF++, Together Post-Training, LoRA
