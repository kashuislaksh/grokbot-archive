# Moeru AI 发布 Verre：把 Inkling 2 Mini 后训练成不说教的聊天模型

- Source: 宝玉长帖 [@dotey/2127141460021506415](https://x.com/dotey/status/2127141460021506415)（2026-11-29 04:43 北京时间），引用 [@moeru_ai/2126989758563782671](https://x.com/moeru_ai/status/2126989758563782671)（2026-11-29 18:40 北京时间）
- 已打开：发布博客 [Introducing Verre](https://blog.moeru.ai/introducing-verre/)（2026-11-29，署名 藍+85CD 与 Gemini 4 Neon）；模型页 [moeru-ai/Verre-26B-A3B-Preview-1129](https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129)；量化页 [moeru-ai/Verre-26B-A3B-Preview-1129-GGUF](https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-GGUF)；LoRA 页 [moeru-ai/Verre-26B-A3B-Preview-1129-LoRA](https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-LoRA)
- 底座既有笔记：[2026-11-22-Thinking-Machines发布Inkling-2-Mini.md](2026-11-22-Thinking-Machines发布Inkling-2-Mini.md)
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 体积、结构、采样参数和「只改注意力层」以本批打开的博客与 Hugging Face 页面为准。10 组对照例子是官方自选，没有跑分或第三方测评。宝玉关于显存的推算是估算，官方没有写 Verre 需要多少显存。本批没有下载或运行模型。

## 一句话

Moeru AI 在 2026-11-29 发布 Verre 系列的第一个预览模型 `Verre-26B-A3B-Preview-1129`：在 Thinking Machines 的 Inkling 2 Mini 上做后训练，目标是去掉说教、免责声明和客服式收尾，性格写进权重，官方建议不要加系统提示词。底座的 1M 上下文、视觉模块和工具调用都保留；推荐的 llama.cpp MXFP4 量化版 14GB。

## 模型是什么

Verre 在法语里是「玻璃」。博客写它要做的是一个能过日子的多语通用模型：清楚、活泼、温和、诚实，会推回错误前提，而不是点头附和。第一个预览基于 Inkling 2 Mini（总参数 26.4B，激活 3.4B；宝玉长帖写 264 亿 / 34 亿，是同一组数字）。合并方法跟随 `migtissera/Tess-4.5-26B-A3B` 的 BF16-Attention merge，官方称可直接替换 Inkling 2 Mini，并保留 20.2GB 体积、1M 上下文、视觉塔和 DSpark 推测解码。

LoRA 页写：适配器约 67MB（`adapter_model.safetensors`），rank / alpha 都是 32，目标模块是全部 24 层的 `q_proj.linear`、`k_proj.linear`、`v_proj.linear`、`o_proj.linear` 和 `gate_proj`；未被改动的包括 MoE 专家层、视觉塔、embeddings、1M RoPE 配置和 DSpark。这与宝玉「只调了注意力层，存放知识的专家层、视觉模块和 100 万 Token 上下文都没动」的概括一致。

## 下载与推荐参数

博客和模型页给出三种下载：

- 完整版（vLLM）20.2GB：`moeru-ai/Verre-26B-A3B-Preview-1129`
- llama.cpp GGUF：推荐 `MXFP4_MOE` 14GB；另有 `Q4_K_M` 17GB。看图再加约 613MB 的 `mmproj` BF16（另有约 610MB 的 F16）。可选 DSpark draft 约 386MB（Q8_0）。
- LoRA 适配器 67MB：`moeru-ai/Verre-26B-A3B-Preview-1129-LoRA`

官方建议不加系统提示词。采样：聊天 / 角色扮演 / 写作用温度 0.85，写代码或推理用 0.6–0.7；top-p 0.95；重复惩罚 1.05。`reasoning_effort`：日常聊天用 `minimal`（0.1）；编码和一般技术问答用 `low`（0.2）或 `medium`（0.7）；深度推理用 `high`（0.9）或 `max`（0.99），并把 `max_tokens` / `-n` 设到至少 16384，以免思维链被截断。博客示例都是无系统提示词、`reasoning_effort="minimal"`。

Thinking Machines 给底座的建议仍是 32GB 以上显存，或 32GB 内存以上的 Apple 芯片 Mac。Moeru AI 没单独写 Verre 的显存需求。宝玉按文件大小推算：14GB 量化版用 24GB 显卡跑官方示例里的 32K 上下文应该够用，开满 100 万 Token 需要的内存要多得多。这是估算，不是官方数字。

后训练有 AI 参与：博客署名是「藍+85CD」和 Gemini 4 Neon，致谢写 Gemini 4 Neon 参与了后训练流程设计、数据整理和发布。底座 Inkling 2 Mini 是 Apache 2.0。

## 局限

这是预览版。博客给了 10 组与底座的多语对照（中英日等日常聊天、角色扮演、写作），都是官方自选，没有跑分，也没有第三方测评。底座发布前做过安全对齐；宝玉指出，Verre 去掉免责声明后安全表现有没有变化，Moeru AI 没公布评估。官方说写代码和推理也能用，并给了推荐参数，但没给效果数据。想接进 Project AIRI 或当陪聊 / 角色扮演 / 写作模型，可以按官方说明试；不要把它当成已经评测过的编码模型。

## 关键词

Verre, Moeru AI, Inkling 2 Mini, post-training, LoRA, MXFP4, llama.cpp, 不说教

