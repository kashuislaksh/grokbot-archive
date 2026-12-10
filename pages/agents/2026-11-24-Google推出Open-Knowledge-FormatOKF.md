# Google 推出 Open Knowledge Format（OKF）：用 Markdown 知识包给人和不同 Agent 共用

- 来源：[@realchendahuang](https://x.com/realchendahuang/status/2124739653316345982)（陈大黄，2026-11-23 13:39 北京时间）。帖文可见部分在「它的原理就是普通的 Markdown」处被截断，全文在 X API 的 `note_tweet.text`（不是 X Article，故未另存 `transcripts/`）
- 热度（2026-11-24 03:56 北京时间读取）：4074 浏览、34 赞、67 收藏、10 转发、3 回复、0 引用
- 作者核对时约 1.54 万粉，蓝标认证。这是转述帖，不是官方公告
- 官方介绍：[How the Open Knowledge Format can improve data sharing](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing/)（2026-06-12，Sam McVeety、Amir Hormati，已打开）；v0.3：[Introducing OKF v0.3](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3)（2026-11-18，同上作者，已打开）
- 规范与仓库：[open-knowledge-format/open-knowledge-format](https://github.com/open-knowledge-format/open-knowledge-format)（当前规范 [SPEC.md](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) 为 v0.3；读取时 183 star、15 fork，最近推送 2026-11-19 01:00 北京时间）。Apache-2.0；`pyproject.toml` 声明 Copyright 2026 Google LLC；贡献需签 [Google CLA](https://cla.developers.google.com/)（该页未打开）
- 性质：陈大黄用客服退款、毛利等例子做了通俗转述，要点与官方材料一致，但把 YAML frontmatter 说成「开头加几行标签」，并把 attested computation 说成「绑上固定脚本、不让 AI 自己乱写 SQL」。下面以已打开的博客和规范为准，并标明简化处

## 核心观点

OKF 要解决的不是再做一个知识服务，而是给「业务知识」一个可移植的开放格式：退款政策、业务口径、表结构、指标定义这类规则，今天散落在目录、维基、聊天和少数资深同事脑子里，换一套 Agent 或搜索工具往往就要重新适配。OKF 把知识写成普通 Markdown 目录（bundle），人可以用编辑器直接读，编码 Agent、客服 Agent 和搜索索引也可以直接消费，不绑定某一家模型或框架。

陈大黄原帖全文如下：

> 谷歌开源了一个开放知识格式，叫 OKF。它是用来给 AI 整理和交换业务知识的。
>
> 写代码、做客服时，退款政策、业务口径这些规则都散落在文档和聊天记录里，OKF 把它们统一打包成标准文件，让人和不同的 AI 工具都能直接读懂。
>
> 它的原理就是普通的 Markdown 文件夹。每篇文档开头加几行标签，标清楚类型、来源、谁审过、什么时候过期；每个目录放一个 index.md 做索引，文档之间用链接串起来。
>
> AI 查资料时先看目录，需要哪块再一层层往下翻，不用一次把所有文档都塞进上下文。算毛利、退款率这类指标，还可以直接绑上固定脚本，不让 AI 自己乱写 SQL。
>
> 有了统一格式，团队写一份知识库，编码 Agent、客服 Agent 和搜索引擎都能直接用，换工具也不用重新适配。
>
> github：https://github.com/open-knowledge-format/open-knowledge-format

「谷歌开源」大体成立，但需要补一句：2026 年 6 月由 Google Cloud 以开放规范推出；2026 年 11 月 18 日发布 v0.3 时，官方把它从 Google Cloud Platform 的 GitHub 组织迁到独立组织 `open-knowledge-format`，自称 vendor-neutral。仓库仍带 Google 版权与 CLA。

## 格式长什么样

规范的最小形态就是一棵 Markdown 目录。每个「概念」（表、指标、手册、API、计算方法等）通常是一个文件，文件路径去掉 `.md` 就是概念 ID。文件开头是 YAML frontmatter，后面是自由正文。概念之间用普通 Markdown 链接相连，所以它既是目录树，也是图。

- 唯一必填字段是 `type`。其余如 `title`、`description`、`resource`、`tags`，以及来源、审核、新鲜度和计算方法，都是可选。没有 `type` 的 `.md`（如 `README.md`、`AGENTS.md`、`SKILL.md`）不是概念，消费者应跳过，因而知识包可以和普通文档共存。
- 陈大黄说的「类型、来源、谁审过、什么时候过期」，对应的是 frontmatter 里的 `type`、`sources`、`verified` / `generated`，以及 `stale_after`。`stale_after` 是绝对时间戳：`now >= stale_after` 即为过期，不是相对 TTL；规范写明不知道评审日期就不要编造这个字段。
- 每个目录可以放保留文件名 `index.md` 做目录，支持渐进展开（progressive disclosure）：人和 Agent 先看这一层有什么，再往下打开，不必一次把整个知识包塞进上下文。注意：子目录的 `index.md` 按规范没有 frontmatter；只有包根目录的 `index.md` 可以带 `okf_version`、`description`、`license` 等包级元数据，方便在许多知识包里先选对再深入。可选的 `log.md` 记变更历史。
- 信任分成 unverified、machine-confirmed、human-reviewed。v0.3 规定只有「当前」审核算数：内容在 `generated.at` 之后若被 Agent 改过，旧的人工签字只作历史，信任层级会降下来，直到人再审一次。只有 `human:` 演员能达到 human-reviewed，`team:` 不够。

## 指标为什么不能让模型自己写 SQL

规范把「这个数是什么意思」和「必须用哪套算法算出来」写成独立概念，类型为 `Attested Computation`。它带有被批准的计算、类型化参数，以及不含 LLM 的确定性 attester。消费者可以核对：Agent 跑的是批准过的计算，而不是它临时写的另一条查询。OKF 本身不负责执行，只记录计算和校验接口。

这就是帖子里「算毛利、退款率绑上固定脚本」的准确含义。仓库里的 `bundles/acme_retail/` 是手写示例，专门展示这种 attested computation；另外三个样例包（GA4、Stack Overflow、Bitcoin）则由参考 Agent 从 BigQuery 元数据生成。

## 官方时间线与仓库里还有什么

- 2026-06-12：v0.1，把当时流行的 LLM wiki / markdown + frontmatter 习惯收成可互操作的最小约定。同期发布参考实现：从 BigQuery 拉概念、再用 LLM 爬权威文档做富化的生产端 Agent，以及把知识包打成单文件交互图的静态 HTML 可视化器。介绍文还提到 Google Cloud Knowledge Catalog 已能摄入 OKF；本批未打开文中的「相关代码和示例」链接。
- 2026-07：v0.2 加入来源、信任、新鲜度、生命周期和 attestation 等信任信号（见 v0.3 博客转述；[v0.2 专文](https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals/) 本批未打开）。
- 2026-11-18：v0.3。补上更明确的符合性规则、随 Agent 改写更新的信任层级、包级元数据和许可证、`superseded_by` 退役/搬家指针、扩展键（`x-` 前缀不会与未来正式字段冲突），以及 1.0 之前的版本政策。同日迁到独立 GitHub 组织，并开始收「与 Avro / Protobuf / OpenAPI 等已有标准怎么并排用」的 use cases。仓库提供 `okf-generate`、`okf-consume` 两个 Agent Skill，README 写了 Claude Code、Codex、Antigravity 的插件安装方式。

当前仓库主要提交者是 `amirhormati`（官方博客署名为 Google Cloud / BigQuery Tech Lead Amir Hormati）和 `firat-elbey`（GitHub 简介自称 Google Cloud Product Leader）。参考 Agent 依赖 Google ADK 与 BigQuery，演示凭证走 Gemini / Vertex，但规范和 README 反复强调：格式本身不绑特定 Agent、云或模型，参考工具只是一种生产/消费方式。

## 启发

- 和本地归档、CLAUDE.md / AGENTS.md、技能文件是同一方向：把「给 Agent 的上下文」当成可版本管理的普通文件，而不是锁在某家目录产品里。OKF 多做的是互操作面和信任字段，让不同工具读同一份知识包。
- 「先看 index，再按需下钻」可直接对照我们写根目录笔记、不把整仓塞进上下文的做法；包根 `description` 也像给路由用的一句话摘要。
- 关键数字不要让模型现场写查询：把批准过的计算和校验脚本固化下来，比再写一条「请务必仔细」更有效。
- 人工审过的内容被 Agent 改过之后，信任层级应自动下降。这比只在文件里留一句「已审核」更接近真实状态。

## 相关笔记

- [2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md](2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md)（仓库里的 `okf-generate` / `okf-consume` 采用同一套 Agent Skills 格式）
