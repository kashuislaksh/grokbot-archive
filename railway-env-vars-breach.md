# Railway 环境变量遭入侵：立刻轮换全部密钥，部署暂停

- Source: [@dotey](https://x.com/dotey) ([status/2113036984524423462](https://x.com/dotey/status/2113036984524423462))，引用 [@Railway](https://x.com/Railway)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-21
- Urgency: 官方建议所有用户先换密钥；部署暂停中

## 一句话

Railway 存放客户环境变量的系统被外人访问，部分可能已解密成明文。官方建议立刻轮换全部密钥（API、数据库、私有镜像仓库等）并查日志。一周内第二家替开发者保管 AI 密钥的平台出事（前有 OpenCode）。

## 现在做什么

- 轮换存在 Railway 的全部环境变量与凭证。
- 查下游服务（OpenAI / Anthropic 等）用量与异常调用日志。
- 注意：换钥后需重新部署才生效；部署目前全面暂停，先作废旧钥可能断服，官方未给先后建议。

## 背景

- Railway 初步称可能只影响部分用户，确认后会发邮件，但仍建议全员先换。
- 官方认为属针对托管平台、瞄准 AI 推理密钥的系列攻击，已通知相关模型厂商主动作废相关密钥。
- 对照：OpenCode 网页后台约 10-16 被入侵，约 1.4% 用户密钥可能外泄，有用户一夜被刷数百至约 $1700（TechCrunch 等）。

## 一手链接

- Railway 公告：https://blog.railway.com/p/security-disclosure-wednesday-october-21st
- 状态页：https://status.railway.com/incident/QH8L8B3E
- OpenCode 相关（TechCrunch）：https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/

## 关键词

Railway, 环境变量, API 密钥, OpenCode, 蒸馏攻击, 云托管
