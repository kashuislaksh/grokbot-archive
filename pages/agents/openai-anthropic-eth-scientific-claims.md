# OpenAI 三项科学主张（ETH / 杨–米尔斯存在 / Kakeya 全维）+ 同日 Anthropic Claude ETH 论文

- Source: [@dotey](https://x.com/dotey)
  - OpenAI 三项成果解读 ([status/2114867168072315221](https://x.com/dotey/status/2114867168072315221))，引用 [@gdb](https://x.com/gdb/status/2114837059462627533)
  - 同日 Anthropic GitHub ETH 论文署名 Claude ([status/2114952872458633296](https://x.com/dotey/status/2114952872458633296))，引用 [@__alpoge__](https://x.com/__alpoge__/status/2114930095009968506)
- OpenAI: [Working with academic communities to build scientific understanding](https://openai.com/index/building-scientific-understanding-with-academic-communities/)（2026-10-26）；Lean/论文 [github.com/openai/math](https://github.com/openai/math)
- Anthropic formal-math ETH 路径（据引用帖）: [github.com/anthropics/formal-math](https://github.com/anthropics/formal-math)（`.../eth`）
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-26～27（帖；内容日按新加坡多为 10-27）
- Confidence: **未经验证 / 未同行评审**；外部专家组核查进行中；以下据 @dotey 转述与 OpenAI 官方博文

## 一句话

OpenAI 称内部模型在 CS/物理/数学各交出一项重大结果（推翻 ETH、杨–米尔斯存在证明的一半、Kakeya 推到所有维），并请外部专家牵头理解与发布；同日 Anthropic 放出署名 Claude 的 ETH 相关论文，称核心算法 10/16 由研究版 Claude 以约 1400 万输出 Token、无人类输入找到——OpenAI 也称己方模型同日找到证明。**均未经验证，不可当定论。**

## OpenAI 三项主张（据官方与 @dotey）

### 计算机：指数时间假设（ETH）为假

- ETH（Impagliazzo & Paturi 等，约 1999）：布尔可满足一类问题没有「本质上更快」的算法，耗时呈指数翻倍式增长；数百篇论文依赖它做条件硬度。
- OpenAI 称给出新算法：仍慢，但增长慢于 ETH 断言 → 足以推翻 ETH；**不是**证明 P=NP；变成实用提速还需大量研究。
- 称已用 Lean 形式化；自然语言证明与 Lean 已放 GitHub；核查小组由 **Impagliazzo、Paturi、Ryan Williams（MIT）** 牵头。
- 官方：AI 于 **2026-10-16** 找到自然语言反证，**10-17** Lean 形式化完成。

### 物理：QCD / 杨–米尔斯存在（千禧年难题的「存在」一半）

- 称给出含规范场与费米子的四维相互作用 QFT（含 QCD、以及含标准模型规范场与费米子的最简大统一完备化）的数学严格存在证明；子问题含 **纯杨–米尔斯存在**（Clay 千禧年「量子杨–米尔斯」的一部分）。
- **未声称**完成「质量间隙」那一半。
- 材料暂不公开，由 **David Gross** 等专家组自行撰写；联系邮箱 YANGMILLS4D@gmail.com。
- 时间线（官方）：杨–米尔斯存在自然语言约 9/9，QCD 约 9/18；杨–米尔斯存在 Lean 约 **10/16**。

### 数学：local smoothing → Kakeya / Stein restriction 全维

- 模型证明各维 local smoothing conjecture，从而推出各维 Kakeya 与 Stein restriction；基于新的辅助 PDE。
- AI 输出约 **10/18**，次日 Lean；按专家建议直接公开自然语言与 Lean（同 10/6 发布策略）。

### 为何换发布方式

- 背景：9 月纳维–斯托克斯争议、10/6 大批量 AI 论文后撤回若干篇。
- 本次：外部 shepherd、不签 NDA、OpenAI **不要学术署名**、专家无偿独立；三种披露策略（数学直接放 AI 输出；CS 协作且立即公开 AI+Lean；物理由专家组决定材料何时公开）。

## 追加：同日 Anthropic「署名 Claude」的 ETH 论文

- @dotey：OpenAI 宣布推翻 ETH 的同一天，Anthropic 在 GitHub 放出得出同样结论的论文，署名作者只有 **Claude**。
- 论文称核心算法 **10 月 16 日**由内部研究版 Claude 找到，约 **1400 万**输出 Token，**没有人类输入**；OpenAI 亦称己方模型同日找到证明。
- 强调：两边说法撞车在日期上；**外部独立核查与同行评审均未完成**，归档仅记录公开主张。

## 本地归档备注

- 关键词：OpenAI, ETH, Exponential Time Hypothesis, Yang-Mills, QCD, Kakeya, Lean, Impagliazzo, Paturi, Ryan Williams, David Gross, Anthropic, Claude, formal-math, 未验证
- 务必跟进外部专家组结论与 GitHub 勘误；勿把「宣布」写成「已证」
