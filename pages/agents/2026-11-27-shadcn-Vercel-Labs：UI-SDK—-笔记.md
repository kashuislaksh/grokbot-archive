# shadcn / Vercel Labs：UI SDK——把 UI 拆成 Agent 可用的行为原语

- Source: [@dotey](https://x.com/dotey/status/2126070816534151538)（2026-11-27 05:49 北京时间）引用 [@shadcn](https://x.com/shadcn/status/2126032449582813307)（2026-11-27 03:16 北京时间）
- 跟帖：配音制作说明 [@dotey/2126071164044792271](https://x.com/dotey/status/2126071164044792271)（05:50）
- 文档：[ui-sdk.dev](https://ui-sdk.dev/) · [Get Started](https://ui-sdk.dev/docs)
- 仓库：[vercel-labs/ui](https://github.com/vercel-labs/ui)
- Captured: 2026-11-27 08:30 北京时间 @dotey 早批
- Confidence: 产品定位、框架支持和安装命令以本批打开的官网与入门文档为准。宝玉对「行为原语」的概括与官网一致。shadcn 原视频（约 232 秒）和宝玉配音版（约 257 秒）本批未审看。GitHub 仓库页几乎没有抓到 README 正文，star 计数也不可靠，不以仓库页为准。官方介绍文的发布日期（2026-11-12）和 beta 说明来自文档用语及此前能检索到的 changelog 摘录，本批打开的 GitHub blob 页没有取到正文，故不把 changelog 原文当作已核。

## 一句话

UI SDK 把弹层、选择、焦点移动等交互拆成可组合的 behavior，让 Agent 按需组装组件，并在 React / Vue / Svelte / Solid / Web Components 上复用；官网还声称 Agent 可以直接读写这些控件，不必靠截图。

## 宝玉怎么说

他引用 shadcn 原作者的介绍视频，认为这是目前把 UI SDK 讲得最清楚的一条，但原视频没有配音，「看着有点累」，于是自己加了配音。要点是：UI SDK 把 UI 组件拆成 Agent 能用的行为原语，例如打开弹出层、方向键移动焦点，好处是组件无关，可以让 Agent 直接组合应用到不同框架。原帖把框架写成「React、Vue、Svelte、Solit」；官网上写的是 Solid，这里按官网记录，不改正文笔误。他建议看视频和文档，并提醒视频里的「我们」是指 shadcn/ui 团队。

跟帖说，这条配音视频是用 Antigravity + Gemini TTS + Open Artifact Motion 做的。这与 `2026-10-29-baoyu-design-v2本地跑Claude-Design-Slides.md` 里「Motion 不能调本机 TTS/STT，但可以用 Gemini TTS 配音」的说明一致，是一条已经落地的制作路径。

## 官网与文档里已核对的要点

- 定位：A library of behaviors for agents to build and drive the next generation of user interfaces.
- 思路：与其把整个 Select 交给 Agent，不如交给构成 Select 的零件，例如 `createPopup`、`createSelection`、`createTypeahead`，这样也能组装出 autocomplete、combobox，或尚未想过的新组件。
- 官网列出的 behavior 例子包括 `createRovingFocus`、`createTypeahead`、`createPopup`、`createSelection`、`createReorder`、`createResize`、`createViewport`、`createVirtualizer`，并写已做了 50+ 种。
- 现成组件库由同一套 behavior 构成，可在 React、Vue、Svelte、Solid 和 Web Components 使用。
- 使用方式偏向「问你的 Agent」。入门文档给出的 skill 安装是：`npx skills@latest add vercel-labs/ui --skill ui-sdk`。React 需 19+，安装 `@ui-sdk/react` 和 `@ui-sdk/core`；文档还要求把说明写入 AGENTS.md，并阅读 `node_modules/@ui-sdk/react/docs/llms.txt`。
- 官网另写：Agent 读页面并直接操作控件、不用截图，速度「more than twice as fast」，成本「less than half」。这是官网自己的表述，本批没有独立复核。
- 文档与介绍材料均把 UI SDK 写成 beta，框架、API 和文档在正式发布前可能变化。这不是 shadcn/ui 的新默认 base；shadcn 这条视频是在解释 shadcn/ui、Base UI，以及他们为什么要做 UI SDK。本批没有把它当成「已经成为 shadcn/ui 的一种 base」。

## 关键词

UI SDK, shadcn, Vercel Labs, behaviors, Agent UI, React, Vue, Svelte, Solid, Web Components, Open Artifact Motion
