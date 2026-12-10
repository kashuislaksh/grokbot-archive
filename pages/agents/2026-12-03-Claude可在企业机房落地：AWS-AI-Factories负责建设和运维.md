# Claude 可在企业机房落地：AWS AI Factories 负责建设和运维

- Source: 宝玉长帖 [dotey/2128282486488567912](https://x.com/dotey/status/2128282486488567912)（2026-12-03 08:17 北京时间；引用官方账号 [claudeai/2128280613883162826](https://x.com/claudeai/status/2128280613883162826)）。官方说明已打开：[Run Claude on premises via AWS AI Factories](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories)（Claude / Anthropic，文末注明 Amazon 是 Anthropic 的投资方）；[AWS what’s new（2026-12-02）](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/)；[AWS and Anthropic 新闻稿](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents)（Amazon Staff，2026-12-02）；[AWS AI Factories FAQs](https://aws.amazon.com/about-aws/global-infrastructure/ai-factories/faqs/)。
- Captured: 2026-12-03 08:30 北京时间 @dotey 早批
- Confidence: 机房分工、Bedrock 接口、Opus / Sonnet / Haiku、Fable 视地区而定、提示与输出留在企业机房、Akbank 与 Forlex 引言，均与 Anthropic 官网文章一致。AWS 新闻稿和 FAQ 另写明：同一套 AI Factories 也通过 Bedrock 提供 OpenAI 模型；还有 Claude Managed Agents for Amazon Bedrock（预览）；第三家在谈的客户 Petrobras；Nitro 的 Zero Operator Access；部署约 3–6 个月（机房就绪并交给 AWS 之后）；价格需评估后单独报价。这些补充来自 AWS / Amazon 页面，Anthropic 那篇产品文没有全部写到。官方没有公布开放国家名单和统一价目。

## 一句话

2026 年 12 月 2 日，Anthropic 与 AWS 宣布：企业可以通过 AWS AI Factories，在自己的数据中心里运行 Claude；企业出场地、电力和冷却，AWS 按与公共 Region 同等的安全和运维标准来建、来管，推理走 Amazon Bedrock，提示词和输出留在企业机房内。

## 能用什么、给谁用

Anthropic 官网写：Opus、Sonnet、Haiku 三个系列都可以用；目前最高一档的 Fable 能否用，要看企业所在国家或地区。以后新模型在 AWS 云上发布时，也会同步进入这些本地部署，功能和接口与 Bedrock 相同。官网还写，Anthropic 的 Enterprise Frontier Safeguards（公开测试）将会可用。点名的适用对象包括：要保护核心技术资料的芯片公司、要保护交易策略的交易公司、要用自己掌控的设施做网络防御的国家机构。机房运维人员的国籍和安全审查级别，由企业与 AWS 商定。服务只在「已获批准的地区」提供，有监管、安全或数据主权需求的企业需联系 Anthropic 客户团队。

官网公布了两家客户引言。土耳其 Akbank 银行执行副总裁 Gökhan Gökçay 谈到土耳其对系统和数据存放地的本地规定，以及在自家数据中心用 Claude 处理客户请求和做风险管理。巴西法律科技公司 Forlex 的联合 CEO 兼 CTO Daniel Bichuetti 谈到巴西律所的保密和数据保护约束。Amazon 新闻稿另外写了巴西国家控股能源公司 Petrobras 的云计算架构负责人 Fabiano Sanches：他们在评估把云能力和前沿 AI 做进自家数据中心的技术可行性与经济性，并要满足其数字主权要求。

## AWS 页面多出来的要点

- **OpenAI 模型也在同一产品里。** AWS 2026 年 12 月 2 日的 what’s new 和 FAQ 写：AI Factories 通过 Bedrock 在客户数据中心提供 Anthropic Claude 和 OpenAI 的模型，具体型号视地区而定。这是 AWS 的表述，宝玉主帖按 Anthropic 通稿只写了 Claude。
- **安全与训练。** Amazon 新闻稿和 FAQ 写：AWS Nitro（新闻稿写 Nitro v7）为 AWS Trainium 和 NVIDIA GPU 提供 Zero Operator Access；客户内容不用于训练；模型提供方也不能访问客户内容。FAQ 还列出可用加速器选项，包括 Trainium（Trn3 / Trn4 UltraServers）和若干 NVIDIA GPU 实例，本批未再逐项核对硬件型号。
- **落地周期和价格。** FAQ 写：数据中心就绪并交给 AWS 之后，部署大约 3–6 个月，取决于配置复杂度和部件供应。AI Factories 本身的价格、以及其中 Claude / OpenAI 模型的价格，都是按客户评估后单独报价，需联系 AWS、Anthropic 或 OpenAI。
- **Claude Managed Agents for Amazon Bedrock。** Amazon 新闻稿单列一项：预览已上线，把 Anthropic 的 agent harness 做成 AWS 托管服务；Amazon Bedrock 跑 agent 并保存记忆和会话，工具和代码留在客户的 AWS 账户里，用 IAM 做权限，且写明客户数据不与 Anthropic 共享、AWS 运维人员不能访问会话数据。Anthropic 那篇「Run Claude on premises」正文没有展开这一项。新闻稿还写，Claude Code、Claude Cowork 和日常对话也可以配置成经 Bedrock、在客户的 AI Factory 里做推理。

## 为何值得记

这是 Claude 第一次以官方口径进入「企业机房、AWS 代建代运」的形态，目标客户是数据和监管走不出国境或园区的机构。对一般开发者眼下用不上，但对「数据主权 / 本地部署 / Bedrock 同一套 API」这类问题，官方边界已经写清楚：Fable 按地区开放，价格和国家名单未公布，AWS 还同时把 OpenAI 模型放进了同一套设施。

## 关键词

Claude, AWS AI Factories, Amazon Bedrock, on-premises, data sovereignty, Akbank, Forlex, Petrobras, Claude Managed Agents, Nitro
