# Gemini Decisions API：不写回答只做判断，一次最多 1000 题，输出不收费

- Source: [@dotey 长帖](https://x.com/dotey/status/2120647659388031454)（2026-11-12 06:39 北京时间）引用 [@sundarpichai](https://x.com/sundarpichai/status/2120581155078729728)；跟帖再引 [@googledevs](https://x.com/googledevs/status/2120583940247552381)
- 官方博客：[Gemini Decisions API: Fast, calibrated multimodal decisions](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)（2026-11-11）
- 官方文档：[Decisions API](https://aistudio.google.com/docs/decisions-api)
- 对照：[OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions)
- Captured: 2026-11-12 08:30 SGT @dotey 早批
- Confidence: 题型、限流边界、定价、延迟和「不支持缓存 / Batch / YouTube」已与 Google 博客和文档核对。免费档次数、茶水间示例的具体置信度，以及 Google 对比表里 Jev / GPT-6 Luna 的逐项分数，来自宝玉转述，公开正文里没有找到同一张表的数字。OpenAI 一侧的 400 题上限、缓存和对话历史，已与 OpenAI 文档核对；10 月 6 日测试版、10 月 22 日正式开放这两个日期未在本批打开的文档页里核到。

## 一句话

Google 11 月 11 日在 Gemini API 上线 Decisions API，配套模型 **Gemini Decision 1**（`gemini-decision-1`，走 v1beta）。它不生成文字，只对封闭选项打分：一份多模态输入上最多挂 **1000** 道互不影响的题，直接返回答案和 0 到 1 的置信度。标价是输入每百万 Token **$0.10**，输出不收费。

## 它解决什么问题

做应用时很多调用其实只要一个判断：这条客服消息转给哪个组、这个问题交给便宜模型还是推理模型、这张图违不违规。以前只能让大模型写一段话再解析，又慢又容易解析失败，还要为输出 Token 付钱。官方把典型用途写成路由、选工具、安全检查和打分。

文档里只有三种题型：

- 是非题（`noul`）：返回「是」的概率；文档写明概率落在 0.01 到 0.99，不要把门槛设到 0.99 以上。
- 单选题（`choice`）：2 到 255 个选项，返回选中项和每个选项的概率。
- 打分题（`score`）：按你写的有序档位打分，返回加权连续分和各档概率。

每个答案带置信度，代码可以设门槛，比如高于 0.7 自动执行，低于就转人工。官方说这些概率是校准过的。宝玉转述博客例子：上传一张茶水间台面照片，同时问三个问题——「有没有洒了的液体」答 0.95，「怎么处理」选「用抹布擦」（置信度 0.98），「脏乱程度按 0 到 2 打分」给 1.19（置信度 0.77）。博客里确实有这组示例请求，但这三个具体数字只见于宝玉长帖。

## 速度、价格和限制

官方：一次请求的共享输入最多约 **256K** Token（文档写的上下文窗口是 **262,144**，含题目本身），文字、JSON、图片、音频、视频、PDF 可以混着放。输入只计一次费，每多一个问题只多算这道题自己的说明和选项。输入在 **1.6 万** Token 以内时，端到端延迟 **150–250 毫秒**（模型计算中位 50–100 毫秒），问 1 个和问 100 个耗时差不多。同一批评测下，比用 Gemini 3.5 Flash-Lite 生成答案便宜近 **5 倍**。Gemini Notebook 已经用它给每个提问挑模型，日常问题延迟最多降了 **40%**；Stitch Rapid、Google Labs 的 CC 选表情，以及 Search 里 MCP 工具的安全层，官方也写了在用。

能用：在 Google AI Studio 拿 API Key 即可，生态侧 OpenRouter、LangChain、Vercel、LiteLLM 等正在接入，Google Cloud 上的 Gemini 要稍后才支持。

不能做（文档 Limitations 已核对）：不支持上下文缓存和 Batch API，同一份大文档反复问每次都按全价算输入；不能直接传 YouTube 链接或 `gs://`；问题本身只能写文字；不能把对话历史、思维块或工具调用记录直接当输入块，多轮上下文要先序列化成文字。

宝玉还写了免费层每分钟 200 次、每天 1 万次，且免费层数据会被用来改进产品、付费层不会。这两点本批未在博客或文档正文里核到，以控制台和官方配额页为准。

## 跟 OpenAI 同名产品比

OpenAI 先做了同名的 Decisions API，用 **GPT-6 Luna**，同样是输入每百万 Token $0.10、输出不收费。官方文档已确认：一次最多 **400** 题（测试版曾是 200），收文字、图片和 JSON，支持 prompt cache 和对话历史（含工具调用记录）。宝玉补充：它不收音视频和 PDF；测试版 10 月 6 日、正式开放 10 月 22 日——后两个日期本批未核。

宝玉还写到创业公司 TypeSafe 的 Jev 1.14，在 OpenRouter 上每百万输入 Token $0.042，只收文字和图片。他转述 Google 博客对比表：Gemini Decision 1 在 9 项测试中 7 项第一（音频、视频两项只有它和 Flash-Lite 参测），校准误差 0.025，GPT-6 Luna 是 0.072；网页操作和「该不该调用工具」两项输给 Jev 1.14。7 项共同评测总花费，Jev $0.68，Gemini Decision 1 $0.88，GPT-6 Luna $0.93。这些数字公开正文里没有找到，且都是 Google 自己测的，当作转述，不要直接当第三方复现。

## 为何值得记

这是把「判断」从生成式调用里拆出来的专用接口，和路由、安全检查、要不要调用工具这类 Agent 控制面直接相关。看点是校准过的置信度能不能当真门槛，以及和 OpenAI 同名 API 在模态、缓存、题量上的取舍。

## 关键词

Gemini Decisions API, Gemini Decision 1, OpenAI Decisions API, GPT-6 Luna, 校准置信度, 宝玉
