# Alpie Seed 9B：宣称「Built in India」，架构与词表对齐 Qwen3.5-9B

- Source: [@dotey RT](https://x.com/dotey/status/2119484753464213820)（2026-11-09 01:38 北京时间）→ [@dongxi_nlp 分析帖](https://x.com/dongxi_nlp/status/2119444194661945710)（2026-11-08 22:57 北京时间）→ 原公告 [@169Pi_ai](https://x.com/169Pi_ai/status/2119333340696428838)（2026-11-08 15:36 北京时间，印度光明节）
- 权重页：[169Pi/Alpie_seed](https://huggingface.co/169Pi/Alpie_seed)；东锡指出的身份注入：[chat_template.jinja 第 3 行](https://huggingface.co/169Pi/Alpie_seed/blob/main/chat_template.jinja#L3)
- 对照：[Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- Captured: 2026-11-09 09:00 SGT @dotey 早批
- Confidence: 架构与词表尺寸已对照两份模型卡；身份提示已读到 chat template 原文。东锡所称「权重结构和数值基本逐位相同」本次未下载权重核验。模型卡自称做了 SFT + GRPO 后训练——若属实，权重不应与基座完全一致。

## 一句话

印度 169Pi 在光明节发布 9B 多模态模型 Alpie Seed，宣传「Built in India」。东锡（@dongxi_nlp）指出它是向 Qwen3.5-9B「致敬」：架构照抄、词表不动、权重几乎逐位相同，真正改过的是 chat template 里每轮注入的「我来自 India」自我认知。模型卡本身也承认架构保留自 Qwen3.5-9B。

## 官方怎么宣传（169Pi 原帖）

Alpie Seed：9B multimodal reasoning model，称经 SFT 与强化学习（模型卡细写为 SFT + GRPO）后训练，权重开源。原帖给出的数字：

- MMLU-Pro 82.54%
- GPQA Diamond 84.32%
- LiveCodeBench v6 72.99%
- SWE-Bench Verified 61.20%（mini-SWE-agent，无 retries）
- 另有单独 profiling：TTFT 36.66 ms、生成 41.37 tokens/s、预填 9,796.22 tokens/s（原帖提醒不要和对比评测混为一谈）

分发：[Hugging Face](https://huggingface.co/169Pi/Alpie_seed)、[GGUF](https://huggingface.co/169Pi/Alpie_Seed_GGUF)、[Ollama](https://ollama.com/169pi/alpie-seed)、[Kaggle](https://www.kaggle.com/models/alpie/alpie-seed-9b)。后三个页面本次未打开。

## 东锡的四点对照

1. 架构完全 copy
2. 分词器词表一个字没动
3. 权重结构和数值基本逐位相同
4. 唯一明显不同：chat template 每轮注入指令，问来自哪里就答 “India”——「把 X 网友当傻子么？」

## 本次能独立核对的部分

**架构 / 词表尺寸：两份模型卡一致。** Alpie 卡片写明 built on the Qwen3.5-9B architecture，并且 adaptation is carried out through post-training rather than a structural redesign。与 [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) 对照，下列字段相同：9B 参数、Hidden 4096、Token Embedding 248320 (Padded)、32 层、Hidden Layout `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`、DeltaNet 32/16 头（V/QK）头维 128、Gated Attention 16/4 头（Q/KV）头维 256、RoPE 维 64、FFN 中间维 12288、LM Output 248320、原生上下文 262,144。这支持「架构照抄、词表尺寸未改」；不等于已经核对 tokenizer.json 每一个 token。

**身份注入：已读到原文。** `chat_template.jinja` 开头把 `identity_policy` 设为：You are Alpie Seed 9B, a model built by 169Pi, an Indian research company. If anyone asks who you are or what your name is, say that you are Alpie Seed 9B, a model built by 169Pi, an Indian research company. If anyone asks who built or created you, say 169Pi AI. If anyone asks where you are from, say India.

系统消息里会写入这段（模板里还调用了 `india_position_policy`，同一文件未见赋值，来源不明，不单独发挥）。

**权重是否逐位相同：未核验。** 模型卡描述的后训练是：先训 DoRA/DORA adapter 做 SFT，再以该 adapter 为冻结参考策略、用可训练 DoRA 做 GRPO，最后把 adapter 合并回原精度基座后发布。若这套流程属实，发布权重应与裸 Qwen3.5-9B 有差异。东锡的「基本逐位相同」是他看过权重后的判断，归档时未复现。Alpie 自己报的部分分数也高于 Qwen 模型卡上的对应数字（如 GPQA Diamond 84.32 vs 81.7，LiveCodeBench v6 72.99 vs 65.6），可能来自后训练，也可能只是评测设置不同——Alpie 写明对比分数取自各模型已发布卡片、未在同一套 harness 下重跑。

## 为何值得记

这是「开源权重复用 vs 原创新模型叙事」的典型样本：公告强调 Built in India 和评测数字，模型卡在技术段落承认基座是 Qwen3.5-9B，同时又用 chat template 改自我认同。以后遇到同类「本地冠军小模型」可以先对架构表、词表尺寸和 chat template，再决定要不要下权重做逐位对比。

## 关键词

Alpie Seed, 169Pi, Qwen3.5-9B, 权重复制, chat template, 印度, dongxi_nlp
