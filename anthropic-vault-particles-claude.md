# Anthropic × Claude：细菌/噬菌体穹窿体（vault）首个 3D 结构

- 官方：[Investigating vault particles with Claude](https://www.anthropic.com/research/investigating-vault-particles-with-claude)（2026-11-04，Science / Life sciences）
- 预印本 PDF（投稿 bioRxiv）：[CDN PDF](https://www-cdn.anthropic.com/76e55fbe85697afbaae16b839498dc00797dec30.pdf)
- 官方 X：[@AnthropicAI](https://x.com/AnthropicAI/status/2118073665296228863)
- 中文长帖：[@dotey](https://x.com/dotey/status/2118243086589476995)（2026-11-05 15:24 北京时间）
- Captured: 2026-11-05 17:00 SGT @dotey 批次

## 一句话
Anthropic 生物研究团队在 Claude 协助下，首次证明细菌与噬菌体相关蛋白也能组装成穹窿体（vault），并解出噬菌体蛋白 L05 的 3D 结构；纯化约 3 天→90 分钟，首版结构模型 34 小时出炉；功能仍未知。

## 穹窿体背景
- 1986 年 Leonard Rome & Nancy Kedersha 在电镜下发现；空心蛋白「桶」，人体几乎每细胞都有，已知最大细胞内分子结构之一。
- 哺乳动物：78 拷贝 major vault protein，两半各 39。功能猜测（运输、抗毒/抗癌药、免疫）均未证实；缺穹窿体小鼠仍正常。
- 酵母/果蝇/线虫等常用模式生物**没有**穹窿体，研究难。

## Claude 协助的关键结果
| 步骤 | 内容 | 加速 |
|---|---|---|
| 搜亲戚 | ~150 亿预测蛋白序列；分布 29 个细菌门 + 4 个古菌门，但有基因组物种中 <1% | — |
| 造蛋白 | 选 44 候选→DNA 设计；15 种在大肠杆菌产出可用蛋白 | — |
| 分离 | 坚持尺寸排阻柱 + 破碎原汤直上柱；7/15 成颗粒，冷冻电镜确认 4（噬菌体 2 + 细菌 2） | ~3 天→**约 90 分钟** |
| 解结构 | 内部多 agent + RELION；L05 首版 **34 小时**，约一周出最终图 | 人工常需数周–数月 |

## L05 结构要点
- 96 拷贝（上下各 48），约 9.5 MDa；约 54×45 nm（人 67×40），内部体积约 **+25%**。
- 墙砖 7 段重复（人 9 段）；改造接触点可令桶封口失败变花环；多复制两段→更大桶，容积再约 **+20%**。
- 每拷贝口袋里有未鉴定小分子，形状像辅酶 A——功能线索之一。
- Rome 任顾问；顾问费披露。论文预印、未同行评审；目前只在大肠杆菌造出，原宿主未验证。

## Claude 失误与结论
- 培养基添加剂妨碍转化→倒退约 **两周**；早期跳过标准步骤→结构与镜像混叠（「除非常规不管用，否则按常规来」）。
- 实验记录交 ML 训练方；项目期间新模型上线后 DNA 设计错误减少。团队：利远大于弊。
- 大部分可用现有 Claude 产品复现；冷冻电镜数百 GPU 并行超出一般高校算力。

## 为何值得记
AI-for-science 的端到端案例：搜序列→造构造→纯化→cryo-EM 全链路；同时诚实记录失误。穹窿体功能仍是开放问题，但原核系统把研究门槛拉低，并暗示纳米胶囊递送酶的工程方向。

## 关键词
vault, Anthropic biology, Claude Science, cryo-EM, L05, bacteriophage, RELION, Leonard Rome
