# Lean 社区认证 Alpöge 与 Claude 合作的黎曼猜想形式化证明

- 来源（均已打开）：
  - [@dotey/2124282462343967111](https://x.com/dotey/status/2124282462343967111)（2026-11-22 07:23 北京时间；约 5 分钟讲解视频）。同文稍早一条为 [@dotey/2124282068284699051](https://x.com/dotey/status/2124282068284699051)（07:21），两帖引用同一视频。
  - [@leanprover/2124159121645801562](https://x.com/leanprover/status/2124159121645801562)（2026-11-21 23:12 北京时间）及联合声明全文：[Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)（页面标注 2026-11-21 13:55；Lean and Mathlib communities，由 Lean FRO 与 Mathlib Initiative 背书）
  - Levent Alpöge 本人短文：[alpo.ge/remark.pdf](https://alpo.ge/remark.pdf)（PDF 元数据 CreationDate：2026-11-20 07:52:48 EST）；其个人主页 [alpo.ge](https://alpo.ge/)
  - Andrew Sutherland（MIT）核验页：[Verification files for the Lean proof of the Riemann Hypothesis](https://math.mit.edu/~drew/grh/)（页上写 Announced at alpo.ge/remark.pdf on 20 November 2026；last updated 2026-11-21 12:55 UTC；checks run with Claude Code）
- Captured: 2026-11-22 08:30 北京时间 @dotey 早批
- Confidence: 形式化是否被接受，以 Lean FRO / Mathlib 联合声明和已打开的 MIT 核验页为准。Claude 在发现与形式化中的角色，以 Alpöge 本人 PDF 为准；联合声明正文不提 Claude 或 Anthropic。宝玉视频只根据其推文大纲记录，本批下载了视频但自动审看失败，未把口播当作依据。

## 一句话

2026-11-20，Anthropic 的 Levent Alpöge（个人主页同时写 Harvard Society of Fellows junior fellow）发布短文，称与 Claude 一起发现并形式化了黎曼猜想（并写该方法可推出 Dirichlet 意义下的广义黎曼猜想）。次日 Lean 与 Mathlib 社区发表由 Lean FRO 与 Mathlib Initiative 背书的联合声明，认证「命题与证明都是正确的」。宝玉发了一期约 5 分钟讲解视频，把问题本身、为何长期未证、AI 做了什么、以及机器检查通过算不算证明，列为讲解提纲。

## 宝玉的帖

帖文写：2026 年 11 月 20 日，Anthropic 的数学家 Levent Alpöge 宣布，他和 Claude 一起证明了黎曼猜想，交出来的是 1700 万行 Lean 代码。视频（约 299 秒）要讲清楚四件事：黎曼猜想说的是什么、和质数有什么关系；为什么 160 多年没人证出来；AI 在里面做了什么；机器检查全部通过，算不算真的证明了。引用的是 Lean 官方账号转发的联合声明帖。本批未成功审看视频正文，下面不以口播为准。

## Alpöge 本人怎么说

`remark.pdf` 开篇写：他相信自己 working with Claude 发现了黎曼猜想的一个证明；该方法很容易进一步推出所谓 Generalized Riemann Hypothesis，并且他预期再花时间也能推出 Extended Riemann Hypothesis。他又写：Claude and I have also formalized the arguments without assumptions。形式化打包在 [alpo.ge/lean.tar.gz.part01](https://alpo.ge/lean.tar.gz.part01) 至 part14（本批未下载这些分卷）。

过程上，他说近几个月与 Claude 一起工作，临近终点时 Claude 远远超过了他；他负责把问题引导到与玩具模型类比的正确情境，随后的进展让他感到震惊。文中举的一个技术细节：在 Stepanov 于函数域上处理 Riemann 的论证里会用到带重数的除子；为了在自守的语言里重现类似技巧，他们转而考虑链式 theta lift；对长度为 X 的 von Mangoldt 和，Claude 建议的链式长度为 √X。他强调论证目前极长，形式化已经完成，但在他看来这只是第一步，打算继续理解、讲解并写出可读文本，且直觉上论证会被大幅简化。

关于宣布方式：他认为不宜先贴出海量难以阅读的「slop」（脚注里他写自己曾生成 250,000+ 页），所以决定只交出 Lean。文中还写，这件事在周日深夜到位后，他向 Dario 发消息询问能否宣布。致谢名单包括 Manjul Bhargava、Peter Sarnak 等数学家，以及 David Dohan、Ben Michel 等同事；他也提到受益于 OpenAI 方面一些数学工作的品味。PDF 本身几乎不写「1700 万行」这个数字，该数字来自随后的社区声明与宝玉转述。

个人主页标题行写：pt&rl, anthropic, pbc / junior fellow, harvard sof，正文有 “hi from anthropic!”。这支持宝玉「Anthropic 的数学家」的说法；联合声明未写所属机构。

## Lean FRO / Mathlib 联合声明（2026-11-21）

声明说：11 月 20 日 Alpöge 发布了作为 Lean 库的黎曼猜想证明，comprising 17 million lines of code；库直接只依赖 Mathlib。社区「完全有信心」该证明正确，并祝贺他。声明按 [xenaproject 2026-11-12 的四条标准](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/)（本批未打开该博文，只根据本声明的转述记录）逐条认证：

1. **命题正确**：该命题是 Mathlib 的 `RiemannHypothesis`，已经过 Lean 与数论专家仔细审看。
2. **库能正确编译**：已有数十人报告编译成功，并得到同一份 raw proof export；无报错或构建失败。
3. **代码证明的就是这条命题**：社区另加了一个只导入 Mathlib、单独隔离命题的文件，用 `comparator` 和 `con-leche --compare` 两个独立工具对照，确认 Alpöge 库证明的定理正好是 Mathlib 中的那条。
4. **Lean 证明有效**：导出的 raw proof 经过多个证明检查器，包括 Lean 官方 kernel、`con-leche` 和 `con-ron`，以及若干用不同语言实现的第三方检查器。声明称 `con-leche` 和 `con-ron` 带有相对于集合论的形式化证明，说明它们不能接受错误证明，从而回应「Lean 逻辑本身可能有漏洞」的担心。这些检查跑在惰性的 export 上，接触不到证明源码里假设存在的恶意代码。总览指向 MIT 核验页。

声明最后说，期待数学共同体接下来解释这个证明里的新想法。正文从头到尾不提 Claude、Anthropic 或任何模型名称。

## MIT 核验页上的数字，以及和声明的时间差

Sutherland 的页面（标注 last updated **2026-11-21 12:55 UTC**，早于联合声明页上的 13:55）给出更细的检查表，并写明结果以该时间为准、未完成的检查会再更新。本批打开时页面上的要点包括：

- 175,187 个模块在 Lean v4.33.1、Mathlib v4.33.1 下全部编译通过，零错误。
- 提交的 `Main.lean` 里五个定理的 `#print axioms` 只有 `propext`、`Classical.choice`、`Quot.sound`；环境中 15 个公理都在 `Init`，没有在 Lean core 之外另声明公理。
- 8,322 个 Mathlib 与 378 个依赖的 `.olean` 与官方缓存字节级一致。
- `leanchecker` 对全部模块做 kernel replay：175,187 / 175,187，零拒绝。
- 独立 Rust kernel **nanoda** 接受完整 export（80 线程约 27 分 42 秒）。
- **con-leche `master`**（`cd2eceab`）在 `--verified` 模式下接受 1,468,418 个声明；其 `--compare` 确认五个定理都由该解给出。
- **lean4lean** 对已编译模块全部通过；其中 5 个模块在默认步数限制下超时，提高限制后通过。
- 页在 12:55 UTC 时写：Lean 默认 / paranoid kernel 对 export 的检查、以及 `lake comparator`（Lean v4.36.0）仍在进行。
- 随 Lean v4.36.0 捆绑的 con-leche 与 con-ron：**declined**（exit 2，页上写这不是 rejection），原因是旧二进制不支持证明里的一个 reflexive inductive type；而上面的 con-leche `master` 可以。这一点与稍后联合声明里「包括官方 kernel、con-leche 和 con-ron」的表述不完全同步。本批没有在声明发布后再刷新 MIT 页，也没有重跑这些检查器，因此只并记两个时间戳上的文字，不判断后来是否补跑了捆绑版或 master 版。

五个被核验的定理（挑战文件只导入 Mathlib，表述取自该页）是：Mathlib 自己的 `RiemannHypothesis`（ζ 的非平凡零点实部为 1/2；排除 `s = 1`，因为 Mathlib 在极点处给了约定值）；同一命题的展开写法；所有 Dirichlet L 函数在 Re s > 1/2 处非零（平凡特征在 s = 1 的极点除外）；临界带内的零点都在临界线上；以及通常陈述 GRH 时用的本原特征形式。页上写明：这里的「GRH」指 **Dirichlet L 函数**（所有模、所有特征）；Dedekind zeta、Hecke L 以及一般的自守 L 函数不在已检查的命题里。这与 Alpöge 文中「方法很容易推出 GRH、并预期将来能到 ERH」应分开读：社区核验的范围以挑战文件里的五条为准。

该页还把证明与独立形式化 kimihiro64/Robin1984 合并，得到不提及 zeta、也不另加假设的 Robin 不等式与 Lagarias 不等式，作为不依赖 Mathlib 对 zeta 定义的算术后果检查。合并 export 约 61.75 GB；页上写若干独立 kernel 已接受，`lake comparator` 在 12:55 UTC 时仍在跑。其他 caveat 包括：构建在未沙箱的云机器上进行，且是直接调用 `lean` 而不是完整的 `lake build`；每文件 `.olean` 哈希会依赖构建路径；独立 kernel 检查的是 export，作者本人尚未把该 export 的哈希与一次沙箱 `lake build` 的产物对照。

## 「机器检查通过，算不算证明了」

联合声明的立场是：在上述四条标准下，命题和证明都被认证为正确。Alpöge 自己则把目前的形式化看成「先交出机器可检查的论证」，并承认自己尚未掌握其周围一大片数学，打算再写出人能读的文本。换言之，社区认证的是 **Lean 相对 Mathlib 定义、并经多个 kernel 检查的形式化证明**；它不等于一篇已被人消化、简化后的传统数学论文。宝玉把这个问题列为视频的第四点，本批没有视频口播可引。

## 关键词

Riemann Hypothesis, Generalized Riemann Hypothesis, Lean, Mathlib, Lean FRO, Levent Alpöge, Claude, Anthropic, formal verification, con-leche, nanoda, Andrew Sutherland


## 相关后续（2026-11-24 早批，非证明本身）

- 宝玉在次日发了 P / NP 入门讲解，见 [2026-11-24-宝玉科普：P与NP，以及为什么有人会操心P-=-NP.md](2026-11-24-宝玉科普：P与NP，以及为什么有人会操心P-=-NP.md)。
- Meta CAIO Alexandr Wang 把这次形式化证明当作《Superintelligence is Arriving》一文的智力转折点，见 [2026-11-24-Wang把「AI协助完成黎曼猜想形式化证明」看成智力层面的转折点.md](2026-11-24-Wang把「AI协助完成黎曼猜想形式化证明」看成智力层面的转折点.md)。这是立场文章，不是对证明的新鉴定。


## 续：Alpöge 回应争议（2026-11-25 早批）

- Source: [@dotey 长帖](https://x.com/dotey/status/2125081053098373590)（2026-11-24 12:16 北京时间），引用 Alpöge 原文 [@__alpoge__/2124987173439209561](https://x.com/__alpoge__/status/2124987173439209561)（2026-11-24 06:03 北京时间，标题相当于《Stupid things I did》）
- 本批已打开宝玉所链的 [Quanta Transformation 更新](https://www.quantamagazine.org/updates/transformation/#168181)（短链先到 /update/168181/ 再跳转；文中有 2026-11-24 更正）
- Captured: 2026-11-25 08:30 北京时间 @dotey 早批
- Confidence: Alpöge 原帖已读全文；「25 万页是玩笑」已与原帖和 Quanta 11-24 更正对齐。形式化被认证为正确，仍以既有笔记中的 Lean FRO / Mathlib 联合声明和 MIT 核验页为准，本批没有重新刷新 MIT 页。宝玉提到陶哲轩「初步浏览后认为证明动用了现代朗兰兹纲领和算术几何的全部武器」，以及克雷研究所百万美元奖金需期刊发表满两年并获共识——前者在本批打开的 Quanta 更新里没有找到对应原话，只作为宝玉转述记录；后者本批未打开克雷官网复核。

Alpöge 的原帖主要认了四件事：

1. **「250,000+ pages」是玩笑。** 他觉得大数字很好笑，本想靠主定理里「实数全序」那种过分迂腐的写法让人看出是玩笑，结果被当真。宣布后几天他没在社交网络上说话（不过看梗图看得挺开心），现在为此道歉。他还拿先前四维杨-米尔斯存在性工作做对比：当时慢慢啃了约 6 万页 slop，委员会后来要求看 Lean，让他觉得白费功夫，但 60,000 仍然好笑。他提到陶哲轩劝人不要在论文里开玩笑，并写自己把《谋杀绿脚趾》（The Big Lebowski）的梗塞进了材料里，现在才明白为什么不该这样。他不愿给这个问题配一份 AI 注水说明，又觉得自己写不出可读文本，于是 went off the Lean to lengthmaxx。
2. **Lean「满是垃圾」，但能编译。** 所有对代码质量的批评他都接受；他本应清理，但清理起来「莫名地困难」。
3. **Scott Armstrong（@scottnarmstrong）看穿了他的拖延习惯。** 学生时代就有定理拖了将近十年才写成文章；这次他希望更负责。他也承认中间有很多 yolo，估计最后大部分都不必留下，更懒的做法是等到它被大幅简化。
4. **他漏说了自认为真正重要的一点。** 这类论证本身只是「在插值定义时的原材料」。数域上还没有（一个）H¹ object；对非专业读者来说，之所以要为这些论证苦战，是为了得到定义，这一点事先并不显然。就像他觉得必须为一种极其简单的 Weil / Deligne 而战一样，他觉得黎曼猜想本应很容易，「任何真正的困难都说明我们现在的框架还很蠢」。

宝玉长帖把结论提前说清楚：证明本身没有问题，他认错的是「表述开玩笑」和「代码太乱」。宝玉对社区认证的概括（联合声明确认命题没有被偷换、多人编译一致；Sutherland 核查只用到 Lean 的标准公理）与既有笔记一致，细节仍以联合声明和 MIT 页为准，不在此重复全部检查表。

Quanta 2026-11-24 的更新写明：他们先前转述过 Alpöge 原文里「请 Claude 写一份人能读的证明，结果输出超过 25 万页」这一数字；Alpöge 现在说那是玩笑，并写 “I find big number extremely hilarious.” 同一期周报还记录了几条相邻背景，供对照、并非对本证明的新鉴定：11 月 21 日形式化共同体声明「完全有信心」证明正确，数学家正借助 AI 把 Lean 反推成人类可理解的论证；Maksym Radziwill 认为 Lean 代码回答不了科学最关心的「为什么」，并对 Alpöge 四页短文里的表述表示不信任；约翰·霍普金斯大学数学系更新了招生与招聘标准，写明如果没有证据表明作者理解其内容，则不对书面工作给正权重。宝玉把「机器已经确认它对、人类还不知道它为什么对」和 Radziwill 这类「Lean 回答不了为什么」的意见写进了长帖，与上述报道方向一致。

## 续：人能读的证明出来之后，Reddit 在问什么（2026-11-29 早批）

- Source: [@dotey 长帖](https://x.com/dotey/status/2126808576291193182)（2026-11-29 06:40 北京时间），引用 [@divakarhebbar](https://x.com/divakarhebbar/status/2126419289276068340) 的 Reddit 截图，以及 [@stanislavfort](https://x.com/stanislavfort/status/2126608654874898842) 的不同意见
- Captured: 2026-11-29 08:30 北京时间 @dotey 早批
- Confidence: 这条是对社区讨论的转述，不是对证明本身的新鉴定。帖文里的用户名、约 450 / 约 233 个赞，以及「美国 2025 年纯数学经费约 1.5 亿美元」「Anthropic 一次运行就能花这么多」等数字，都来自宝玉对 r/mathematics 讨论（及 Divakar 截图）的转述；本批没有打开对应 Reddit 帖去核对赞数和原话，也没有去核 1.5 亿美元这一经费数字。Stanislav Fort 的不同意见已读原文。

宝玉写：黎曼猜想被 AI 辅助证明后，r/mathematics 有人问——现在人能读的证明已经出来了，懂这个领域的人有没有「我怎么没想到」的感觉，以前没人想到的关键思路是什么。点赞最多的回答没有讲数学，而是说人类一直没解出来，是因为投入的钱和人太少。

按他的转述：用户 tronald_dum 约 450 个赞，说真正花大半辈子攻这个问题的人很少；美国 2025 年给纯数学的经费只有约 1.5 亿美元，还分散在很多分支，而 Anthropic 一次运行就能花这么多，还不算训练费用；如果把解决黎曼猜想当成头等任务、全人类一起投入，很快就能解决。Enough-Mud3116 约 233 个赞，同意这个看法，并说数学家要养家、要教书，这些占掉了本可以用来解题的时间；还拿新冠疫苗几个月做出来，是因为当时给了最高优先级作比。

Stanislav Fort 引用这条讨论时表示不理解：他认识的许多数学家从来不是靠钱驱动的，就算给陶哲轩 10 亿美元，他也怀疑不会因此去证出黎曼猜想；像这样的天才供给也极有限。他认为人类数学对增加投入的弹性并不大。宝玉引用了这条，但长帖正文本身是在转述 Reddit 上票数最高的那种「资源太少」解释，没有再评论 Fort 的反对。

## 续：James Maynard 在 Numberphile 谈「证明倒下之后」（2026-11-30 早批）

- Source: 宝玉长帖 [@dotey/2126886554870120927](https://x.com/dotey/status/2126886554870120927)（2026-11-29 11:50 北京时间；附四段剪辑，本批未审看），引用 Numberphile [@numberphile/2126450804781679020](https://x.com/numberphile/status/2126450804781679020)（2026-11-28 06:59 北京时间）。访谈完整视频：[Riemann Hypothesis (James Maynard reaction) - Numberphile](https://www.youtube.com/watch?v=FMJrEzK1wz4)（短链已解析到此地址；本批没有观看视频，也没有打开 YouTube 页面正文）
- 相邻整理：陶哲轩做客 Hard Fork 的一期，见 [2026-11-30-陶哲轩做客Hard-Fork：当证明变成大模型「副产品」之后.md](2026-11-30-陶哲轩做客Hard-Fork：当证明变成大模型「副产品」之后.md)
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 下面情节、判断和引语都来自宝玉对访谈的长篇整理，不是对 Maynard 原话的核验。形式化是否被接受，仍以既有笔记中的 Lean FRO / Mathlib 联合声明和 MIT 核验页为准，本批没有重新刷新这些页面。宝玉文中仍写到「传言篇幅高达 25 万页」；既有笔记已记录 Alpöge 后来说明这个数字是玩笑，见 2026-11-25 节。

宝玉把这期访谈概括成三个问题：AI 到底有没有真正的创造力；当机器开始「暴力开采」人类最高智慧结晶时，工作的意义还剩什么；在超级智能面前，人类该如何思考与学习。

按他的转述，消息传出当晚，2022 年菲尔兹奖得主 James Maynard 正在中国参加纪念黎曼诞辰 200 周年的学术大会，第二天就要做题为《黎曼猜想：过去、现在与未来》的报告，PPT 前一天刚交。他在酒店刷到证明消息，因为发布者是就职于 Anthropic、此前已多次参与 AI 数学突破的 Levent，第一反应觉得「大概率是真的」，同时又害怕交出的只是人类无法理解的「机器垃圾（machine slop）」。宝玉写他后来的判断是：证明不仅大概率成立，而且绝非不可理解的黑盒，一到两年内人类就能消化并读懂。这是 Maynard 的判断（经宝玉转述），不是本批的新鉴定。

关于「有没有创造力」，宝玉转述 Maynard 的评价是：「在那之前，没有任何人类接近这个证明的思路。」初步拆解后，数学家在证明里看到一个「金块」：一份针对韦伊猜想（Weil conjectures）的、更简洁也更具体的新证明，没有硬搬德利涅（Pierre Deligne）那套难以移植的工具，却另辟蹊径连到解析数论，并迅速吸收近期「拟黎曼猜想」等进展。宝玉引用的原话大意是：如果这些特质出现在人类身上，我们会称之为创造力与极佳的数学品味。

访谈后半，宝玉写另一位受访者把现在的 AI 比作在海里「用炸药捕鱼」，一次性能轰出几百个难题的答案；Maynard 也自嘲，自己许多不依赖黎曼猜想的弱化定理，作为头条新闻的价值被「彻底炸飞」。他给出的两个视角是：过程中发明的思想工具有独立生命力；核心瓶颈已从「证明真伪」转向「人类理解」。宝玉转述的思维实验是：假如外星人发来一份可靠的零知识证明，只告诉你猜想是对的、却不说原因，数学家并不会满足。形式化只是一小部分，数学的灵魂是对结构与原因的理解。

对个人工作方式，Maynard（仍为宝玉转述）说自己愿意用 AI 建立直觉，例如让它带着走一遍复杂证明的简单特例，但必须主动停下来，自己走开想一想——哪怕没有 AI，只看标准答案也无法产生真正的理解，必须亲自碰壁。主持人与他约定，一两年后若他彻底读懂证明，再来录一期讲解。

这段追加只记录访谈整理，不修改前面关于联合声明、MIT 核验页和「25 万页是玩笑」的结论。
