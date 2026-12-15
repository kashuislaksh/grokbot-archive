# Google 新版 Gemini agent：聊天与任务合进一条长对话，四国免费；Gemini Live 挂断后继续干活

- Source:
  - 宝玉 [dotey/2132541837277598174](https://x.com/dotey/status/2132541837277598174)（2026-12-15 02:22 北京时间），整理帖全文，附 25 秒视频（未看）
  - 宝玉列出的来源（本批未打开）：[Google 博客：new Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)、[Gemini Live 升级](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)、[帮助中心](https://support.google.com/gemini/answer/19051148)
- Captured: 2026-12-15 08:35 北京时间 @dotey 批次
- Evidence: x-thread（依据宝玉整理帖）

## 是什么

Google 在 12 月 14 日发布新版 Gemini agent。Gemini 左侧菜单多了「Agent」标签，进去是一条一直延续的长对话：随口问的问题、正在推进的计划、交给它在后台跑的差事都在这里。它每天早上发一份当天简报，白天只在有要紧事时提醒，例如账单快逾期、两个会议撞时间。同一天手机上的 Gemini Live 升级：可以边说话边派活，挂断后它照样把活干完。

## 谁能用

- 新版 agent 从当天起在美国、加拿大、澳大利亚、韩国逐步推送，免费；手机、网页、Mac、Windows 都有。Google 说明年初扩展到更多国家。
- 门槛：年满 18 岁、个人 Google 账号（工作和学校账号暂不可用），要打开聊天记录和「任务」功能，并连接 Gmail、日历和 Drive。
- 额度：与 Gemini 的「任务」功能共用一套按算力计的额度，最多同时跑 15 个任务；免费用户每天能用多少，官方没给数字。按帮助中心的总额度表，Plus 是免费用户的 2 倍，Pro 是 4 倍。
- 这条对话不能自选模型，默认用 Gemini 4 Hydrogen，按难度调整思考深度。12 月 9 日进入 Workspace 的 Gemini agent 面向公司账号、针对 Gemini 4 Neon 调优，与这个面向个人的版本不是一回事。
- Gemini Live 新能力范围更广：当天起在 Android 和 iOS 全球推送，支持 70 多种语言和方言，免费，英国和欧洲经济区暂不包括。背后是 12 月 2 日发布的语音模型 Gemini 4 Live；Google 说开口回应快了 3 倍多，据 9to5Google 报道，开口前等待从一秒多缩到 0.39 秒。

## 与「任务」模式的关系

11 月 17 日 Google 已把「任务」功能免费开放：在首页把开关从「聊天」拨到「任务」，它能替用户打电话、比价、下单。新版 agent 把聊天和任务合进同一条对话，不用再拨开关。原来的单独对话和 Notebooks 仍在。Google 说以后在单独对话里也会由 Gemini 自己判断该聊天还是该干活。用过「每日简报」的人，早间简报之后会挪进这条对话。

## 能做什么

- 一次派几件事：问博物馆开门时间、顺手买票、盯某件商品降价。后台干活时 Gemini 图标会变成 Gmail、日历、购物等图标；点开 Activity 能看每一步，随时叫停或接手它的浏览器。
- Gemini Live 能看用户给它看的东西：对着收纳箱拍一圈，它把内容列进 Google 表格；在商店扫几件商品，整理成节日心愿单。锁屏或去开会后继续做，完成后发通知。

## 防出错的设计

- 打电话：可替用户向维修店问报价、向门店问库存、约服务时间，只在美国、加拿大、澳大利亚和新西兰可用，韩国没有。接通后先说明自己是 AI，商家可以退出。
- 付款：只限美国，用 Google Pay。盯价下单要先设商品、商家、预算（最多 1000 美元）和有效期（最多 14 天）。「下单前确认」默认打开，关掉后条件满足就直接付款。
- 登录网站：遇到登录页先问用户，同意后用 Google 密码管理器里的账号登录；每次都要确认。
- 发邮件、改日历、订东西前会先问，可选「仅这次允许」或「始终允许」。帮助中心提醒提示词注入风险：网页或邮件里的恶意指令可能骗它发出用户的邮件内容。网页上的活在单独的硬件隔离虚拟机里跑。

## 与同类比较（宝玉整理）

Gemini agent 的优势是 Gmail、日历、Drive、照片、存好的密码、Google Pay 本来就在 Google 账号里。OpenAI 的 dots 要付费，最低 ChatGPT Plus，地区覆盖更广，能连用户自己的电脑和 Slack。Meta 的 Muse 大部分功能免费，已在美国、英国和欧盟上线，在美国和英国可直接在 WhatsApp 里用。

限制：免费额度没有具体数字；让它读、回 Google 短信是「即将」在 Android 测试，且只给美国手机端的 Google AI 订阅用户；新版 agent 目前只在四国。
