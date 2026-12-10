# OpenAI Images 2.6：快一半、GIF、API 可导出 SVG

- 官方：[Introducing Images 2.6](https://openai.com/index/introducing-images-2-6/)（2026-11-04）
- 中文长帖：[@dotey](https://x.com/dotey/status/2118127825186177270)（2026-11-05 07:46 北京时间 / 2026-11-04 23:46 UTC）
- 官方 X：[@OpenAIDevs](https://x.com/OpenAIDevs/status/2118124753340756055)
- 定价：[OpenAI API pricing · Image generation](https://developers.openai.com/api/docs/pricing#image-generation)
- 对比：Google Gemini API [pricing](https://ai.google.dev/gemini-api/docs/pricing)（Nano Banana 2.1）
- Decrypt：[ChatGPT GIF maker / Images 2.6](https://decrypt.co/382574/chatgpt-gif-maker-openai-unannounced-images-2-6-model)（ChatGPT GIF 分批开放，转 The Verge）
- Captured: 2026-11-05 09:00 SGT @dotey 批次

## 一句话
Images 2.6 全球上线 ChatGPT / Codex / API（所有订阅档）；出图约快 **50%**，支持 GIF，API 侧可导出 SVG；API 拆 Flare（速度/排版）与 Sunburst（细节+多轮改图一致性），并新增图片标注与独立于画质的 complexity（规划力度）参数。

## 规模与产品面
- 周生成约 **40 亿**张图（ChatGPT + Codex + API），日均 **>5 亿**。
- ChatGPT / Codex：全档位，桌面/手机/网页；公告未提额外加价。
- GIF：品牌吉祥物、商品循环动画、故事板试动作；Decrypt/Verge：ChatGPT GIF **分批**开放，可调速度、逐帧查看修改。
- SVG：官方写在开发者新功能里——设计可直接用于网站/App/印刷；宝玉指出公告**未明确** ChatGPT 客户端能否直接导出。

## API：Flare vs Sunburst
| | Flare | Sunburst |
|---|---|---|
| 侧重 | 速度；低画质最快约 **6 秒**；海报/商品图排版更好 | 中/高画质细节更多；多轮编辑人物/商品更不易走样 |
| 新控参 | image markup（圈改）；**complexity**（规划力度，与 quality 分离） | 同左 |

早期接入：Figma Weave、Picsart、OpenArt 等。

## 价格（宝玉核对定价页）
- Flare 与 Sunburst **同价**，且与 2.5 一致：生成图 **$30/MTok** image out；参考图输入 **$8/MTok**；文字输入 **$5/MTok**。
- 批量（半价）表里暂无 2.6。
- Google Nano Banana 2.1 生图亦约 **$30/MTok**；按谷歌页换算约 **$0.034 / 1K 图**。

## 为何值得记
图像模型从「能画」进入「可交付素材」：GIF + SVG + 可控改图，直接进网站/App/社媒工作流；价格持平 2.5 降低升级摩擦。

## 关键词
Images 2.6, Flare, Sunburst, GIF, SVG, GPT-Image, Codex, OpenAI API, Nano Banana
