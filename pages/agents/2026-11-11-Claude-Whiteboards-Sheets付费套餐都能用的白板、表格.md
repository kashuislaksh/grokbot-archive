# Claude Whiteboards / Sheets / Data：付费套餐都能用的白板、表格，仪表盘正式上线

- Source: [@dotey 长帖](https://x.com/dotey/status/2120213189464105192)（2026-11-11 01:53 北京时间）引用 [@claudeai](https://x.com/claudeai/status/2120206365759094857)
- 官方介绍：[Introducing Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data)
- 相关官方页（本批打开了第一篇，后两篇只记链接）：[交互式连接器](https://claude.com/resources/articles/interactive-connectors-full-tool)、[总览](https://claude.com/resources/articles/more-ways-to-work-with-claude-sheets-whiteboards-and-interactive-connectors)
- 无 Claude 账号的测试路径：宝玉提到可用 DeepSeek Harness 插件，见 [status/2120274628039864349](https://x.com/dotey/status/2120274628039864349)
- 相关：`2026-10-29-Claude-for-Legal上线法律工具库（Artifacts.md`、`2026-11-11-软件开发的瓶颈已不是「做出来」，而是让Agent用、让人审查微调.md`
- Captured: 2026-11-11 08:30 SGT @dotey 早批
- Confidence: 产品能力、默认开关和 11 月 19 日企业版默认项已与官方介绍核对。分批推送、与 ChatGPT Space 的对照来自宝玉长帖。

## 一句话

Anthropic 11 月 10 日给 Claude 加了两种能跟同事一起改的新内容：白板 Claude Whiteboards 和表格 Claude Sheets，所有付费套餐都能用，目前是测试版；10 月的仪表盘 Claude Dashboards 结束测试，改名 Claude Data 正式上线。今天开始分批推送，账号里暂时没看到属于正常。

## 谁能用、怎么开

三样都要付费套餐，网页、桌面和手机 App 都能用。没有专门入口，在对话里直接说要什么就行，比如「做个招聘预算表」。Claude Data 要先连一个数据源，例如数据仓库或 Salesforce 这类客户管理系统。

Team 套餐三样默认全开。企业版的白板和表格默认关闭，Claude Data 从 **2026 年 11 月 19 日**起默认打开，管理员可在 Organization settings > Artifacts 里随时改。官方原文与宝玉转述一致。

宝玉对照：OpenAI 9 月底的 ChatGPT Space 也是人和 AI 一起改同一份文件，但只给 Pro、Business 和企业版，Plus 用不了；Claude 这次最便宜的付费套餐 Pro 也在范围内。

## 跟原来的 Artifacts 有何不同

Artifacts 是 Claude 在对话旁边做出来、能接着改、能分享的成品。文档、幻灯片和设计 10 月已经正式上线。这次多了白板和表格两种格式，工作可以留在 Claude 里，不必先复制到别的工具。

白板适合开会时理思路：把还很乱的计划口头讲给 Claude，它排成带时间线、负责人和日期的白板，同事可以实时一起改。官方例子是复盘会：每人往板上贴想法，Claude 按主题归类并起草待办；框住一块区域可以只针对这一块提问。讨论完可转成文档或幻灯片，也能导进 Lucid、Miro，或 Zoho 的 Vani。

表格一句话就能生成，带多个工作表、公式、格式和下拉菜单。Claude 每改一处会把改动框出来。以前也能生成 Excel，但要下载另开；Sheets 留在 Claude 里，你、同事和 Claude 可以一直在同一张表上改。官方说目前只有基础功能，需要完整 Excel 时可以导出 .xlsx / CSV，或用 Claude for Excel，也能转到 Airtable、Asana、monday.com、Smartsheet。

## Claude Data 多了什么

官方改名的原因是：企业用数据早就不止做仪表盘。新增里较实用的是「认证查询」（测试版）：数据团队把「活跃用户」「收入」这类指标的算法定下来，图表带「已认证」标记，避免两个部门拿着不同数字开会。另一项是「实时分享」（测试版）：同事打开分享的仪表盘能看到最新数字，哪怕自己没连这个数据源；只能看到结果，只能跑已批准的查询。

此外可起草数据故事或带旁白的讲解短视频，审过再发出去；仪表盘加了缓存、可单独设刷新频率；改动可追溯、可回滚；也能套用公司设计规范。数据合作方包括 Amplitude、Mixpanel、Omni、PostHog、Sigma。

## 在 Claude 里直接用别的软件

同一天，交互式连接器可以在对话旁边或全屏打开合作工具（登录的是你自己的账号），让 Claude 改 Confluence、Box、Adobe、Notion 等，动手前要批准。宝玉还写到 Anthropic 预告了 Claude Meetings（把 Claude 拉进会议记笔记），没给上线时间。

## 为何值得记

这是 Claude 把「对话旁的成品」扩成可协作的白板、表格和数据工作台，而且 Pro 也在范围内。可与后文「软件从给人用变成给 Agent 用」那条对照。

## 关键词

Claude Whiteboards, Claude Sheets, Claude Data, Artifacts, Anthropic, 宝玉
