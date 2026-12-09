# 局部理解是常态：宝玉把 Goedecke 的代码库论点引申到 Agent 验证

- Source: [@dotey 长帖](https://x.com/dotey/status/2123936278056165393)（2026-11-21 08:27 北京时间），引用 [@sjgoedecke](https://x.com/sjgoedecke/status/2123896364643860985)（2026-11-20 21:48 UTC）。原文已打开：[In defense of not understanding your codebase](https://www.seangoedecke.com/in-defense-of-not-understanding-your-codebase/)（Sean Goedecke，2026-07-11）
- Captured: 2026-11-21 08:30 北京时间 @dotey 早批
- Confidence: 观点短文加实践方法，不是评测。Goedecke 原文论点已与打开的博客正文核对。宝玉后半部分是他的引申和自己的用法，博客里没有对应段落。

## 一句话

Goedecke 的原意是：在大型、高流动的代码库里，局部理解不是失败，而是能达到的最好状态。宝玉同意，并把它用到 Agent：不要指望一个会话里理解整个项目，质量要靠测试、审查和 Agent 自己交证据来兜底。

## Goedecke 原文在说什么

他对比两类环境：小仓库、低流动团队往往认为必须完全理解才能好好干活；像 Google 搜索后端或 GitHub 那样的大仓库，则只能在自己负责的局部做到最好。他认为前一种声音在网上被写得过多。被他引用、也出现在宝玉转述里的原句是："In many software engineering environments, there's nothing wrong with being in a state of partial understanding. In fact, in large systems a partial understanding is the best you can do."

文章主要是在回应 Peter Naur 1985 年的 Programming as Theory Building。他接受「代码只是副产品、真正的产品是程序员脑子里的理论」这一层，但不接受 Naur 后半句：理论一旦丢失，最好把旧程序丢掉、让新团队从零重建。理由有两条：有用户的大系统有大量无法一次性重做的边角情况，成功的重写也是把旧系统一块块切出去改；大公司里被遗弃的代码库被重新接手是常事，可以从一条端到端路径开始，再慢慢扩开。在足够大的代码库里，每个人用的都是不完全正确的理论。LLM 被他写成双刃剑：会妨碍建立细致的心智模型，但也让人更快得到可用的局部理论。

## 宝玉的引申

许多人说 AI 写不好程序，是因为 AI 不能完整理解代码库。宝玉的回应是：在大项目里，程序员也只理解自己负责的一小部分，这是常态；新人短期内同样只能理解一部分，但不妨碍维护。过去靠的是充分的自动化测试，再加上 Code Review（他也把它写成知识传承）。

对 Agent 也一样：让它在一个会话上下文里理解整个项目不现实，它永远只能部分理解，但这不妨碍它改和跑程序。质量同样要靠验证兜底。自动化测试是必须的，但不能过度依赖，因为有些测试本身可能有问题。Code Review 也很难再靠人通读，因为代码量太大，只能让 AI 审查大部分，人只看最重要的部分。

另外一个他最近常用的手段，是让 Agent 自己提供证据：做新功能时交新功能截图，修 bug 时交改前和改后的截图对比。他还提到一个自己还没完全搞明白的用法：让 Agent 自己模拟 API 响应数据，动态生成不同场景的截图，不需要服务端配合。

## 为何值得记

这和前一日 Claude Code「机器做绝大多数阅读、人只在高风险处签字」、以及同批「目标 → 验收 → 改进」可以对着看：局部理解是前提，验证和证据才是可扩展的质量来源。相关：anthropic-solving-code-review.md、dotey-give-ai-goals-and-acceptance.md。


## 11-23 @dotey 早批补：同一套证据思路，已写成五条完整清单

次日宝玉又发了一篇更完整的验证经验：《Agent 说「验证完了」，怎么才能真的信它？》。其中第四条（截图、录屏、HTML 报告；修 bug 交前后对比；模拟 API 数据出多场景截图）和第五条（PR 要小、人只盯 P0/P1 尤其是安全和性能）与本文后半部分是同一套做法，并补上了不要依赖对抗式验证、先给标准再给验收环境、动手前用原型和方案文档验方向。完整转述见 `dotey-agent-verification-five-practices.md`。

## 关键词

局部理解, Sean Goedecke, Naur, 自动化测试, Code Review, Agent 截图, 验证
