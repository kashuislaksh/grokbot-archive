# Antigravity：配额重置、手机端替代与跨 Workspace 授权

- 来源（均已打开原帖）：
  - [@dotey/2124034738931613802](https://x.com/dotey/status/2124034738931613802)（2026-11-21 14:58 北京时间），引用 [@_mohansolo/2123848516581892181](https://x.com/_mohansolo/status/2123848516581892181)（Varun Mohan，2026-11-21 02:38 北京时间）
  - [@dotey/2123993892353675427](https://x.com/dotey/status/2123993892353675427)（2026-11-21 12:16 北京时间），转发 [@petergyang/2123879309463228445](https://x.com/petergyang/status/2123879309463228445) 的手机端办法
  - [@dotey/2124276341088342155](https://x.com/dotey/status/2124276341088342155)（2026-11-22 06:58 北京时间），引用 [@shengzheyao/2124241548615504371](https://x.com/shengzheyao/status/2124241548615504371)；后续补充 [@dotey/2124299115647348880](https://x.com/dotey/status/2124299115647348880)、[@dotey/2124300679963680926](https://x.com/dotey/status/2124300679963680926)
  - [@dotey/2124301931912757270](https://x.com/dotey/status/2124301931912757270)（2026-11-22 08:40 北京时间）回复「据说下月初开放？」
- Captured: 2026-11-22 08:30 北京时间 @dotey 早批
- Confidence: 配额与缓存数字来自 Varun Mohan 原帖，宝玉只是转述；手机 App「据说很快要发布」、AGY「据说下月初开放给其他 Agent」都是传闻口径，本批未从官方产品页核验。跨 Workspace 授权是宝玉的实际使用问题，tison 称自己开 Turbo 且无 Workspace 时没遇到。

## 配额与缓存：看 Varun，不看 Tibo

宝玉说，如果关心 Antigravity 的重置，不用看 Tibo，应该关注 Varun。他转述的这条是：Antigravity 正通过大幅扩容缓存池，把 Neon 的缓存命中率提升约 **4%**，让同等配额下可完成的任务量至少提升 **20%**；因为此前配额消耗过快，更新完成后会重置一次配额。Varun 原帖原文是 “increase cache hit rate on Neon by around 4% on Antigravity by massive increasing the cache pool size. This will increase what you can get done in quota by at least 20%. Will issue a reset after it’s done since it burned quota faster!” 本批未跟踪重置是否已经落地。

## 还没有官方手机 App：用站点加到主屏幕

宝玉写：Antigravity 目前还没有手机 App（据说很快要发布了），但可以：打开 [antigravity.google.com](https://antigravity.google.com) 并登录 → 点「查看更多」→ 分享 →「添加到主屏幕」，就能在手机上远程操控并回复所有 Antigravity 对话。步骤来自 Peter Yang 的提示。Yang 还写：虽然还没有官方移动应用，他觉得这种 remote control 比 Claude 的更好，因为所有线程默认都在。本批没有打开该站点做登录复核，也没有在真机上试添加主屏幕。

## 跨 Workspace 读文件：Turbo 下仍可能每个文件弹一次

宝玉建议：只在网上吐槽不一定会被看见，不如去给 [@shengzheyao](https://x.com/shengzheyao)（Shengzhe）留言。他自己最烦的问题是：跨 workspace 打开文件时，**每一个文件的读取都要授权**，而不是一次性授权。Shengzhe 同一天发帖说已经读完 500+ 条回复，并列出将交给团队的问题，其中包括 prompt cache 效率、延迟与流稳定性，Auto mode 可靠性与权限摩擦（Win10、Linux、out-of-workspace），长任务进度可见性，CLI / Desktop / remote / mobile 的统一会话，以及 Windows、skills、TUI 的小问题。他写会把完整拆解交给团队，DMs 开放。

有人（tison）以为 Agy Turbo 模式和 Full Access 一样、不存在授权问题，并说自己开 Turbo 后是 no project、没有 Workspace。宝玉补充：Antigravity App 跨 Workspace 读文件，**即使是 Turbo 模式，也会每一个文件都弹一次**；他能理解跨 workspace 要授权，但不能接受隔几秒一个新文件就点一次。

## 其他：AGY 对其他 Agent 开放（据说）

有人说 AGY 落后太多，已放弃，等开放给其他 Agent。宝玉回「据说下月初开放？」。这是询问口气的传闻，不是官方排期。


## 11-23 @dotey 早批补：仍未在 App Store 搜到官方手机客户端；跨 Workspace 授权不是因为没开 Turbo

- [@Waizedai](https://x.com/Waizedai/status/2124104626219942307) 前一日说 AGY 手机客户端早就有了，也可以用手机浏览器加到主屏幕。宝玉回「请问 AGY 的手机客户端在哪呢？我确实没搜到」，并附两张 Mac App Store 截图。[@dotey/2124334717587607964](https://x.com/dotey/status/2124334717587607964)（2026-11-22 10:50 北京时间）。本批已打开这两张图：分别搜索「antigravity」和「google antigravity」，筛选项在「iPhone 与 iPad App」。结果主要是第三方应用（如 Antigravity - Guide Code AI、Mobile IDE for Antigravity AI，以及名为 AntigravityConnect V2 Battery 的电池类应用等），「google antigravity」结果里出现的 Google AI Edge Gallery 也不是 Antigravity 官方客户端。截图本身不能证明商店里绝对没有官方 App，只说明他按这两个词在该分类下没有搜到看起来像官方产品的应用。
- [@hflihongwei](https://x.com/hflihongwei/status/2124470220534546618) 认为授权是因为没开 Turbo，并附截图。宝玉回：「开了的，是因为跨 workspace 读取文件。」[@dotey/2124547398609310127](https://x.com/dotey/status/2124547398609310127)（2026-11-23 00:55 北京时间）。这与前一日「Turbo 下仍可能每个文件弹一次」一致。
- 同线程里 [@Seedoee](https://x.com/Seedoee/status/2124353485797999095) 说定时器有时会一直转、卡住进程（很少触发，难以描述）。宝玉只问「有截图吗？」[@dotey/2124355209425993913](https://x.com/dotey/status/2124355209425993913)（12:12）。本批未见后续截图。
- 他转发并称赞 [@realWeZZard](https://x.com/realWeZZard/status/2122627855880430016) 的长文《9 招让你的 Antigravity CLI 不那么难用》，回「专业👍」。完整转述见 `wezzard-antigravity-cli-nine-tips.md`。
- Captured: 2026-11-23 08:30 北京时间 @dotey 早批
- Confidence: 手机客户端仍以他的搜索截图和口头询问为准，本批没有登录 App Store 或官方站点做穷尽检索。授权原因以宝玉自己的说明为准。

## 关键词

Antigravity, Gemini 4 Neon, Varun Mohan, prompt cache, quota reset, PWA, workspace permissions, Shengzhe
