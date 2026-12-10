# Nano Banana 3：精准改图、拆图层、SVG，以及用生图模型做分割 / 深度 / 表面法线

- Source:
  - 宝玉长帖 [dotey/2130369392919900410](https://x.com/dotey/status/2130369392919900410)（2026-12-09 02:30 北京时间）引用 [@GeminiApp](https://x.com/GeminiApp/status/2130358851186958754)：发布要点与价格
  - 宝玉长帖 [dotey/2130438265517830420](https://x.com/dotey/status/2130438265517830420)（2026-12-09 07:03 北京时间）引用 [@songyoupeng](https://x.com/songyoupeng/status/2130352899301728466)：视觉感知能力，与 Meta SAM 系列对比
  - 宝玉引用帖 [dotey/2130457127546433845](https://x.com/dotey/status/2130457127546433845)（08:18）引用 [@_mohansolo](https://x.com/_mohansolo/status/2130349590910218556)：Antigravity 全套餐可用 Nano Banana 3
- 帖内链接（本批未打开）：[blog.google Gemini App](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/)、[blog.google 模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)、[DeepMind 模型页](https://deepmind.google/models/nano-banana/nano-banana-3/)、[API 价格](https://ai.google.dev/gemini-api/docs/pricing)、[AI Studio 视觉感知教程](https://aistudio.google.com/learn/visual-perception-with-nano-banana-3)、[提示模板与解码代码 Colab](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)、[Meta SAM 3 博客](https://ai.meta.com/blog/segment-anything-model-3/)、[SAM 3 论文](https://arxiv.org/abs/2511.16719)
- Captured: 2026-12-09 08:30 北京时间 @dotey 早批
- Confidence: 下文数字全部来自宝玉两篇长帖的转述；评测是 Google 自己做的，页面没写评委和打分方式。本批没有打开 Google 博客、模型页和价格页逐项核对。

## 一句话

Google 在 12 月 8 日（美西时间）发布图像模型 **Nano Banana 3**（API 模型名 `gemini-nano-banana-3`），主攻"只改图里的一个物体"：点选、圈选或文字描述就能单独改一个物体，其余部分不动；还能拆图层、直接出透明背景、输出文字可编辑的 SVG。API 价格与上一代 2.1 相同，新增 8K 输出。同日 Google 还展示了它的**视觉感知**能力：用约定颜色让生图模型"画"出分割、深度和表面法线图，在分割测试上全面领先 SAM 系列，代价是更慢、更贵。

## 改图能力（02:30 长帖）

- **单物体精准修改**：模型能认出画面里的每个物体，换颜色、挪位置、擦掉都只作用于那一个。此前常见问题是"改一处、乱一片"，比如只想换海报标题，背景和人物也跟着变。
- **拆图层**：一张图拆成背景、物体、文字几层，被挡住的部分自动补全，之后单独动某一层。API 文档写的是一次拆 3 到 6 层。
- **品牌控制**：颜色可以直接给十六进制色号，字体可以点名。
- **透明背景**：直接输出，做贴纸、图标、Logo 省掉抠图。Google 公布的分数里，透明背景从 2.1 的 0.429 涨到 0.930；拆图层是 2.1 没有的能力。
- **SVG**：API 和 Google 创作工具 Flow 可输出 SVG，里面的文字可继续改。

### Gemini App 里的用法

- 18 岁以上用户都能用，免费用户额度更少。App 同时换了新的做图界面：模板与风格库、填空式提示词。
- 一次最多出 4 张，Google AI Pro 和 Ultra 用户一次能出 10 张。
- 常用颜色、字体、参考图、画风可存成一个"风格"，提示词里写 @风格名 调用，也可分享给别人。
- App 最高出 2K，且只给 Pro 和 Ultra；"放大到 8K"是 API 能力。免费用户能出多大，官方没说。
- Pro、Ultra 和 AI Pro 教育版可在 Google Pics、Docs、Slides、Drive 里用；Adobe、Figma Weave、Comfy、虚幻引擎的集成陆续上线。

### API 价格（宝玉转述，与 2.1 相同）

| 分辨率 | 单张价格 |
| --- | --- |
| 1K | 约 $0.034 |
| 2K | 约 $0.05 |
| 4K | 约 $0.11 |
| 8K（新增） | 约 $0.34，批量模式半价 |

原生输出是 1K 和 2K，4K、8K 是放大出来的。没有免费层；AI Studio 里要用付费 API Key，或 Pro、Ultra 订阅。宝玉对比 OpenAI：GPT-Image 系列图像输出也是每百万 Token $30，但单张耗 Token 不同，单张价格没法直接比；OpenAI 文档的尺寸上限是长边 3840 像素（4K）。

### 与 GPT-Image-2.5 Sunburst 的对比（Google 自评）

- Nano Banana 3 领先：拆图层 1109 对 997；精准修改 0.824 对 0.794；人物一致性 1053 对 1016。
- OpenAI 领先：颜色控制 1146 对 1033；字体控制 1045 对 1034。
- 画风转换：Nano Banana 3（1040）不如上一代 2.1（1098）。
- 对比对象是 OpenAI 9 月发布的 GPT-Image-2.5；11 月 4 日发布、同样能输出 SVG 的 GPT-Image-2.6，以及字节 11 月的 Seedream 5.5 都不在其中。

## 视觉感知：分割、深度、表面法线（07:03 长帖）

背景：Meta 2023 年发布 SAM（点一下或画框就抠出物体轮廓），SAM 2 能在视频里跟踪同一物体，2025 年 11 月的 SAM 3 能用"雨伞"这样的短词圈出所有同类物体；一张图 100 多个物体时，SAM 3 在一块 H200 上 30 毫秒处理完，2026 年 3 月的 SAM 3.1 把视频处理速度又提高一倍。SAM 3 的短板是自己不带大模型，"顶层书架右数第二本书"这类长描述处理不了，也只管分割、不算远近和朝向。

Nano Banana 3 能做三件事：

1. **分割**：描出每个物体轮廓（"一键抠图"）。
2. **深度估计**：每一点离镜头多远（人像模式虚化）。
3. **表面法线**：每一处表面朝哪个方向（照片重新打光）。

Google 的测试全部是零样本：不针对任务专门训练，也不给示例。

### 怎么做到的

生图模型只会输出图片，所以分析结果也画成一张图：在提示里先约定颜色规则（例如"每颗玉米粒涂一种不同的纯色，其余涂黑"，或"朝左的面涂粉红、朝上的涂浅绿、正对镜头的涂浅蓝"），模型画出与原图逐像素对齐的 PNG，再用一小段程序按颜色规则换算回轮廓、距离或方向。必须用 PNG，因为不压缩颜色，换算才准。

### 规则可以用一句话改（SAM 做不到）

- 购物车：加一句"当最前面那辆购物车不存在"，模型会推算被挡住的另一辆购物车、水泥墩和路沿。
- 镜子：只算镜面玻璃这个平面，或算镜子里映出的房间。
- 旧照片：一张起皱的老照片，可只算照片里人物的立体形状、忽略皱褶，也可反过来只算相纸皱褶。
- 按常识排序：把 12 种交通工具按速度快慢涂上由暗到亮的灰色，从热气球、自行车排到战斗机、火箭。
- 也支持 SAM 擅长的方式：给几个方框和点的坐标圈出物体；把玉米棒上几百颗挤在一起的玉米粒一颗颗分开。

### 测试成绩（宝玉转述）

- 高精度抠图 DIS-VD：Nano Banana 3 88.7%，HQ-SAM 66.2%，6 项分割测试里差距最大。
- 需推理找目标的 ReasonSeg：81.9% 对 81.4%，对手是"Gemini 4 Hydrogen + SAM 3"组合，基本持平。
- 城市街景 Cityscapes：76.6% 对 73.0%，对手 ActiveSAM 是在 SAM 3 上改的。
- SA-Co/Gold（Meta 为 SAM 3 做的测试集）：57.6%，表里其他零样本模型最好 47.5%；这张表没列 SAM 3 自己的成绩。
- 表面法线 3 个测试有输有赢。深度估计 6 个测试都没有领先：判断"谁近谁远"准确率 95%–99%，接近专用模型；但直接算距离时，误差在 1.25 倍以内的像素只占 36%–66%，最好的专用模型是 75%–99%。

### 用途与限制

- 用途：照片重新打光（同时生成深度图和法线图，放一盏可拖动的灯）；游戏角色拆件（从设计图分出帽子、斗篷、腰带，交给美术或图转 3D 工具）；数据标注（先让它描轮廓）。
- Google 自列四条限制：偶尔不按约定颜色画或残留原图纹理；深度图还原成 3D 时边缘有飘空杂点；真实距离算不准；比专用小模型慢、单张成本高，不适合手机、摄像头实时处理。
- 需要实时视频或本机免费跑的场景，可免费下载的 SAM 3 仍是现成选择。调用时输出格式选 PNG，分辨率可选 1K 或 2K。

## 其他

- Antigravity：@_mohansolo 称 Nano Banana 3 已向 Antigravity 所有套餐推出，附彩蛋；宝玉转述"Antigravity 里面可以生成 Nano banana 3 图片"。

## 追加（2026-12-10 @dotey 批次）：用频谱图"编辑音频"，以及从参考图生成游戏精灵图

- Source: 宝玉转发 [@anion_ex](https://x.com/anion_ex/status/2130544415945216059)（转发于 2026-12-10 01:41 北京时间）；宝玉 [dotey/2130526870047490411](https://x.com/dotey/status/2130526870047490411)（2026-12-09 12:56 北京时间）引用 [@fofrAI](https://x.com/fofrAI/status/2130387363301879969)
- 演示来源与配图本批未打开细看。

**音频（频谱图当图片编辑）**：@anion_ex 给 Nano Banana 3 一张人声频谱图，用自然语言让它做三件事——去除录音白噪音、加入鸟鸣、删掉一个词并让前后自然衔接——"居然全部完成了，还完成得很好"。他强调没有额外训练、没有专用音频编辑模型。他的推论：如果声音的频谱图能编辑，那脑电图、地震波图、雷达信号图呢？"只要能画成图，以后就能直接用图像生成模型来理解和编辑了？"这是个人推测，没有给出还原成音频后的客观评测。宝玉只转发、未评论。

**游戏精灵图**：@fofrAI 展示用 Gemini 4 Neon + Nano Banana 3 从参考图片生成游戏精灵图，并公开了用来"做这个工具"的提示词要点：做一个简单快速的网页应用，展示 Nano Banana 3（`gemini-nano-banana-3`）原生 4 通道 RGBA 透明（`response_format.background: 'transparent'`，`mime_type: 'image/png'`）和多帧角色一致性；允许上传任意照片作为精灵基础；示例收进 Examples 抽屉而非主导航；可选视角（platformer、isometric、top-down）和动作（如 "jump"）；并行生成清晰透明的多帧精灵表；在干净的交互画布上测试；导出透明 PNG 精灵表 + JSON atlas。宝玉："这个小工具不错……最重要的是如何用提示词创作这样的工具。"

## 为何值得记

一是改图从"整图重绘"走向"单物体可控 + 分层 + 可编辑矢量"，对做品牌物料、设计稿的 Agent 工作流有直接意义；二是生图模型被当作通用视觉感知模型用，分割上压过 SAM 系列，但深度的绝对距离和实时性仍不如专用模型。两组评测都来自 Google 自评，且对比对象不含最新的 GPT-Image-2.6 和 Seedream 5.5。

## 关键词

Nano Banana 3, gemini-nano-banana-3, 精准改图, 拆图层, SVG, 透明背景, 视觉感知, 分割, 深度估计, 表面法线, SAM 3, 宝玉
