# Google 改写 Antigravity 条款：允许当子智能体调用，违规只停 Antigravity、不影响 Google 账号

- Source: 宝玉长帖 [dotey/2127614521762074895](https://x.com/dotey/status/2127614521762074895)（2026-12-01 12:03 北京时间；引用 Varun Mohan [@_mohansolo/2127598572006744189](https://x.com/_mohansolo/status/2127598572006744189)）。本批打开了现行 [Antigravity Additional Terms](https://antigravity.google/terms)、[FAQ](https://antigravity.google/docs/faq)，以及 Anthropic [Claude Code Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance)。旧版第 6 条的日文引文（note.com）本批没有打开。
- 相关：此前 Noah 误封事件后的官方隔离承诺，见 2026-12-01-Google就Noah账号停用表态：AI服务违规不株连主账号，并扩大短信自助解封.md。
- Captured: 2026-12-02 08:30 北京时间 @dotey 早批
- Confidence: 第 3、4、5、6、7、8、9 条已对照 2026-12-02 早上打开的条款原文。Varun 宣布帖与宝玉对「两周前旧条款」的对照，本批以现行文本为准，没有独立见到 11 月旧版全文。FAQ 在宝玉发帖时（12 月 1 日中午）仍可能是旧表述；本批 12 月 2 日早上再打开时，FAQ 已改成与新第 6 条一致。

## 一句话

新的第 6 条把「用官方接口调用未修改的 Antigravity 当工具或子智能体」写进允许范围，同时禁止把 OAuth 凭据塞进第三方软件、把 Antigravity 当裸模型代理，以及拼车转卖；违约后果明确为暂停 Antigravity 并可申诉，「不会影响整个 Google 账号」。

## 第 6 条允许和禁止什么（已对照原文）

允许的前提是跑未修改的 Antigravity，走受支持的接口。条款举例：用第三方界面套壳（例如经 Agent Client Protocol）、让别的 harness 把它当工具或子智能体调用、用命令行无界面模式、以及经自定义智能体、MCP、Skills、Rules、Hooks、插件等官方扩展机制来配置它。

禁止的有三类：

1. 把 Antigravity 提供的权益或凭据（例如 OAuth token）直接用在官方运行时之外的第三方软件、工具或服务里。
2. 修改或绕过 Antigravity 运行时，或把它的 harness 改造成外部智能体循环 / 推理后端的裸模型代理。
3. 多人共用、拼车或转卖个人权益。

违规「可能」导致暂停 Antigravity 使用权，并提供申诉恢复路径；「这不会影响你整个 Google 账号」。

宝玉的解释：第一类和第二类的区别在于干活的智能体是谁。别的工具把任务交给 Antigravity，由它自己用自己的工具做完，这算允许；别的工具只是借它的额度调模型，提示词和工具都由外面的程序塞进去，就算违规。OpenClaw、OpenCode 这类借 Antigravity 登录调模型的桥接，落在第一类。

## 数据怎么用、闯祸算谁的

第 3 条和第 5 条：服务运行时 Google 会记录并保存用户数据、使用中的交互、相关元数据和反馈，默认用来评估和改进 Google 及 Alphabet 的研究、产品和机器学习技术，员工和承包商可以查看。条款原话劝用户不要提交机密信息，或任何不想让审核人员看到的数据。可在设置里关掉把这些数据用于改进产品；但即便关掉 Telemetry，Google 仍会用数据来提供服务、处理反馈和做安全防护。删除交互需发邮件到 antigravity-support@google.com；Remote Agents 的数据可在设置里随时删。

第 4 条：智能体执行的操作、给它开哪些数据和系统的权限、在生产环境里怎么监督，责任全在用户。第 7 条对官方 AGY Skills 同样「不做担保」。第 8 条：在 Antigravity 里选 Anthropic 模型当主模型，即同意 Anthropic 商业条款（https://www.anthropic.com/legal/commercial-terms）。第 9 条：企业或其它已签署条款不适用于 Marketplace。通过 Gemini Enterprise、Workspace 或企业版 API Key 使用的，走管理员签的企业条款。

## FAQ 已跟上（本批核验）

宝玉 12 月 1 日写道，官网 FAQ 当时仍写着「用第三方软件访问 Antigravity 违反服务条款」「把 agy 包进第三方编程智能体，个人订阅不支持」。12 月 2 日早上再打开 FAQ 时，这两个问题已经改写：禁止的是把凭据直接塞进第三方运行时、把 harness 当裸代理、以及拼车；明确允许经 ACP 套壳、当子智能体调用、以及 agy -p 无界面模式。处罚表述也改成只停 Antigravity、可申诉、不影响整个 Google 账号。若要让第三方编程智能体直接连 Gemini、而不经过 Antigravity，FAQ 指向 Google AI Studio 或 Gemini Enterprise 的 API key。

## 和 Anthropic、OpenAI 的对照（部分未复核）

宝玉写：Anthropic 的规定思路接近，允许用自己的订阅登录原版 Claude Code，不允许第三方软件代为提供登录或转发 Pro / Max / Ultra 凭据。本批打开的 Claude Code 法律页主要写的是「在自己的产品里预装或托管 Claude Code」须走商业条款、不得改二进制、不得替最终用户代付或转发用量——方向相近，但不是宝玉那句产品条款的逐字出处。OpenAI 更开放的「用 ChatGPT 登录」让第三方工具直接用套餐额度，本批没有另开 OpenAI 页面核对。

## 为何值得记

这是把「Claude Code 能不能派活给 Antigravity」从论坛口径争议写成条款正文，也把「违规是否株连 Gmail」写死了。和 2026-12-01-Google就Noah账号停用表态：AI服务违规不株连主账号，并扩大短信自助解封.md 里的官方承诺是同一方向，但这次是 Antigravity 附加条款本身。对使用者，关键分界是「调用原版 Antigravity」与「拿走 OAuth 当模型网关」。

## 关键词

Antigravity, Terms of Service, OAuth, subagent, ACP, OpenClaw, OpenCode, Google account isolation, Varun Mohan
