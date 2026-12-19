# Thinking Machines 发布 Inkling Interaction：边聊边并行执行任务的实时多模态 AI

- **Source**: [Introducing Inkling Interaction（官方博客）](https://thinkingmachines.ai/news/inkling-interaction/) · [Playground](https://playground.thinkingmachines.ai/) · [Artificial Analysis Speech-to-Speech](https://artificialanalysis.ai/speech-to-speech) · [@dotey 拆解帖](https://x.com/dotey/status/2133771907992277316)
- **Captured**: 2026-12-19（北京时间）
- **Evidence**: `fulltext-verified`（已验读 Thinking Machines 官方博客与 @dotey 拆解帖；相关前序背景见 [Inkling 2 笔记](2026-11-16-Thinking-Machines：Inkling-2-笔记.md)）

## 一句话结论

Mira Murati 创办的 Thinking Machines 于 2026-12-17 发布实时多模态交互模型 **Inkling Interaction**（属 Inkling 2 家族，总参约 410B / 激活约 11.6B），把「实时交互智能」与「并行后台分身任务」原生做进模型本身：聊天不冷场，边听边看的同时可分叉多路后台 Agent 查资料、画图、做网页/3D 并动态回插结果。

## 核心机制与竞品差异

1. **并行输出（Parallel Output）**：传统语音助手查资料时常冷场数秒；Inkling Interaction 在主对话流不停顿的前提下，分出多条并发后台流调用工具、查询或生成内容，哪路先完成就即时合并回主对话。
2. **交互智能（何时开口 / 何时闭嘴）**：持续感知语音、摄像头与屏幕。官方合作演示中，**Brilliant** 教学助手会在学生算错时主动插话纠错；**Abridge** 医疗助手在问诊全程保持安静记笔记，仅在医生点名时回答。
3. **与 OpenAI 竞品对比**：
   - 对比 **GPT-Live-1**：两者均支持快语音模型配合后台推理模型，Thinking Machines 强调 Inkling 能同时开多路长短不一的后台任务并互相协调。
   - 对比 **ChatGPT Mac 版 Skydive**：Skydive 主打直接接管桌面视频流并替用户点鼠标/打字（需 Pro/Business Premium）；Inkling 不操作本地桌面，专注看摄像头/共享屏幕并在自家网页里实时并行生成图表、PPT、表格、网页与 3D 模型，美国用户免费可试。

## 关键成绩与评测核对

- **Artificial Analysis 语音对话综合指数**：单模型 **86.9**，接后台 Inkling 2 推理模型 **87.4**。按 AA 榜单整体排第四，落后于前一日发布的 **Gemini Live Duplex 1（90.9）**、**Phonic 1.1（90.2）** 与 **Gemini Live 1（约 89.6）**，与 Gemini 4 Live / Meta Muse Realtime Voice（86.6）接近。
- **实时同传（最突出优势）**：外语实时翻英文平均延迟仅 **2.6 秒**（GPT-Live-1 为 3.5 秒，Gemini 4 Live / Grok Voice 3 等通用模型均 >26 秒）；翻译质量 **36.7 分**，略低于专用翻译模型 Gemini 4 Live Translate（38.8 分，延迟 2.8 秒）。
- **语音工具调用（τ-Voice 2.0）**：单模型 **78.9**，接后台模型 **88.4**（高于 GPT-Live-1 + Astra 的 80.4）。
- **开口速度（TTFA）**：官方图标称约 **0.55 秒**；AA 榜单当前实测单模型 **0.63 秒**、接后台 **0.79 秒**（Gemini 4 Live 为 0.41 秒）。

## 可用性、短板与核查提醒

- **试玩限制**：仅限美国 18+ 网页免费试玩，注册需验证付款卡（可能出现预授权）；每日上限 15 次会话、每次最长 6 分钟；生成的图表/网页/3D 仅限当次会话有效、**不可导出下载**；会话录制用于安全审查（官方称不用于训练）。Interaction API 仅对少数设计伙伴预览，公众需排队且尚未定价。
- **官方自列短板**：① 即使已听懂意图，仍常等用户说完才调工具；② 连续几十步环环相扣的复杂事务（如改额度+加收款人+转账+多笔申诉）单模型易乱，需后台模型兜底；③ 试玩版摄像头仅 **1 fps**，会漏掉手语与快速动作（API 支持更高帧率）；④ 看不清的文字有时会直接编造；⑤ 声音仅限固定音色，不可克隆真人。
- **证据提醒**：视频互动类评测暂无第三方复核，部分竞品分数为 Thinking Machines 自调 API 测得；Abridge 演示使用虚构病历，官方明确声明模型**不符合 HIPAA，不可用于真实医疗场景**。
