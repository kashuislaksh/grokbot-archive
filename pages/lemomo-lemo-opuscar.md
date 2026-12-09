# Lemomo：Lemo-opuscar——99 种用代码做片的风格工具箱

- Source: [@dotey](https://x.com/dotey/status/2126052962690539919) 转发并回复「很酷」[@dotey/2126053024435224699](https://x.com/dotey/status/2126053024435224699)（均 2026-11-27 04:38 北京时间）；原帖 [@lemomo_ai / Lemomo](https://x.com/lemomo_ai/status/2125907421805609084)（2026-11-26 19:00 北京时间）
- 仓库：[lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) · 中文 README 已打开：https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/main/README.zh-CN.md
- 画廊（本批未打开）：https://lemomo-ai.github.io/lemo-opuscar/zh/
- 相关：`lemomo-fable52-blender-cycles-video.md`（同一作者更早的单片复盘，不是这个工具箱）
- Captured: 2026-11-27 08:30 北京时间 @dotey 早批
- Confidence: 星标数以作者自述和 README「两万颗星」更新为准；本批打开的 GitHub 仓库页 star 计数抓取不可靠，不以页面数字为准。作者说「今天正好是项目发布整 2 周」，按原话记录，本批没有去核对他所说的发布日与仓库创建日是否同一天。感谢视频（约 56 秒）本批未审看。2.1 版本、用 Opus 5.6 重做旧风格、更好适配 Gemini，以及 lemo-studio 的 MCP app 仍未发布，都是作者的计划，不是已经完成的功能。

## 一句话

这是一套给编程 Agent 用的「风格 + 代码做片」工具箱：库里有 99 种现成风格，也可以改成自己的风格；片子由 Agent 写代码导演、绘制、配乐和混音，不用视频生成模型。作者在转发当日称已突破 20K star。

## 作者原帖里的进展

- 自称突破 20K star，当天是项目发布整两周；【99 个风格】加上【改变风格】的玩法，让这个库既可玩也实用，不但提供风格参考，也有制作视频的工具。
- 配了 20K 星的感谢视频；未来会继续更新，2.1 版本正在计划中。
- 打算用刚到的 Opus 5.6 重做一部分旧风格，理由是有些早期风格已经审美疲劳，或当时没有精细雕刻。也会加入更多与 3D 有关的内容。
- 发现 Gemini 等模型能力提升后，一些风格更好做了，未来会考虑对 Gemini 做更好的优化和适配；也提到社区反馈里，部分风格用 Codex 和 DeepSeek 效果还可以。
- lemo-studio 的 MCP app 因为功能局限（只能适配 lemo-opuscar）一直没有发。Claude 更新了 Skills over MCP 之后，他在思考怎样做才更方便实用，因为开箱即用的同类产品已经很多。

## 本批打开的 README 要点

- 定位：99 种影片风格，挑一个风格、带上故事，Agent 用代码把整支片做出来。演示片写明由 Claude Opus 5.5 用代码完成，不用视频模型。
- 明确写：这一版经 Claude Fable 5.2 审计和改进；插件为 Claude 专用，Fable / Opus / Sonnet 都能用，推理强度建议 `high`（在 Claude Code 里 `/effort high`）。其他模型适配度不高，请谨慎使用。
- 11-26 更新与作者帖一致：两万颗星的感谢片叫《两万块骨牌》，一颗星一块骨牌，用 Python 驱动 Blender 做成。
- 推荐安装：

```sh
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

其他 Agent 可以把 `plugin/skills/lemo-opuscar/` 复制到各自的 skills 目录。第一次使用会把指南、工具和风格提示词下载到 `~/lemo-opuscar`；每支片子的工程放在发起时所在的文件夹。
- Agent 开工前读三份指南：`DIRECTOR.md`（怎么导）、`TECHNIQUE.md`（怎么做）、以及该风格的 `STYLE.md`。画面用 Canvas / WebGL 逐帧渲染，配乐用免费采样库，配音用 TTS。
- README 提醒：一支片子大约要做 30–60 分钟，token 用量不小；需要 Node 20+、ffmpeg 7+ 和 Python 3.11+（或 uv）。有三个风格的人物要用生图工具，需用户自己提供。
- 「改成你自己的风格」是 10-22 起的玩法：可改库里的风格，或从空白做，固化后存在 `~/lemo-my-styles/`，更新和卸载不会删。

## 关键词

Lemo-opuscar, Lemomo, 99 styles, Claude Code, Fable 5.2, Opus 5.5, Gemini, Skills over MCP, Blender
