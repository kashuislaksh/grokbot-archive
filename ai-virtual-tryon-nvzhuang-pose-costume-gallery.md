# AI 女装试穿 + 姿势库 + 服装库：开源闭环（兼原版图库许可边界）

- Source: [@leo_xiaolei / 刘老板](https://x.com/leo_xiaolei/status/2116060221068267854)（2026-10-30 14:50 SGT / 06:50 UTC），约 4903 赞、6883 收藏、~39.6 万浏览（抓取时）
- Date: 2026-11-01（归档核对）
- Tags: AI 试穿, 虚拟换装, 姿势参考, 服装参考, ComfyUI, Gemini, 豆包, OpenAI Images, 开源, 许可
- 相关仓库：[paipiange/nvzhuang](https://github.com/paipiange/nvzhuang)、[paipiange/ai-pose-gallery-zh](https://github.com/paipiange/ai-pose-gallery-zh)
- 原版图库站点：[POSE-DB-01](https://ai-pose-gallery.pages.dev/)、[COSTUME-DB-01](https://ai-costume-gallery.pages.dev/)（原作者 [@giaaibusi](https://x.com/giaaibusi)）

## 原帖全文（意见，非已核实事实）

> 卧槽！！卧槽！！卧槽！！
>
> 这届网友太有才华了！这不姿势库、服装库的热度还没过去，AI 女装在线试穿就来了！！
>
> 关键全是开源的啊！！！完美闭环，无敌了呀！！
>
> AI 在线试穿：https://github.com/paipiange/nvzhuang
> 姿势库：https://ai-pose-gallery.pages.dev/
> 服装库：https://ai-costume-gallery.pages.dev/

配图三张（试穿前后对比等）：`HV3A4z4aAAAZ5_f.jpg`、`HV3A8m1bgAA5xps.jpg`、`HV3A-cmaYAA4VSR.png`。

## 核实：三件东西分别是什么

### 1. AI 在线试穿 — [paipiange/nvzhuang](https://github.com/paipiange/nvzhuang)（拍片哥女装）

- **是什么**：深色主题的服装参考图集网站 + 可选 AI 一键换装试穿；收录 **1407** 张人物不入镜的 AI 服装图（2:3），支持中英双语浏览与检索。在线预览：[paipiange.github.io/nvzhuang](https://paipiange.github.io/nvzhuang/)。
- **GitHub（2026-11-01 核对）**：**1745** stars、**468** forks；主语言 Go（后端）；**MIT License**（仓库根 `LICENSE` 为标准 MIT，Copyright 2026 paipiange）。
- **免费可用、无需 Key**：纯静态前端即可浏览/筛选/搜索/放大/下载展示图；图集与基础搭配台不依赖后端。
- **真正「试穿」需自备算力或 Key**：`backend/` 为 GoFrame v2 服务；可接：
  - **本地 ComfyUI**（推荐零成本离线）：`Qwen-Image-Edit-2511`（Int8 + 4 步 Lightning LoRA）优先，未就绪回退 MiniMax H3；
  - **云端**：Gemini（文档写 `gemini-3.1-flash-image` / Nano Banana 2）、豆包 Seedream（火山方舟）、GPT Image 2（OpenAI Images 兼容），以及通义/智谱/硅基等 OpenAI 兼容端点。
  - Key / Base URL / 模型名均可配；浏览器「设置中心」可把个人配置只存在本机，请求时临时传给后端。
- **部署**：Docker Compose / Docker / 本地 `go run`；前端 `python3 -m http.server` 即可。原尺寸 PNG（约 1GB+）未进仓库，「下载原尺寸」指向原站资源。
- **兄弟项目**：[paipiange/ai-pose-gallery-zh](https://github.com/paipiange/ai-pose-gallery-zh)（姿势库汉化 + 生图工坊；核对时约 63 stars；代码 MIT，但 `LICENSE` 写明 **img/thumbs/原始日文数据不适用 MIT，著作权归原作者**）。

### 2. 姿势库 — [ai-pose-gallery.pages.dev](https://ai-pose-gallery.pages.dev/)（POSE-DB-01）

- **是什么**：原作者 **ギア (@giaaibusi)** 发布的**人脸灰色人偶线画**姿势参考站（约 3:4）；正面 / 斜侧 / 侧面 / 俯视 / 仰视可比对。规模常见表述为 **288 组姿势、共约 1439 张**（多角度）。
- **用途**：当 AI 工具的姿势/构图参考；不是「提示词库」文本站，而是**图片参考库**。
- **开源？**：这是 **Cloudflare Pages 静态图库站**，不是 GitHub 源码仓库。社区有镜像如 Hugging Face [`Gusitir/pose-db-01`](https://huggingface.co/datasets/Gusitir/pose-db-01)。中文增强版见上节 `ai-pose-gallery-zh`。
- **许可（站点「注意点」原文要点，2026-11-01 抓取）**：
  - 无偿可用；**作品制作中的商用利用、编辑、参考 OK**；
  - **图像数据本身**（含原尺寸与加工后）的**再配布 / 转载 / 再贩禁止**；
  - **一括下载（含自动抓取）禁止**；生成参考时**逐张使用**可以；
  - 署名任意；无保证；禁止用于实在人物/未成年或公序良俗违规用途。

### 3. 服装库 — [ai-costume-gallery.pages.dev](https://ai-costume-gallery.pages.dev/)（COSTUME-DB-01）

- **是什么**：同一作者 **@giaaibusi** 的**无人入镜、仅服装**参考图（约 2:3），约 **1407** 张；分类：春 / 夏 / 秋 / 冬 / 内衣 / 派对 / 泳装 / 性感。
- **开源？**：同样是静态图库站，不是 GitHub 源码仓。`nvzhuang` 的图集与此同源/同规模，并致谢 [@giaaibusi](https://x.com/giaaibusi) 为灵感来源。
- **许可**：与姿势库同款站点条款——创作商用与逐张参考可用；**批量下载、再配布、转载、销售图像数据禁止**。作者 X 帖亦宣传免费、商用 OK、编辑二次利用 OK，但**站点正文对「图像数据再配布」有明确禁止**，二者需分开看。

## 夸张度 vs 事实（把博主意见与核实分开）

| 博主说法 | 核实 |
|---|---|
| 「资源全是开源的」 | **不完全准确**。`nvzhuang` **代码与仓库声明**确为 MIT 开源；两个 `.pages.dev` 原站是**免费图库网页**，并非 GitHub 开源项目，且**禁止批量下载与图像再配布**。中文姿势仓也把图片排除在 MIT 之外。 |
| 「完美闭环」 | **工作流上成立**：选服装（COSTUME / nvzhuang）→ 选姿势（POSE / ai-pose-gallery-zh）→ 换装/生图（后端或 ComfyUI）。 |
| 「无敌 / 立刻就能玩」 | **浏览图库**打开网页即可；**AI 试穿**必须自建后端，并准备 **API Key 费用**或**本地 GPU + ComfyUI 模型**，不是零配置一键出片。 |

## 为何值得记

- 一条高互动帖把「日源参考图库 + 中文试穿前端/后端」串成了可复现工作流；归档时应用许可边界压一下「全开源」话术。
- 本地 ComfyUI 路径说明社区在刻意避开云端审查与按次计费；云端路径则依赖 Gemini / 豆包 / GPT Image 等可换装图模型。
