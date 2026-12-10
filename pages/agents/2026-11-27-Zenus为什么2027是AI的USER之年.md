# Zenus：为什么 2027 是 AI 的 USER 之年

- Source: [@dotey](https://x.com/dotey/status/2126064795439001780) 转发 [@wzenus / Zenus](https://x.com/wzenus/status/2125791556385083833)（原文 2026-11-26 11:19 北京时间；宝玉转发于 2026-11-27 05:25）
- Article: [为什么2027是AI的user之年?](https://x.com/i/article/1879031432711970816)（本批经原帖 article 字段读完全文，约 4483 字；页面 unwind 返回 404，未单独打开成功）
- Captured: 2026-11-27 08:30 北京时间 @dotey 早批
- Confidence: 下文是对作者判断文的转述，不是评测或共识。文中提到的 RH 被 kill、RSI、benchmark「四个月被 kill 一次」，以及 Agents' Last Exam / SwimMate / Noeri / ApprenticeBench 等例子，均按原文记录，本批没有打开这些项目或论文去核对。

## 一句话

作者把近几年排成 2023 LLM、2024 agent、2025 RL、2026 continual learning，并判断 2027 是 USER 之年：可验证的任务会被 AI 吃掉，人身上那些模糊判断才是稀缺资源；接下来最值得做的是去找用户，并把「什么算好」formalize 成可优化的目标。

## 主要论点

- 凡是只跟「事」打交道、有 verifiable reward 的任务，很快会被 AI 做掉；通用 agent 能稳定完成的事情，价值会慢慢接近 token 的价值。真正重要的工作，是去 verify「什么东西让人觉得有价值」。
- 造出论文、产品或证明已经变得很容易，但判断这些东西有没有价值更难了，因为谁都可以借 agent 更快地刷 metric。他举的例子是：一个工程师一天能 merge 1000 个 PR，也说明不了质量。
- 还有效的度量有两个：你手里有多少别人拿不到的资源，以及你做的东西对人产生了多大影响。这两样都需要真人花时间或花钱。
- 最值钱的是只存在于人身上的 context 和 judgment，原文分成三类：领域专家知识（举 Agents' Last Exam：55 个行业、300 多位专家）；稀缺场景下的 context（举 SwimMate：同时追踪 3 条泳道、最多 36 名泳者）；足够长时间的 context（举 Noeri、ApprenticeBench 这类以公司运营为 context 的 agent）。明显已经在网上的知识会被模型吃掉；不明显的部分还在人的脑子里。
- 对人的影响，他写成「用户愿意投入的时间 × 金钱」。和人无关的难题迟早会被模型攻破；说服人愿意用、找到真正有价值的 use case，还在 chat 屏幕之外。通用聊天框只有一句 “What do you want to do today?”，没有某个领域的 context，这时就会输给垂类产品。
- Cursor 的例子被用来说明：大家都接得到同样的模型，赢在模型之外的工作流（fork 了 VS Code、能读整个仓库、以 diff 呈现、Tab 补全）。稍微偏离用户的 sense，例如只想改一行却重写整个文件，即使用户改得全对，下次也不一定还想用。
- 他区分「愿意看」和「愿意用」：追热点 fit 的是短暂切面；让人用，fit 的是高频场景里真实、多样的 dev set。

## Formalization 和「活得像一个 language model」

他认为接下来最有价值的事情之一，是把人心里那些模糊判断变成一条条 verifiable reward。例如「Claude 不说人话」很难直接当奖励；「少用某些词」可以验证，但并不会因此就说人话。真正要做的，是把这种感觉拆成既能验证、又对齐人类偏好的规则。用户用不用、愿不愿意花时间和钱，是其中最难刷的信号。

对做研究的人，他的劝告是：以前优化是手工活，从第一性原理出发做 benchmark 没有问题；现在优化已经不是瓶颈，真正确定目标才是。应该先去找真实的人，搞清楚他们觉得什么好，再把这个「好」定义成可以优化的目标。

「活得像一个 language model」被写成三种习惯：管理 context，把重复工作积累成 skill，用合适的方式交给模型；像模型一样讲清楚细微差别（例如按钮写 “Delete” 还是 “Delete 3 files”）；像 LLM-as-judge 一样把「应该是这样」写成规则。他提到自己曾把「不说人话」总结成八条规则，核心其实是一条：人读东西的带宽有限，而 RL 之后的模型会最大化信息密度，所以要让模型降低信息密度。

结论句与转发摘要一致：去找 user，去学 sales，去 formalize things。在人心被完全 formalize 之前，人才是 AI 最大的黑盒；现在则是把人的经验变成 AI 白盒的时机。sales 在他的表述里，是一种以成单等明确奖励为目标的 human formalizer。

## 关键词

Zenus, USER year, formalization, verifiable reward, human judgment, Cursor, sales
