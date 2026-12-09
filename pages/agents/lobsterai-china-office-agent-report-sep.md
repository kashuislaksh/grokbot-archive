# 中国办公 Agent：缓存价比命中率更影响账单（LobsterAI 9 月报）

- Source: [@dotey](https://x.com/dotey) ([status/2112194237211029946](https://x.com/dotey/status/2112194237211029946)) 转述；原报告 [@LobsterAIYoudao](https://x.com/LobsterAIYoudao) ([status/2111985683707645963](https://x.com/LobsterAIYoudao/status/2111985683707645963)), 2026-10-19
- Scope: 网易 LobsterAI 自身平台用户，不代表全行业；从本期起月更
- Captured for: local Workbuddy / Loci archive

## 一句话

Agent 任务越来越长时，模型「缓存命中后打几折」往往比「命中率高一两个点」更能决定账单；同活最省与最贵可差七倍多。

## 可复用判断（给本地 Agent / 选型）

1. **先比缓存价，再比命中率**。报告里各模型命中率多在九成上下，但「实际费用/原价」：DeepSeek V4.1 Flash 约 4.6%，Qwen 3.8 约 18–19%，GLM 5.3 Flash 约 35%。差在命中后按原价的几成收费（DeepSeek 约 2%，Qwen 约 12.5%，GLM Flash 约 28.8%）。
2. **长任务会放大重复读上下文的成本**。9 月单次任务均耗约 20.2 万 Token（3 月约 6.3 万，约 3.2 倍）；Agent 每步重读任务与前文，缓存折扣直接吃进循环。
3. **底座常见是 DeepSeek Flash 系**。普通用户约 73.6% 只用一个模型；重度用户人均约 2.4 个。常见搭配以 DeepSeek Flash 打底，再挂 GLM Flash 或 DeepSeek Pro。
4. **用途结构**：泛编程/IT 约 40%，设计创作约 17% 在升温。假期里表格/翻译类上班活退潮，编程与个人事务略升。
5. **入口**：聊天派活里微信约 77%；早上通勤时段聊天入口份额高于桌面端。

## 关键数字（报告自报，单平台）

- 日活环比增幅：6 月 +19.8% → 9 月 +83.1%（未给绝对用户数）
- 图像/视频生成份额：豆包 Seedream / Seedance 领先（报告内占比）

## 不适合当作

- 全行业份额或「该买哪家」的绝对结论（单产品样本；厂商环比变化未给绝对份额）
- 替代你自己账单上的实测缓存价（以各厂商当前价目为准）

## 本地归档备注

- 适合放入 Loci / Workbuddy「Agent 成本 / 模型选型」类笔记
- 可与 Fable/Opus 调度归档合用：贵模型做规划验收，便宜且缓存狠的模型扛长循环杂活
- 关键词：Agent 成本, Prompt Cache, DeepSeek Flash, LobsterAI, Token
