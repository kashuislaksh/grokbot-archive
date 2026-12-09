# 智谱 GLM-5.4 向 Coding Plan 订阅开放：看图，每周额度比 5.3 多 50%

- Source: [@dotey 长帖](https://x.com/dotey/status/2124726140023537849)（2026-11-23 12:46 北京时间），引用 [@ZixuanLi_/2124719275864670681](https://x.com/ZixuanLi_/status/2124719275864670681)（2026-11-23 12:18 北京时间）
- 官方文档（本批已打开）：[GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4)；Coding Plan 概述见 [docs.z.ai/devpack/overview](https://docs.z.ai/devpack/overview)
- 宝玉注明：Zixuan Li 的 X 简介写着 [Z.ai](https://chat.z.ai/) 负责人（Lead）
- Captured: 2026-11-24 08:30 北京时间 @dotey 早批
- Confidence: 「向所有 GLM Coding Plan 用户开放」「有每周额度的用户，GLM-5.4 可用量是 GLM-5.3 的 1.5 倍」已与 Zixuan Li 原帖和官方文档核对。文档里的架构宣传（Loop Transformer、对标 2T–3T 参数量级、「Generalized Coding」等）是官方主张，本批未做评测。Model API「安全评估完成后提供」以文档为准，本批未登录控制台核验开放范围。

## 一句话

智谱新模型 GLM-5.4 已对所有 GLM Coding Plan 订阅用户开放：官方强调新增视觉能力、编程能力提升；对按周计额度的用户，用 GLM-5.4 的可用量是上一代 GLM-5.3 的 **1.5 倍**（多 50%）。

## 官方与原帖对齐的要点

- Zixuan Li 原帖：GLM-5.4 is now available to all GLM Coding Plan users；新增 vision，并称 all-round coding performance 更强；weekly quota 用户相对 GLM-5.3 多 50%。
- 官方文档同一表述：Coding Plan 用户可用；「For users on weekly quota plans, the available quota for GLM-5.4 is increased to 1.5× that of GLM-5.3。」并写 Model API 将在安全评估完成后提供。
- 文档还写：输入可以是 Video / Image / Text / File，输出为文本；上下文长度 **1M**，最大输出 **128K**。所有 Coding Plan 档位都支持 GLM-5.4、GLM-5.3 和 GLM-5.3-Flash，并支持 Vision Understanding、Web Search / Web Reader 等 MCP 工具（具体扣费规则见官方 FAQ，本批未逐项核算）。
- 文档把 GLM-5.4 称为基于 Loop Transformer 的旗舰模型，并宣传「智力水平可与 2T–3T 参数模型相比」「Generalized Coding」（用代码生成和编辑视频、做游戏、三维和机械设计等）。这些是产品页主张，不是本批测出来的结果。

## 关键词

GLM-5.4, Z.ai, 智谱, GLM Coding Plan, vision, weekly quota

## 相关（2026-11-29 @dotey 早批）

关于官方文档里写的 Loop Transformer，David Louapre 的科普把 GLM-5.4「把已预训练的 GLM-5 基座改成 28 层跑两遍」和 Inkling 2 Mini 的从训练中引入循环做了对照，见 [looped-transformers-louapre-inkling-glm.md](looped-transformers-louapre-inkling-glm.md)。

