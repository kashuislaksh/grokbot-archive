# DeepSeek Harness：想当 Agent 时代的操作系统（插件生态 + 官方扶持）

- Source: [@dotey 引用](https://x.com/dotey/status/2119481319935692908)（2026-11-09 01:24 北京时间）→ [@tianyi（Tianyi Cui）](https://x.com/tianyi/status/2119433744671273441)（2026-11-08 22:15 北京时间）→ 官方 X Article [@DeepSeekHarness](https://x.com/DeepSeekHarness/status/2119431663642153128) / [Growing Together with Our Plugin Community](https://x.com/i/article/2118260976965517312)（2026-11-08 22:07 北京时间）
- Captured: 2026-11-09 09:00 SGT @dotey 早批
- 相关：架构长文见 `2026-11-02-DeepSeek-Harness「Super-agent」架构.md`；baoyu-design 的 Harness 插件见 `2026-10-29-baoyu-design-v2本地跑Claude-Design-Slides.md`
- Confidence: 用户规模与插件数来自官方英文长文（统计截止 11 月 4 日，口径为「走官方 API 的用户」）；文中示范插件未逐一点开验证

## 一句话

DeepSeek 把 Harness 定位成「Agent 时代的操作系统」：官方提供稳定基础能力并内置大多数人需要的通用功能，但「一切皆插件」，内置功能也可以被第三方替换；同时公布了日活、插件规模，并在筹备作者扶持计划。

## 官方数字（截至 2026-11-04）

- DeepSeek Harness v0.1：8 月 13 日上线；桌面端：9 月 29 日发布。
- **日活约 154 万**（counting users on the official API）。
- 每日消耗约 **92 万亿 tokens**。
- 第三方插件约 **3.5 万**个；约 **60%** 的活跃用户曾经构建或安装过至少一个插件。
- 官方承认社区插件成熟度与场景覆盖仍参差不齐。

## 「操作系统」怎么理解（Tianyi + 官方长文同一套说法）

Tianyi（DeepSeek 产品部，做 DeepSeek Harness）说，很多插件作者问：什么样的功能官方会做成内置？如果官方会做，第三方还值不值得做？

他的回答是用智能手机操作系统打比方：系统会内置闹铃和计算器，满足基本需求；但做操作系统的人更希望生态里出现更多、更好、甚至发明操作系统的人从没想过的 App，也希望第三方能做出比内置更好的闹铃和计算器。

官方长文收束段几乎是同一段话的英文版：Harness 提供扎实的基础能力，并内置大多数人需要的通用功能；针对专门工作流、特定行业和个人偏好，鼓励最懂这些需求的开发者用插件探索更好的方案。原文关键句：Under an “everything is a plugin” design, built-in features can likewise be replaced by third-party plugins。

## 官方点名的社区插件（示例，非排行）

安装方式：在 DeepSeek Harness 插件安装页输入包名。

- **dsh-media-desk**（作者 [woniuniuniu](https://github.com/woniuniuniu) / [@woniuniuniuCN](https://x.com/woniuniuniuCN)）：从抓想法、写脚本、做封面到分镜的日常创作工作台。
- **dsh-guizang-design**（作者 [op7418](https://github.com/op7418) / [@op7418](https://x.com/op7418)）：把常用设计和文案打磨技能收成一个插件，文章可变成网页、图片卡片或封面；成品进「我的作品」，可「做一张类似的」。作者强调插件比 skill 更能沉淀作品系列和文风。
- **dsh-context**（作者 [bowenliang123](https://github.com/bowenliang123) / [@bowenliang123](https://x.com/bowenliang123)）：观察上下文如何组成、如何演化，以及多智能体协作时信息怎么变化。作者的说法是：让每个 agent 的上下文和 harness 本身真正开源、回到你手里。
- **agentero-dsh**（作者 [Phil-Fan](https://github.com/Phil-Fan)）：把 Agentero 接进 Harness，论文阅读、高亮、翻译、笔记在同一处，并可让 agent 一起消化观点。

以上 GitHub / X 主页本次未逐一点开，仅按官方长文记录。

## 接下来官方要做什么

- 继续提高插件 API 的稳定性和兼容性，加强插件安全。
- 做官方插件市场，让开发者容易发布、用户容易发现。
- **筹备插件作者支持计划**：token 额度、技术讨论、作品推广；也欢迎创业公司和企业把产品与服务做成插件、探讨合作。
- 兴趣收集表（现阶段只收意向，规则与细节等正式启动再公布）：[飞书表单](https://trtgsjkv6r.feishu.cn/share/base/form/shrcnkRrxNyri4bOF9n48BIYWbb)（本次未打开填写）。

## 为何值得记

这是 DeepSeek 第一次把 Harness 的产品哲学说成「操作系统 + 一切皆插件」，并配上 154 万日活 / 92 万亿 tokens/天 / 3.5 万插件这样可引用的规模数字。对做 Harness 插件（包括 baoyu-design）的人，关键信号是：官方会内置通用能力，但明确欢迎甚至希望第三方替换内置功能；「官方可能做」本身不构成不必做的理由。可与 `2026-11-02-DeepSeek-Harness「Super-agent」架构.md` 的 Super-agent 架构、`2026-10-29-baoyu-design-v2本地跑Claude-Design-Slides.md` 对照。

## 关键词

DeepSeek Harness, 插件生态, 操作系统, 一切皆插件, Tianyi Cui, DAU, token, 插件市场
