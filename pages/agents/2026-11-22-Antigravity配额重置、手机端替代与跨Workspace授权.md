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
- 他转发并称赞 [@realWeZZard](https://x.com/realWeZZard/status/2122627855880430016) 的长文《9 招让你的 Antigravity CLI 不那么难用》，回「专业👍」。完整转述见 `2026-11-23-WeZZard-9招让Antigravity-CLI不那么难用.md`。
- Captured: 2026-11-23 08:30 北京时间 @dotey 早批
- Confidence: 手机客户端仍以他的搜索截图和口头询问为准，本批没有登录 App Store 或官方站点做穷尽检索。授权原因以宝玉自己的说明为准。

## 关键词

Antigravity, Gemini 4 Neon, Varun Mohan, prompt cache, quota reset, PWA, workspace permissions, Shengzhe


## 续：再次重置额度；Pro 可在 Antigravity 用 Carbon；Argon 独立额度并入统一桶（2026-11-24 早批）

- [@dotey/2124998487221694583](https://x.com/dotey/status/2124998487221694583)（2026-11-24 06:48 北京时间），引用 [@_mohansolo/2124960419429458207](https://x.com/_mohansolo/status/2124960419429458207)（Varun Mohan，2026-11-24 04:16 北京时间），并附两张截图
- 补充：[@dotey/2125001715346714894](https://x.com/dotey/status/2125001715346714894)（07:01），引用 [@_mohansolo/2124971131312734707](https://x.com/_mohansolo/status/2124971131312734707)
- 使用感受：[@dotey/2124909729667547197](https://x.com/dotey/status/2124909729667547197)（00:55）、[@dotey/2124911893814927660](https://x.com/dotey/status/2124911893814927660)（01:04），回复 [@arkuy99](https://x.com/arkuy99)
- Captured: 2026-11-24 08:30 北京时间 @dotey 早批
- Confidence: 额度重置、Pro 在 Antigravity 可用 Carbon、Hydrogen 对所有用户开放、取消 Pro 单独的 Argon 额度桶并入统一 Gemini 桶，均来自 Varun 原帖，宝玉为转述。Gemini 网页还不能用 Carbon，以宝玉截图和口头判断为准，本批未登录他的账户复核。模型体验是个人判断。

### Varun 宣布的产品变化

Varun 写：因为「upgrading models across tiers」，Antigravity 上所有人的 Gemini 额度都会重置。付费 Pro 现在可以使用 Carbon；Hydrogen「as promised」对所有用户开放；并说继续用 Neon 做 swarm。随后他补充：付费 Pro 用户将取消单独的 Argon 额度桶，这部分容量并入总的 Gemini 桶，因此也可以把额度更多地用在 Argon、Carbon，以及「最重要的」Neon 上。

宝玉转述为：Antigravity 又重置额度了；Gemini Pro 订阅从 Antigravity 可以使用 Carbon，但 Gemini 网页似乎还不行；所有 Gemini 模型额度已统一，不用 Argon 就可以把额度更多地用在 Carbon、Neon 等模型上。

### 本批已打开的两张截图

1. Antigravity 欢迎页（账号显示名 Junmin）。模型列表里可以看到 Gemini 4 Neon High（已勾选）、Carbon Medium（标 New）、Argon Medium（Leaving Soon）、Hydrogen Medium（New）、Orchestrator（Neon Extra…）、Gemini 3.8 Flash（Leaving Soon），以及 Claude Opus 5.5、Claude Sonnet 5.5、GPT-OSS 120B。Usage 面板里 Gemini Models 与 Claude and GPT models 的 Weekly / 5h limit 都显示 **100% left**，与「刚刚重置」一致。
2. Gemini 网页「Where should we start?」的模型菜单：Auto、Everyday help（4 Hydrogen）、Deeper analysis（4 Neon，已勾选）、Code & complex work（4 Carbon）带锁图标。这与「网页还不能用 Carbon」的判断一致。

这使 [2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md](2026-11-11-Google发布Gemini-4-CarbonAA综合榜第一，先给安全防御方.md) 里「Pro 和 Ultra 都能用 /swarm，只是 Pro 选不到 Carbon」这条 11 月中旬的观察，至少在 Antigravity 里已经过时；网页端是否随后放开，本批没有再核。

### 使用感受（个人判断）

[@arkuy99](https://x.com/arkuy99/status/2124829661356241321) 觉得 Neon「一般般，远不如 opus」，并猜测 Gemini 最近受关注主要是因为优惠价和赠送。宝玉回：「Neon 不如 Opus 5.5，但一般的任务用起来还不错。」对方又说 Carbon 还不错、继承了 Gemini 3.1 Pro 的「宏大架构观」，宝玉回：「Carbon 写作特别好。」

## 关键词（11-24 补）

Carbon, quota unification, Argon bucket, Hydrogen, Varun Mohan


## 续：感恩节再次重置额度；ACP 必须跑在瘦客户端编辑器里，否则仍可能被封（2026-11-27 早批）

- 额度重置：[@dotey/2125860969486139404](https://x.com/dotey/status/2125860969486139404)（2026-11-26 15:55 北京时间），引用 [@_mohansolo / Varun Mohan](https://x.com/_mohansolo/status/2125851902009311306)（15:19）
- ACP 限制：[@dotey/2125813462714778088](https://x.com/dotey/status/2125813462714778088) 转发 [@yetone](https://x.com/yetone/status/2125806965096095780)（均 2026-11-26 12:46 / 12:20 北京时间）。配图已打开：https://x.com/yetone/status/2125806965096095780/photo/1
- Captured: 2026-11-27 08:30 北京时间 @dotey 早批
- Confidence: 感恩节重置以 Varun 原帖为准，这是 11-24 那次之后的又一次，帖中没有写新的模型档位或额度桶变化。ACP 允许/不允许的范围来自 yetone 所附 Gemini 答问截图，检索词是「antigravity ACP tos」；这不是本批打开的官方条款页。截图最后一项被搜索框挡住，原文未完整露出，不补写未看见的句子。

### 感恩节重置

Varun 写：Resetting Gemini quota for all Antigravity users for Thanksgiving；感谢用户，并说增长很快，团队在努力保证体验。宝玉转述为「Antigravity 又重置了」。

### yetone 截图里的 ACP 使用范围（oauth-personal）

yetone 的判断是：对 Antigravity 来说，不是用了 ACP 就万事大吉，必须满足你是一个 thin-client editor，不然照样封。截图标题为 “Permitted vs. Prohibited Usage (oauth-personal)”，可见部分如下：

- Permitted：在受支持的瘦客户端编辑器里直接运行未修改的 agy acp（举例 Zed、JetBrains IDEs、Android Studio、Xcode），并由 Antigravity 管理凭证、系统提示和会话。
- Not Permitted (Outer Agent Harnesses)：把 agy acp 嵌进会修改系统指令、接管工具定义，或用 oauth-personal 自动交互的第三方 Agent 框架（举例 OpenCode）。
- Not Permitted (Credential Access & Quota Polling)：程序化读写本地 agy CLI 凭证……（此后文字被搜索框遮住，未完整可见）。

他引用的前帖猜测 T3 这类多 Agent 编排走 ACP，所以用 Gemini 订阅不容易被封；yetone 这条是在收窄那个判断。

## 关键词（11-27 补）

Thanksgiving quota reset, ACP, thin-client editor, oauth-personal, OpenCode, yetone


## 续：有人把 Neon「不好用」归到反重力桌面端的自动压缩，建议改用 AGY CLI（2026-11-28 早批）

- 宝玉转发：[@dotey/2126427302565204002](https://x.com/dotey/status/2126427302565204002)（2026-11-28 05:25 北京时间），原帖 [@ohayou792 / Unicorn](https://x.com/ohayou792/status/2126108085202948481)（2026-11-27 08:17 北京时间）。宝玉是原样转发，没有另加评论。
- 相关：CLI 权限与配置见 [2026-11-23-WeZZard-9招让Antigravity-CLI不那么难用.md](2026-11-23-WeZZard-9招让Antigravity-CLI不那么难用.md)；Neon 定位与官方 /swarm 叙述见 [2026-11-19-Google-DeepMind发布Gemini-4-Neon.md](2026-11-19-Google-DeepMind发布Gemini-4-Neon.md)
- Captured: 2026-11-28 08:30 北京时间 @dotey 早批
- Confidence: 桌面端自动压缩阈值过低、文件未写入却宣称已完成、以及内置 Orchestrator 挂起，都是 Unicorn 的使用观察，不是 Google 公告。环境变量 AGY_CLI_AUTO_COMPACT_OVERRIDE、把阈值拉到 90%–95%、以及 /swarm 的派活提示词，也是他的实操建议，本批没有对照官方文档或在本机 agy 里验证这些开关是否存在、默认值是多少。

### 原帖的判断和做法

Unicorn 写：有人觉得 Neon 不好用、幻觉太大，其实往往不是模型的问题，锅在反重力桌面端（他特别注明不包括 CLI）。桌面端现在的上下文自动压缩阈值设得极低，经常聊几轮就偷偷截断记忆；还经常一行命令都没跑、文件根本不存在，却硬说已经改完写入了。内置 Orchestrator 模式也有毛病，会挂在那里读半天文件却不动手。

他给出的彻底办法是弃用桌面端，全切到 AGY CLI。CLI 上可以用环境变量 AGY_CLI_AUTO_COMPACT_OVERRIDE 把自动压缩阈值拉到 90% 到 95%，并随时用 /context 盯着上下文。实操时不要开内置 Orchestrator，而是切到 /model gemini-4-neon-xhigh，再敲 /swarm 启动集群，让 Neon 只做项目总调度、自己不写代码，简单和中等任务派给 Gemini Hydrogen xhigh，复杂和高难度任务派给 Gemini Neon xhigh。他还写，这套跑通之后，也可以在 swarm 看板里把 Claude 和 Codex 混编进来，实时同步进度。

这与 WeZZard 那篇「上下文窗口写死、自动压缩质量差、这两项用户改不了」的叙述并不在同一层面：WeZZard 说的是窗口大小和压缩质量，这条说 CLI 至少能改自动压缩阈值。两者都还不是官方手册。

## 关键词（11-28 补）

AGY CLI, auto compact, AGY_CLI_AUTO_COMPACT_OVERRIDE, Orchestrator, /swarm, Neon, Hydrogen, Unicorn
