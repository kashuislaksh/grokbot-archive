# Google 发布音乐模型 Lyria 4：先列歌曲大纲、可分段分轨修改，API 每次 0.1 美元

- Source:
  - 宝玉 [dotey/2132966147548983793](https://x.com/dotey/status/2132966147548983793)（2026-12-16 06:28 北京时间），中文长帖，引用 [@GoogleDeepMind 发布帖](https://x.com/GoogleDeepMind/status/2132898781733761348)
  - 官方博客 [Lyria 4: Evolving music generation into co-production](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)（2026-12-15）
- Captured: 2026-12-16 08:37 北京时间 @dotey 批次
- Evidence: fulltext-verified（官方博客正文已读；API 价格页未打开，价格以宝玉帖为准）

## 是什么

Google DeepMind 2026-12-15 发布音乐模型 Lyria 4，定位是「录音棚里的合作者」。与上一代相比，最大变化是生成后能改：只重写某一段、只换某件乐器，或整首换曲风，同时保留旋律和人声。

## 能力

- **先列大纲**：生成音频前先做带时间戳的歌曲大纲，标出前奏、铺垫、主歌、副歌、桥段、尾奏各段，以及每段的 BPM、乐器、风格和歌词。歌曲长度 45 秒到 5 分钟。分析音频时也能拆出各段的时间戳、乐器、过渡、速度、风格和歌词。
- **分段与分轨编辑**：可以选一段时间窗口重写歌词或调整器乐段落，其余不动；可以抽取、替换或重新编配乐器层，或保留人声只换伴奏；可以把整首换成另一种风格，例如从 Island Pop 变成 R&B、从原声民谣变成电子舞曲。
- **从自己的录音开始**：上传一段鼓点、吉他 loop、合成器或人声，围绕它逐层叠加或编出整首歌；可以把哼唱旋律变成乐器，或用 5 到 20 秒的风格片段作为锚点。
- **歌词翻译**：可在英语、西班牙语、法语、意大利语、葡萄牙语和日语之间翻译，保持音色、旋律和节奏。宝玉指出列表里没有中文。
- 输出 48kHz 音频。
- 与上一代的差别（宝玉整理）：Lyria 3.5 最长约 3 分钟，只能一次生成、不能接着改，但能看图配乐，Lyria 4 不行。

## 在哪用、价格

- Google Flow Music：当天可用，能上传录音、分段分轨编辑、导出到 DAW。
- Gemini API、Google AI Studio（Music Playground）：可生成和编辑，目前只支持上传纯器乐；Gemini for business 通过 API 私下预览。
- Gemini App：当天起面向符合条件的 Google AI Ultra 订阅用户早期预览，编辑功能和更大范围开放要等之后几个月。
- YouTube Dream Track：Shorts 开始推送，Studio 随后。
- 价格（宝玉整理，本批未打开价格页）：Flow Music 免费版每天送积分，付费版 8 美元/月起；Gemini API 没有免费层，每次请求 0.1 美元，与歌长无关，每改一次也算一次，Lyria 3.5 为每首 0.08 美元。API 检测到唱歌、说话或哼唱会拒绝，官方说是为了防止模仿真人嗓音。

## 版权与竞品（宝玉整理）

- Google 说训练素材来自 YouTube 和 Google 依据服务条款、合作协议和法律有权使用的内容，未列明细。提示词中的歌手名只作为风格参考，API 会拦截提到某些歌手或歌曲的请求，生成结果会与已有作品比对过滤。
- 每首歌带 SynthID 水印，可在 Gemini App 或 SynthID 检测网站检查。
- 只改一段、改歌词、用录音当素材，Suno 9 月发布的 v6 已能做，但只给付费用户（Pro 10 美元/月，每月最多下载 20 首）。Google 这次没有公布音质评测分数；Artificial Analysis 人声歌曲盲听榜上 Lyria 4 尚未上榜，Lyria 3.5 排第 7。
- 同一天 Google 关停实时音乐接口 Lyria RealTime；需要实时伴奏可看 12 月 8 日开源的 Magenta RealTime 3。
