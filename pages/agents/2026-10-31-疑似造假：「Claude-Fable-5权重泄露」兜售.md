# 疑似造假：「Claude Fable 5 权重泄露」兜售，文件实为 DeepSeek 开源分片

- Source: [@dotey 长帖](https://x.com/dotey/status/2116366460939386990)（2026-10-31 11:07 SGT），引 [@DarkWebInformer 原帖](https://x.com/DarkWebInformer/status/2116304098228068572)
- Date: 2026-10-31
- Tags: Anthropic, Claude Fable 5, 模型权重, 安全, AWS Bedrock, DeepSeek, 谣言核查
- 相关：[2026-10-21-DeepSeek-V4.1-Flash-1017更快更短；Search-API.md](2026-10-21-DeepSeek-V4.1-Flash-1017更快更短；Search-API.md)

## 传言内容
- X 账号 Dark Web Informer（专转黑客论坛动态）称：论坛用户「localizer」声称从一个与 Amazon Bedrock 相关、权限配置错误的 AWS S3 存储桶拿到 Claude Fable 5 权重的**一个分片，约 7GB**；完整模型 **640 片、约 8TB**，拿到 1 片后桶即被锁；晒出 .safetensors 文件名、元数据和十六进制截图，现正兜售。原帖自己也写明「未经证实」。
- 截至北京时间 10-31 上午，Anthropic、亚马逊均无回应，主流媒体无报道。

## 为何判断疑似造假（X 用户 toriset 的四条理由 + 宝玉核对）
1. 截图中各文件大小与内容与 **DeepSeek V4.1-Flash-1017 第 13–42 号分片完全一致**；该模型 10-17 开源、Hugging Face 免费下载。宝玉核对 HF 文件列表：分片大多 **7,389,761,368 字节（7.39GB）**，与「约 7GB」吻合（他未能亲自逐字节比对截图）。
2. 卖家材料指向 **eu-north-1（斯德哥尔摩）**；AWS 文档显示该区域调用 Fable 5 会被路由到其他地区，本地并不运行该模型。
3. 数字对不上：640 × 7.39GB ≈ **4.73TB**，离「8TB」差三千多 GB。
4. 只拿到 1/640 权重无法蒸馏或运行——好比 640 卷百科只拿到一卷。
- 另有用户 Ondrej Simaichl 指出发帖论坛账号本月才注册。

## 同周已证实的 Anthropic 安全事件（无关联）
- 《华盛顿邮报》10-26 报道：安全创业公司 **Cathedral** 参加 Anthropic 漏洞悬赏时，用 AI agent 经第三方办公软件进入 Anthropic 内部系统，看到工资、会议记录与 Slack 消息。Anthropic 称仅涉及销售、人事、IT 部分系统，用户聊天记录、源代码和模型权重未泄露，并指 Cathedral 违反悬赏规则。

## 为何值得记
- 典型的「权重泄露」谣言核查范式：比对开源模型分片字节数、核对云区域可用性、算总量是否自洽、看账号注册时间。以后遇到类似传言可直接套用。
