# Manus 做 PPT：HTML、PowerPoint、Image 三种模式，以及图片稿为什么难改

- Source: 宝玉线程从 [dotey/2127238226007970242](https://x.com/dotey/status/2127238226007970242)（2026-11-30 11:08 北京时间；引用 [daluoseo/2127227392334987407](https://x.com/daluoseo/status/2127227392334987407)「Manus现在做PPT怎么说呢，丑就一个字」）谈起，后续包括：
  - 推荐 10 月那条 Manus 画 PPT 提示词：[dotey/2127243780621479966](https://x.com/dotey/status/2127243780621479966)（11:30），引用旧帖 [dotey/2105775463624810788](https://x.com/dotey/status/2105775463624810788)（2026-10-02 05:42 北京时间）
  - 讨论图片稿改字的两种做法：[dotey/2127287253143634144](https://x.com/dotey/status/2127287253143634144)（14:22），引用 [WangYi1127/2127284706014011685](https://x.com/WangYi1127/status/2127284706014011685)
  - 更正三种模式都有了：[dotey/2127291312592544179](https://x.com/dotey/status/2127291312592544179)（14:39；配 Manus 2.0 界面截图），引用 [ameliax111/2127289814945067340](https://x.com/ameliax111/status/2127289814945067340)
  - 回复天猪 TZ「大佬的 Slides 严肃学习」：[dotey/2127288457936400845](https://x.com/dotey/status/2127288457936400845)，原帖 [atian25/2127287400540123554](https://x.com/atian25/status/2127287400540123554)
- 本批打开的官方文档：[Manus Slides](https://www.manus.im/docs/features/slides)、[Nano Banana Pro](https://manus.im/docs/integrations/nano-banana-pro)
- Captured: 2026-12-01 08:30 北京时间 @dotey 早批
- Confidence: 三种模式以宝玉截图和更正为准；截图里可见 PowerPoint / HTML / Image 三个选项，Image 写明 powered by GPT Image，当时勾选的是 HTML。官方功能页确认可导出可编辑的 .pptx、PDF 和 Web Slides，并可上传公司模板。WangYi 关于 Nano Banana Pro「页内点选文字、不必整页重画」以及「图生成模式导出仍是 PDF 或图片」的说法，来自他引用的官方说明，本批打开了相关文档页，但没有打开他点名的那两篇博客正文，故不把页内局部编辑当作已核功能细节。

## 一句话

宝玉先按「Manus 的 PPT 是用图片生成的」来解释好看但难改、容易审美疲劳；经 @ameliax111 提醒后更正：现在 HTML、PowerPoint、Image 三种模式都有。他仍然认为，若要漂亮又好改，主流应走 HTML Slides；原生 PPTX 在非标准模板上很难好看，因为训练语料远不如 HTML，Agent 往往判断不出生成结果好不好看。

## 三种模式（截图所见）

Manus 2.0 的幻灯片界面里，模板墙下方有模式选择：

- **PowerPoint**：Native PowerPoint file — better suited for work
- **HTML**：Build decks like web pages — fast and flexible（截图中为当前选中）
- **Image**：Boldly visual — best for high-impact decks, powered by GPT Image

官方 Slides 文档写，成品可导出 PowerPoint（.pptx，可在 PowerPoint 或 Google Slides 里编辑）、PDF、Web Slides 和讲者备注；也支持上传自己的 .pptx 模板。这与「只有出图、改一个字就要整页重画」不是同一条产品路径。

## 宝玉对三条路径的判断

- **图片生成**：好处是美观；缺点是依赖有限模板、看多了会审美疲劳，而且编辑不便——哪怕改一个字也要重新生成整张图。
- **HTML Slides**：他认为这是现在的主流。前沿模型对 HTML 生成训练得很好，网页 PPT 往往好看，风格不必绑死在模板上，编辑容易，还可以导出为各种可编辑格式。
- **原生 PPTX**：如果是标准化模板，做出来还凑合、中规中矩；想再漂亮一点就很难，因为 PPTX 不像 HTML 有足够的训练语料，Agent 生成时往往不知道结果好看还是难看，大多数时候就是难看。

关于「基于图片的幻灯片怎么改字」，他提了两种方案：一是先生成不带文字的背景，再用 HTML 叠字，改起来方便，但容易显得生硬；二是用小模型把文字图层从画面里分离，不改时仍是一张图，要改再把文字换成 HTML，但字体很难和原图一致，同样会生硬。他记得 Manus 走的是第二种。这是他的技术判断，不是官方架构说明。

WangYi 提醒：观感上的「全是图、不好改」，多半是还在用图生成模式；若要可交接的成品，应先指定原生 .pptx 或 HTML，不要默认所有 Manus PPT 都只能整页重画。他同时转述官方后来为 Nano Banana Pro 幻灯片增加过页内点选修改。本批未打开那两篇博客，只把这当作跟帖补充。

## 值得学习的提示词（10 月旧帖）

宝玉再次推荐自己 10 月测 Manus 时的做法：画图时不要用提示词去控样式，而是直接给包含颜色、字体、纸张肌理、留白规则等示范的参考图，内容提示词可以很简单，出图更稳。旧帖里还附了一段偏通用的英文版式要求（层次、对比度、不要把字挤到边缘等）。这是提示词技巧，不是三种模式的文档。

## 相关讨论

天猪 TZ（@atian25）说上个月用宝玉的 slide skill 做完后回不去 Keynote 了，随便一个 Agent 加 ds-4.1-flash 就够；以前还会纠结要不要 Slidev，现在发现 Markdown 也不是自己手写、都是让 AI 改，那就直接 HTML。他给了演示页 https://atian25.github.io/trae-campus-slide/ ，本批没有打开该页。宝玉回「大佬的 Slides 严肃学习」。

## 为何值得记

这是一次对「Manus 只能出图、不能改」印象的纠正，也把 HTML / 原生 PPTX / 图片生成各自的短板写清楚了。做幻灯片时先选对模式，比事后抱怨「改一个字要重画」更重要。可与 Open Artifact / baoyu-design 的 `claude-slides` 对照。

## 关键词

Manus, slides, PPTX, HTML slides, Nano Banana Pro, GPT Image
