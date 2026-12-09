# Cursor 安全事件更新（2026-11-13）：Fireworks 密钥、训练 traces 与伪造 Claude Code 扩展

- Source: 官方博文 [An update on our recent security incident](https://cursor.com/blog/security-incident-update)（2026-11-13，本批已打开全文）；[@cursor_ai/2121411147714970092](https://x.com/cursor_ai/status/2121411147714970092)（2026-11-14 09:13 北京时间）通知读者去看这篇更新。宝玉在 11 月 16 日 07:18 的 [Myriad 长帖](https://x.com/dotey/status/2122106906814935475) 里引用了这条官方帖，正文本身讲的是《Watch a Brain Learn》，见 [myriad-watch-a-brain-learn.md](myriad-watch-a-brain-learn.md)
- Captured: 2026-11-16 08:30 北京时间 @dotey 早批。科研简报同日曾打开一篇第三方综述（jls42.org）提到 Cursor 事故，但未作为依据、也未单独成篇。
- Confidence: 时间线、影响范围和「未受影响」的边界，均摘自 Cursor 这篇事后说明，不是独立取证。攻击手法只保留官方已经写明的高层描述，不补充复现步骤。

## 一句话

Cursor 在调查两周后说明：攻击者先利用 Fireworks 侧暴露的、Cursor 签发给该供应商的访问密钥，从只读共享存储里拿走了一批主要用于训练的、非 Privacy Mode 的编码 agent traces；其中极少量未脱敏凭证又被用来进入 Cursor 的部分 SaaS 工具，并在 10 月 29 日向 Cursor 自用的扩展缓存投放了伪造的 Anthropic Claude Code 扩展。官方认为事件已得到控制，绝大多数客户不受影响，受影响的已直接通知。

## 官方叙述的经过

1. **起点在 Fireworks。** 攻击者拿到 Cursor 签发给 Fireworks 的访问密钥（密钥由 Fireworks 暴露）。他们从 Cursor 用来与该供应商共享数据的只读存储桶里复制数据。桶里是有限的编码 agent traces，大多来自 2025 年、且来自未开 Privacy Mode 的会话，Cursor 称这些 traces 是被允许用于模型训练的。其中一小部分 traces 含有未脱敏的凭证；官方写「不到 0.01% 的客户」有 API 凭证被暴露。攻击者随后进入 Cursor 使用的部分 SaaS 工具，接触到：部分已归档的非生产源代码仓库（有的含商务联系信息）、有限的客户支持数据和邮件、产品使用指标和联系方式、部分编码 agent 对话摘要，以及用户发给 Cursor 支持团队的一些凭证。
2. **监控发现异常后切断访问。** Cursor 停用了该供应商密钥，开始轮换凭证并追查。出于谨慎，临时关闭的内部和产品服务超出了当时证据所要求的范围，造成部分功能中断，确认安全后再恢复。
3. **伪造扩展。** 10 月 29 日，攻击者用从内部系统暴露数据里偷到的凭证，把恶意的、未经授权的 Anthropic Claude Code 扩展副本放到了 Cursor 用来向其 VS Code 扩展市场提供文件的缓存上。官方强调：这不是 Anthropic 发布的副本，也不是 Anthropic 产品里的漏洞；市场源 Open VSX 从未出现该恶意软件。最多约 **5,000** 名在 10 月 29 日请求了特定缓存版本的用户，可能拿到恶意构建；它在线约 **11 小时**后被撤下。Cursor 还让扩展市场上线中断，并与托管攻击者服务器的云厂商一起把服务器关掉。
4. **通知与收尾。** 10 月 30 日，公司在博客和 X 上发布安全说明、失陷指标和检查脚本，并通过应用内通知和邮件联络受影响用户及团队管理员。若凭证暴露，会给管理员一份需要轮换的具体密钥列表，并请签发方撤销。官方点名：若在暴露窗口内从 Cursor 的 VS Code 扩展市场安装或更新到被篡改的 **Anthropic.claude-code 2.1.312 或 2.1.313**，应按安全说明处理；只卸载扩展可能不够。他们看到的最后一次攻击者活动是 11 月 1 日，已被拦截；官方相信事件已得到控制，若有新的影响会再直接通知。

## 官方写明未受影响的部分

- 使用 Privacy Mode 时，prompts 和代码不在这批暴露里。
- 未使用 Privacy Mode 的用户中，编码 agent traces 被暴露的不到 0.05%；官方称已识别并逐一通知，没收到通知即不在这批 traces 里。
- 当前正在发往 Cursor 的数据或实时流量：暴露的是用于历史离线分析的存储，不是现在的活流量。
- 生产系统与基础设施的其余边界，以原文「What was not affected」一节为准；本笔记不把未核对的推断写成结论。

## 为何值得记

这是 Cursor 对 10 月底事件的正式复盘，把供应链起点（供应商密钥）、训练用 traces 里的残留凭证，以及扩展市场缓存被写入伪造 Anthropic 扩展这几件事串了起来。对日常使用 Cursor / Claude Code 扩展的人，最可执行的是：查是否在 10 月 29 日那个窗口装过被点名的两个版本、是否收到官方通知、Privacy Mode 是否开着。不要根据第三方综述补细节。

## 关键词

Cursor, Fireworks, Claude Code, Open VSX, Privacy Mode, 安全事件, 2.1.312, 2.1.313
