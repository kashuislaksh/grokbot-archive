# Claude API 单次请求上限 32 MB → 128 MB（Messages / Token Counting）

- Source: [@dotey 解读](https://x.com/dotey/status/2115968852349567254)（2026-10-30 08:47 SGT），引 [@ClaudeDevs 官宣](https://x.com/ClaudeDevs/status/2115923971279614171)
- Date: 2026-10-30
- Tags: Anthropic, Claude API, computer use, PDF, limits

## 变化
- Anthropic 官方 Claude API 的 **Messages** 与 **Token Counting** 接口，单次请求体上限从 32 MB 提到 **128 MB**（约 4 倍）。只改开发者 API，Claude App 不在公告范围。
- 文档已直接写成 128 MB，无需申请/开启；未提价格变化，仍按实际 token 计费。

## 为什么需要
- 图片/PDF 的**字节体积与 token 用量不对等**：图片 base64 编码进请求，一张高清截图 1–2 MB，模型侧只算几千 token。
- computer use 每步一张截图，跑久了几十张就撞 32 MB，而上下文窗口才用掉一小部分；大 PDF 同理。现在一次请求能走得更远。

## 多图请求单图尺寸放宽
- 单请求 **>20 张图**时，每张长宽上限 2000 px → **3000 px**；≤20 张不受此条限制，单图最大仍 8000×8000。
- 官方文档：Claude 4.7 及之后模型最多看清长边 **2576 px**；旧 2000 px 限制用不满精度，3000 px 够用。

## 适用范围与其他上限（据宝玉转述文档）
| 渠道 / 接口 | 上限 |
| --- | --- |
| Anthropic Claude API（Messages、Token Counting） | 128 MB |
| Amazon Bedrock | 20 MB |
| Google Cloud（Google 托管 Claude） | 30 MB |
| Claude Platform on AWS、GCP 上 Anthropic 托管版、Microsoft Foundry | 32 MB |
| Message Batches | 256 MB |
| Files API | 500 MB |
| Sessions / Agents / Environments（托管智能体） | 32 MB |
- 超限返回 **413**。

## 为何值得记
- 做长 computer-use / 截图型 Agent、大 PDF 解析时，过去“上下文还够却 413”的坑在官方 API 上基本解除；走云平台（Bedrock 等）仍受旧限，选渠道时要注意。
