# translate-book：多 Agent 并行整书与漫画翻译 Skill

- **Source**:
  - `@dotey` 推荐帖：[2138193486511780192](https://x.com/dotey/status/2138193486511780192)、补充帖 [2138198980123119719](https://x.com/dotey/status/2138198980123119719)
  - 作者 `@0xdeusyu` 原帖：[2085289408866161094](https://x.com/0xdeusyu/status/2085289408866161094)、漫画机制说明 [2138198606201131039](https://x.com/0xdeusyu/status/2138198606201131039)、路线图回复 [2138196492963963073](https://x.com/0xdeusyu/status/2138196492963963073)
  - 开源仓库：[deusyu/translate-book](https://github.com/deusyu/translate-book)（MIT 协议）
- **Captured**: 2026-12-31（北京时间）
- **Evidence**: `x-thread + repo-readme`

## 核心定位

`translate-book` 是开发者 `@0xdeusyu`（Rainman）开源的 **Agent Skill + CLI 工具集**，可直接安装在 Claude Code、Codex、Cursor、OpenClaw 或其他支持并行子 Agent 的编程 Agent 中（项目本身不直连模型 API，由宿主 Agent 调度模型完成翻译）。

```bash
npx skills add deusyu/translate-book
```

支持输入格式：EPUB、MOBI、AZW3、PDF、DOCX、TXT、Markdown 及漫画单图/图片目录/CBZ。输出支持**逐段对照的双语离线 HTML 网页**，以及直接打包导出为 **EPUB、Word（DOCX）或 PDF**。

## 整书并行翻译流水线

1. **拆块与规划**：通过 `convert.py` 将全书拆成几十到上百个小文本块（社区案例中 Shitao Wu 曾用 Codex 调度 207 块整书翻译），由 `run_state.py plan` 生成待翻任务队列。
2. **全书术语表与词频**：先抽样整理全书共享的术语表并统计词频，保证跨章节人名/专有名词一致（如《西游记》第 6 回与第 88 回统一译法）；修改术语表词条时，可先定位受影响的文本块再局部重翻。
3. **多子 Agent 并行分块翻译**：主 Agent 分批派出多个子 Agent 并行翻译，每个子 Agent 仅领取当前小块、相关术语词条以及前后衔接的邻近段落，降低上下文污染与漂移。
4. **独立落盘与断点续传**：每块译文单独保存为 `output_chunkNNNN.md` 与元数据 `output_chunkNNNN.meta.json`，每批完成后更新术语表与进度；中断后再次运行可复用已有有效译文。
5. **合并前逐块校验**：运行 `merge_and_build.py` 前由脚本逐块核对原稿与译稿是否一一对应，再导出双语 HTML 或电子书。此外支持对 EPUB/PDF/DOCX/Markdown 保留指定章节原文（如版权页、索引）。

## 漫画 / 图片内嵌文字的多模态翻译设计

`@0xdeusyu` 澄清漫画模式并非传统 OCR，也未使用生图模型重绘整张图片：

- **多模态全页理解**：派出多个子 Agent 并行读取漫画整页原图，结合人物表情、动作、分镜及前后页上下文进行翻译，并由大模型直接输出「原文 + 译文 + 文字坐标」。
- **Pillow 辅助 + HTML/CSS 原地覆盖**：Python 的 `Pillow` 仅用于辅助判断对话框气泡边界与可覆盖区域；最终生成离线 `book.html`，通过 HTML + CSS 将译文覆盖在原气泡位置，保留原作画风，阅读时点击气泡即可在译文与原文间切换。
- **取舍**：`@dotey` 认为生图模型重绘在视觉融合上可能更好但成本更高；作者偏爱保留原画并方便随时点看日文原句。

## 运行环境与局限

- **本地依赖**：Python 3.9+、Pandoc、Calibre（macOS / Linux 原生支持；Windows 需通过 WSL 运行）；漫画模式需 `Pillow` 且宿主子 Agent 支持读图。
- **复杂 PDF 处理**：扫描版 PDF 需先做 OCR；公式与表格密集的复杂 PDF 建议先用 **MinerU**、**Marker** 等版面解析工具转为 Markdown 再翻译。
- **后续路线图**：作者表示原生 macOS GUI 软件已基本完成，下一步计划开发原生 Windows 应用并探索手机端双语对照阅读。
- **社区延伸**：讨论中 `@RookieRicardoR` 也分享了早期类似的 `erduo-skills`（[github.com/rookie-ricardo/erduo-skills](https://github.com/rookie-ricardo/erduo-skills)）中的「翻译精修师」思路，并提出部分普通书籍已可直接交给前沿模型整段翻译。
