# Google AI Ultra 订阅接入 7 款第三方编程工具：单独一份月度额度，30 天试点到 2027-01-09

- Source: 宝玉长帖 [dotey/2130804882898837781](https://x.com/dotey/status/2130804882898837781)（2026-12-10 07:20 北京时间）引用 [Logan Kilpatrick @OfficialLoganK](https://x.com/OfficialLoganK/status/2130793015321215148)；宝玉转发 [@dingyi](https://x.com/dingyi/status/2130796267362197537)（06:58）
- 官方博客（本批已读）：[Try your Google AI Ultra plan in eligible coding agents](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)（Dec 09, 2026，Seth Odoom、Evan Otero / Google DeepMind）
- 用户指南（本批未打开）：[Google AI plan in other apps](https://aistudio.google.com/docs/google-ai-plan-in-other-apps)
- 相关旧卡：[2026-12-02-Google改写Antigravity条款：允许当子智能体调用.md](2026-12-02-Google改写Antigravity条款：允许当子智能体调用.md)（Antigravity 条款：禁止把 OAuth 凭据塞进第三方软件）
- Captured: 2026-12-10 08:30 北京时间 @dotey 批次
- Evidence: x-thread + 官方博客已核

## 一句话

Google 从 12 月 9 日开始一个 **30 天试点**（到 2027 年 1 月 9 日）：个人 **Google AI Ultra** 订阅用户可以在 **Amp、fx（Vercel）、Hermes Agent、omp、OpenClaw、OpenCode、Pi** 这 7 款第三方编程工具里，用订阅身份直接调 Gemini 4 系列模型，不用再填 API Key；Google 不额外收费，给的是一份与 Antigravity、Gemini App、AI Studio 额度**完全分开**的月度额度。这等于给今年 2 月被成批封停的"借 Antigravity 登录调 Gemini"开了一条官方正门。

## 怎么连

- 在工具的模型提供商设置里选「Google AI Ultra plan」→ 系统浏览器打开 Google 授权页 → 选订阅了 Ultra 的个人账号点「Connect」→ 回到工具选模型。
- 官方强调授权页上要显示**合作工具自己的名字**，不要出现 Antigravity。可随时在工具设置或 Google 账号里断开。
- 宝玉补充：授权每 7 天要重新连接一次；远程服务器或容器里要用，得在那台机器上走授权流程，拷贝凭据文件不管用（官方博客正文未写这两点，出自宝玉对用户指南的整理，本批未打开指南核对）。

## 谁能用

- 仅限个人 Google AI Ultra 订阅者，以及家庭套餐里**付钱的管理员**，账号须为个人 Google 账号（@gmail.com）。
- 试点期间不支持：被拉进来共享的家庭成员、Google AI Pro / Plus、Workspace、教育版、Google AI Ultra for Business。
- 宝玉补充的门槛：账号需通过 18 岁以上年龄验证；地区须同时支持 Ultra 和 Gemini API，中国大陆和香港不在名单里。价格据 9to5Google：Ultra 5x 每月 99.99 美元、Ultra 20x 每月 199.99 美元（本批未核价格页）。

## 额度

- 官方只说是一份"separate monthly allowance"，**没有公布数字**；Logan Kilpatrick 原帖称这是"a small monthly bucket for 3P harnesses"，并说重度日常编程仍以 Antigravity 为主（"The most Neon for your buck is still Antigravity"）。
- 7 款工具、4 个模型共用这一份；第三方额度用完不影响 Antigravity 等原有额度。
- 用完后：在工具里改填 Gemini API Key 按量付费，或领取 Ultra 自带的每月 API 赠金（宝玉写 Ultra 5x 每月 40 美元、Ultra 20x 每月 100 美元，领取需绑定 Google Cloud 结算账号；官方博客只说可以领取，没写金额）。
- 对照：ChatGPT 的"用 ChatGPT 登录"在第三方工具里扣的是你平时 Codex 的那份额度；Google 这次另给一份，但份额不明。

## 可用模型

- Gemini 4 Carbon：最强推理，适合长程项目、深度调试、复杂研究
- Gemini 4 Neon：深度推理 + 端到端快，覆盖软件工程、知识工作、科学
- Gemini 4 Hydrogen：快、省，适合日常交互式编程
- Gemini 3.5 Flash-Lite：低延迟、高吞吐，适合快速搜索和后台小任务

宝玉补充：Google 搜索联网、服务端深度研究、文件搜索、生图和语音合成不在授权范围内，调用会报错。

## 账号安全与数据条款

- 官方：只把 Ultra 套餐连到官方列出的合格工具、用它们内置的选项；**复用 Antigravity 登录或非官方插件**在第三方工具里用，仍违反 Antigravity 服务条款。
- 授权只给工具"仅推理"权限，外加姓名、邮箱、头像等基本资料；碰不到 Gmail、Drive、Google Chat、Gemini App 聊天记录、Cloud 账单和 API Key。
- 数据：宝玉整理称，通过 Ultra 订阅在第三方工具里发的请求按 **Gemini API 免费服务条款**处理，提示词、代码上下文、工具调用和回复"可能被记录，并用于改进和开发 Google 的产品和模型"，还可能有人工审核；公司代码建议改用付费 API Key。官方博客这部分只写了"工作或商业代码请连付费 API Key"。

## 为何值得记

这是 Google 对第三方 coding agent 生态的一次政策转向：从"封堵借 Antigravity 凭据"到"官方开放 Ultra 订阅登录"，与 OpenAI 的"用 ChatGPT 登录"形成对标，而 Anthropic 仍禁止第三方用订阅凭据。对用户的多 Agent 工作流，意味着可以在 OpenCode、OpenClaw 等工具里合规试用 Gemini 4，但试点期短、额度不明、数据按免费条款处理，是否长期可用要看 1 月 9 日后的反馈。

## 关键词

Google AI Ultra, Gemini 4, Neon, Carbon, Hydrogen, Flash-Lite, OpenCode, OpenClaw, Amp, Pi, Hermes Agent, 第三方编程工具, Antigravity 条款, 订阅登录, 宝玉
