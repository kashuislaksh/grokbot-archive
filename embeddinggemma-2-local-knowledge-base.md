# EmbeddingGemma 2：宝玉推荐用于本地知识库检索；DigUp 用它做本机文件语义搜索

- Source:
  - 宝玉引用帖 [dotey/2130185003959021891](https://x.com/dotey/status/2130185003959021891)（2026-12-08 14:17 北京时间，抓取时约 797 赞、1235 收藏）引用 [@liujiayi1111](https://x.com/liujiayi1111/status/2130134152955527248)（10:55）：有人想要纯本地、Mac 跑得动的知识库，输入关键词或几个字就能找出文档、网站链接、资料
  - 宝玉跟帖 [dotey/2130185239683293664](https://x.com/dotey/status/2130185239683293664)（14:18）引用 [@Gorden_Sun](https://x.com/Gorden_Sun/status/2130152677229384066)：Gorden_Sun 称 DigUp"是版本答案"，宝玉回"DigUp 这个项目可以作为一个参考，不过好久没更新了"
  - 读者反馈 [zhongwen_ai/2130448748316606748](https://x.com/zhongwen_ai/status/2130448748316606748)（2026-12-09 07:45）："我用你给的页面和自己的文件夹扔给codex，然后本地知识库就建好了。"宝玉回"牛逼👍" [dotey/2130448933956804694](https://x.com/dotey/status/2130448933956804694)（07:46）
- 官方博客（本批已读）：[EmbeddingGemma 2: an open, lightweight multimodal embedding model](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/)（页面日期 2026-10-06）
- 仓库（本批已读 README）：[ARahim3/DigUp](https://github.com/ARahim3/DigUp)
- Captured: 2026-12-09 08:30 北京时间 @dotey 早批
- Confidence: 模型参数、许可证、内存与上下文数字已与 Google 博客核对。"DigUp 好久没更新"是宝玉的说法，本批没有核对它最后一次发版的日期。

## 一句话

有人求推荐"纯本地、Mac 跑得动"的个人知识库检索，宝玉推荐 Google 的 **EmbeddingGemma 2**：速度快、支持多模态、资源消耗不大，普通 Mac 就能跑。有人用宝玉给的页面加上自己的文件夹交给 Codex，本地知识库就建好了。

## EmbeddingGemma 2（Google 博客，2026-10-06）

- 上一代 EmbeddingGemma 下载超过 2000 万次。EmbeddingGemma 2 从纯文本扩展到把**代码、图像、视频、音频**放进同一个向量空间；基于 Gemma 4 架构，**Apache 2.0** 许可证，**7.4 亿参数**。
- 模块化：纯文本只要 2.7 亿参数，可选视觉编码器（1.7 亿）和音频编码器（3 亿）做完整多模态。
- 存储：用 Matryoshka 表示学习，输出向量可从 768 维截到 512、256、128 维，本地向量库和内存最多省 6 倍。
- 端侧：量化后在 Pixel 11 Pro 上，纯文本权重活跃内存约 191MB，完整多模态约 567MB。
- 上下文 **8K token**（上一代的 4 倍），可处理约 5.5 分钟音频、29 张图片、58 帧视频或其交错组合。
- 代码检索：MTEB Code 从 68.76 提到 78.68（+9.92），博客称适合本地代码库索引、语义代码搜索和编程智能体检索。
- 可做的事举例：用一段语音备忘找特定视频片段，或用文字查询在几小时录音里搜索。

## DigUp（本机文件语义搜索）

- README 定位："Describe it. Dig it up."——用 EmbeddingGemma 2 按内容搜索电脑上的文件，免费开源，全部在本机运行。Mac 需 Apple Silicon + macOS 14 以上；Windows、Linux 为 beta。
- 例子：搜"zebra in a video"会打开视频里斑马出现的时刻；"where they talk about sleep"跳到播客那一分钟；"the clause about pets in the lease"显示 PDF 对应页；也能找到截图里的文字。支持 100 多种语言跨语言搜索；可开启代码搜索。发票号、错误码、名字等精确字符串也会按原文匹配。
- 隐私：只有首次下载模型（865 MB）和每天检查更新时联网，更新检查不发送文件信息，可关闭；无账号、无遥测。
- 快捷键：Mac ⇧⌘Space，Windows / Linux Ctrl+Shift+Space。

## 为何值得记

这是"本地优先知识库"的一条具体选型：用一个 7.4 亿参数、Apache 2.0、多模态的嵌入模型做检索底座，再交给 Codex 之类的 Agent 搭起来。读者已经照此把本地知识库建好，说明门槛不高。收藏数（约 1235）高于点赞数（约 797），说明很多人打算实际去用。

## 关键词

EmbeddingGemma 2, 本地知识库, 多模态嵌入, 端侧检索, DigUp, Codex, 宝玉
