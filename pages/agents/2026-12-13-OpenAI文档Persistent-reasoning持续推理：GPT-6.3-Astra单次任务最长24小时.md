# OpenAI 文档：Persistent reasoning（持续推理）——GPT-6.3 Astra 单次任务最长 24 小时，含截止时间管理

- Source: [Persistent reasoning | OpenAI API](https://developers.openai.com/api/docs/guides/persistent-reasoning)（官方 API 文档；页面未标注发布时间）
- Captured: 2026-12-13 05:04 北京时间（用户手动归档；同一链接重复粘贴，只处理一次）
- Evidence: fulltext-verified（已读页面全文，全文见 [clippings/2026-12-13-OpenAI-Persistent-reasoning持续推理文档.article.md](../../clippings/2026-12-13-OpenAI-Persistent-reasoning持续推理文档.article.md)）
- 状态：Responses API 中的**测试版**，文档写明 API 可能变动

## 核心观点

Persistent reasoning（持续模式）让 GPT-6.3 Astra 在单个任务上工作的时间比平时更长，即使推理强度已设为 `max` 也是如此。它允许模型质疑自己的假设，并用每次尝试学到的东西改进下一次；Astra 最长可工作 24 小时，适合代码迁移、游戏开发等复杂任务，或监控长时间运行的作业。它与固定的 reasoning effort 是二选一：高推理强度是让模型在一次解题中多花推理 token，持续推理则是让模型在截止时间前跨多次尝试自行安排时间（例如反复修 bug 并验证修复）。

## 怎么开启

- 创建 response 时设 `reasoning.experimental.persistent.deadline` 为 `"24h"`，这是目前唯一支持的值。
- 同时加入托管的 `clock` 工具（`{"type": "clock"}`），并且**不要**设置 reasoning effort。
- 示例请求使用 `model: "gpt-6.3-astra"`、`background: true`，任务是给 12 支球队排 11 周赛程。
- 适用场景：模型能自行评估进展的任务，例如打磨设计、解决排程冲突、逐条约束测试方案。

## 与 reasoning effort 的区别和成本

- 同一请求里不能同时使用固定推理强度和持续推理。
- 后台模式下请求可能先排队，排队时间**计入**截止时间。
- 持续推理可能增加 token 用量和成本。官方建议大规模使用前，先比较两种设置的输出质量和 token 用量。

## 运行中途引导（steer）

- 通过 WebSocket 使用 Responses API 时，可用 Mid-turn steering 在模型追求目标的过程中追加要求（事件 `response.steer`，带 `previous_response_id`）。示例是追加约束「任何球队不得连续三场客场」。
- 中途送达的引导消息**不会延长**截止时间。若引导消息在模型完成当前轮次后才到达，这次更新会开启新一轮，并获得新的 24 小时窗口。
- API 排队接收更新时返回 `response.steer.accepted`；继续监听下一个 `response.created`，其中给出新的 response ID。

## 读取时间相关条目

- `reasoning_deadline`：绝对 UTC 截止时间，附 `reason`。
- `current_time_reminder`：当前时间。
- 模型查看托管时钟时返回 `clock_call` 和 `clock_call_output`（同一 `call_id`），客户端不需要为时钟回传工具结果。
- 文档示例：12 月 7 日 14:00 UTC 开始，截止 12 月 8 日 14:00 UTC；14:20 查时钟时还剩 23 小时 40 分钟。

## 跨请求保留截止时间

- 每次续接都要重复原来的 `reasoning` 设置和 `tools`（包括 `clock`）。
- 三种接入方式：
  - 存储式：用 `previous_response_id` 指向上一条 response 的 id，只发新输入，并重复仍需要的顶层 `instructions`。
  - 无状态 HTTP：`store: false`，从第一次请求起在 `include` 中加入 `reasoning.encrypted_content`；等每条 response 结束（后台模式也一样），把 `response.output` 的每个条目按顺序追加到之前的输入后面，再追加新输入。要保留时间条目、加密推理、assistant 的 `phase` 值以及工具调用和结果。
  - WebSocket：`store: false` 时，在当前连接上仍可用该流最新的 ID；历史重放要求与无状态 HTTP 相同。重连或遇到 `previous_response_not_found` 时，去掉 `previous_response_id` 并重放历史。
- 需要认证的远程 MCP 服务器：每次新的 Responses 请求都要在 MCP 工具的 `authorization` 字段带上当前 access token（包括用 `previous_response_id` 的请求），API 不保存这个字段；推理截止时间不会延长 token 有效期。
- 崩溃恢复：函数改动外部系统后崩溃，改动可能已生效但应用没保存结果。执行前先把操作和 `call_id` 持久化记录，完成后持久化保存结果；恢复时用同一 `call_id` 把保存的结果作为 `function_call_output` 复用；若函数可能成功但没有保存结果，先到外部系统确认再重试，避免重放历史时重复已完成的外部改动。

### 截止时间何时变化

| 事件 | 截止时间 | reason |
| --- | --- | --- |
| 开启持续推理 | 开始 24 小时窗口 | `activated` |
| 模型给出最终回答后，用户开始新一轮 | 重新给 24 小时 | `turn_start` |
| 用 `configuration_update` 显式再次设置持续推理 | 重新给 24 小时 | `updated` |
| 模型工作期间返回工具结果或追加指令 | 保持当前截止时间 | 无新条目 |
| 上下文压缩后模型继续 | 保持当前截止时间 | `activated` |

- 每个 response 都检查 `output` 里的 `reasoning_deadline`；没有新条目则沿用之前的截止时间。
- 压缩后 API 可能再次返回 `activated`，但 `deadline` 不变，模型不会多得 24 小时。
- 想在当前轮次结束前续 24 小时：在工具结果之后往 `input` 追加 `{"type": "configuration_update", "reasoning": {"experimental": {"persistent": {"deadline": "24h"}}}}`，并保留原有工具（含 `clock`）。

## 截止时间过期后

- 等待工具的时间计入截止时间；已在进行的步骤可以在截止后完成。若时间在模型开始下一步之前用完，response 的 `status` 为 `incomplete`，`incomplete_details.reason` 为 `reasoning_deadline_exceeded`；流式时监听 `response.incomplete`。
- 若模型在第 23 小时调用你应用里的工具，而你在第 25 小时才返回结果，API 返回 HTTP 400。此时在请求顶层再次设 `"24h"` **不会**续期；要继续未完成的轮次，需在同一个 `input` 数组里先放工具结果、再放 `configuration_update` 条目。
- 客户端和代理可能更早超时，长请求建议用后台模式轮询结果。

## 限制

- 不支持 Conversations API、Responses API 的 `truncation` 参数，以及 Responses API 的 multi-agent。

## 对用户的启发

- 这是 GPT-6.3 Astra「持续模式」的 API 侧用法说明，可与库内发布笔记对照。做长时间代理任务时，关键是把 24 小时截止时间当作状态来管理：续接时重复 reasoning 设置和 clock 工具，并区分哪些事件会续期（新一轮、`configuration_update`）、哪些不会（工具结果、中途引导、压缩）。
- 自己的工具若可能执行很久或跨过截止时间，要按「工具结果 + configuration_update」的方式续期，否则会遇到 400。
- 外部有副作用的工具调用应先记录 `call_id` 和结果，便于崩溃后幂等恢复。
- 成本方面，官方没有给出数字，只提示 token 用量可能上升，需要和 reasoning effort 对照实测。

## 相关笔记

- [pages/agents/2026-12-12-OpenAI发布GPT-6.3-Astra：订阅用量三倍、原生音视频与持续模式.md](2026-12-12-OpenAI发布GPT-6.3-Astra：订阅用量三倍、原生音视频与持续模式.md)（持续模式的发布介绍与 Codex 侧入口）
