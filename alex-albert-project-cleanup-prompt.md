# Alex Albert：每次新模型发布，就用同一句提示词清理项目

- Source: [@dotey](https://x.com/dotey/status/2119894229581508868)（2026-11-10 04:45 北京时间）引用 Anthropic 研究员 [@alexalbert__](https://x.com/alexalbert__/status/2119884951550386671)（2026-11-10 04:08 北京时间）
- 相关：`vista8-ai-product-walkthrough-prompt.md`、`addy-osmani-software-factory-verification.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 提示词来自原帖原文；宝玉加了一句使用前提。效果是作者自述，未在本机复现。

## 一句话

每来一个新模型，Alex Albert 都会对所有项目跑同一句简单提示词，让它通读整个项目、找出损坏、不一致、低效或不再需要的东西：确信的就修，其余列出来等人审。宝玉转发时补了一句：这是清理和精简提示词的好机会，前提是你以后一直用新模型。

## 提示词（原文）

> Read this entire project and find everything that’s broken, inconsistent, inefficient, or no longer needed. Fix what you’re sure about and list the rest for me to review.

宝玉的中文转写：「阅读整个项目，找出所有损坏、不一致、低效或不再需要的东西。修复你确信的部分，并将其余部分列出供我审查。」

## 为何值得记

这是一条可直接复用的「换模型就做一次大扫除」提示词，和走查、验收是同一方向：人审的是模型不敢肯定的那部分，而不是自己先当测试套件。宝玉点出的前提也很实际——如果接下来仍会换回旧模型，为新模型删掉的补丁和提示词可能还得加回来。

## 关键词

Alex Albert, Anthropic, prompt, 项目清理, 新模型
