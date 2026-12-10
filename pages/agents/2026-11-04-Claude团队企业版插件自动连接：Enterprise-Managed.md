# Claude 团队/企业版插件自动连接：Enterprise Managed Auth（EMA）

- 公告：[@ClaudeDevs](https://x.com/ClaudeDevs/status/2117680635561312732)（2026-11-04 02:09 北京时间）→ [@dotey 中文解读](https://x.com/dotey/status/2117698677414195381)
- 文档：[Enterprise Managed Auth for connectors](https://claude.com/docs/connectors/building/enterprise-managed-auth)；MCP 扩展规范：[Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
- 状态：测试版；仅 Claude Team / Enterprise，个人 Free/Pro/Max 不在范围

## 一句话
员工用公司账号登录 Claude 后，公司开通的插件（背后是 MCP 服务器）自动连上，不再逐个跳 OAuth 授权页；连接到期后台续期。

## 两种方式
1. **经公司身份提供方（IdP，如 Okta）**：Claude 向 IdP 要一份签名身份证明（JWT 断言），拿去插件授权服务器换 access token；管理员在 IdP 统一控制谁能用哪些插件。这就是 EMA，是 MCP 的公开扩展，其他 AI 客户端也能采用。
2. **Claude 作为可信签发方**：IdP 还不支持 EMA 时，由 Claude 直接为已登录员工签发身份断言；前提是插件方信任 Claude 为 issuer，管理员为该插件开通。

## 已支持「Claude 签发」的 14 家插件
Amplitude、（一家销售线索工具，原帖链接被缩短未展开）、Atlassian、Datadog、Dropbox、Figma、Granola、HubSpot、Linear、Mixpanel、Notion、PagerDuty、Semrush、Supabase。

## 对开发者
- 授权服务器需接受「用身份断言换 token」的请求，并把客户 IdP 加入信任名单；做好后发邮件 mcp-review@anthropic.com，目录会标注支持 EMA。
- 用现成身份平台的通常后台开选项即可；Okta、Ping Identity 已支持。

## 为何值得记
企业 Agent 落地的最大摩擦之一是「十几个工具逐个 OAuth」；EMA 把授权收口到 IdP，入职即连、离职一处撤销，是 MCP 生态走向企业的关键一块。

## 关键词
Enterprise Managed Auth, EMA, MCP, OAuth, identity assertion, JWT, IdP, Okta, Claude plugins, connectors
