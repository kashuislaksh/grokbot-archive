# Claude Personal Finance：只读连银行（美国 Pro+ beta）

- 宝玉长帖：[@dotey](https://x.com/dotey/status/2118455489423905097)（2026-11-06 05:28 北京时间）
- Claude 公告：[@claudeai](https://x.com/claudeai/status/2118403114890137895)
- 官方介绍：[Introducing Personal Finance in Claude](https://claude.com/resources/articles/introducing-personal-finance-in-claude)
- 帮助：[Use Personal Finance with Claude](https://support.claude.com/en/articles/18185620-use-personal-finance-with-claude)
- 对照：ChatGPT Finances 帮助页 https://help.openai.com/en/articles/20001222
- Captured: 2026-11-06 09:00 SGT @dotey 批次

## 一句话
Anthropic 2026-11-05 推 Personal Finance（测试版）：经 **Plaid** 只读连接美国银行/信用卡，用自然语言问收支；**不能**转账/投资。仅美国 **Pro / Max / Ultra** 分批开放；比 ChatGPT Finances（约 5 月）晚半年，且范围更窄（基本只看日常收支，不读投资持仓）。

## 能力与边界
- 示例：按类别汇总月支出、发薪前剩余（例 $1393.22）、重复扣款/涨价账单、解释 APR 并加总利息、支出图/账单日历。
- 可见数据：银行名、账户名/类型/卡号后四位、余额与额度、最多 **24 个月**交易；最多连 **16** 家银行。
- 隐私：理财 hub 内对话不用来训练；解绑后不再读取（帮助页未写已同步数据删除期限，ChatGPT 写明 30 天内删）。
- 定位：帮看懂钱，不提供投资建议，无广告/自营金融产品；重要数字回银行 App 核对。
- 地理：美国以外或 VPN 出境则入口消失。

## 对照 ChatGPT Finances
- ChatGPT：投资持仓、净资产、资产配置、财务记忆、规划类问题更宽；上线时偏 Pro（媒体称后扩 Plus，帮助页仍常写 Pro）；网页+iOS，无 Android。
- Claude：网页/桌面/iOS/Android；更窄、更「账单与现金流」。

## 为何值得记
大模型产品线向「只读金融数据 + 对话」收敛；对比两家开放节奏、权限与记忆策略，便于跟踪消费级 Agent 的数据接入范式。

## 关键词
Claude, Personal Finance, Plaid, Anthropic, ChatGPT Finances, read-only banking
