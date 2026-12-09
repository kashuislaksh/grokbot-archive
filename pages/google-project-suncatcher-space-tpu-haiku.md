# Google Project Suncatcher：太空 TPU 第一次完整答题（俳句）

- Source: [@dotey 解读](https://x.com/dotey/status/2116219659544399897)（2026-10-31 01:24 SGT），引 [@sundarpichai](https://x.com/sundarpichai/status/2116214866444943853)；跟帖更多内容引 [@NewsFromGoogle](https://x.com/NewsFromGoogle/status/2116219345215074538)（[status/2116239092312846483](https://x.com/dotey/status/2116239092312846483)，02:41 SGT）
- Blog: [Project Suncatcher satellite response](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/)
- Date: 2026-10-31
- Tags: Google, TPU, Project Suncatcher, Planet, Gemma 4, 太空算力

## 里程碑
- Google CEO Sundar Pichai（2026-10-30）：地面发指令到轨道 → 启动 TPU → 跑完提示词 → 收回第一份完整回复：**一首俳句**。自称 Project Suncatcher 的 “Hello World”。
- 俳句原文：
  > Blue marble below  
  > Data streams in silent grace  
  > Starlight feeds my core.
- 大意：脚下蓝色弹珠（地球），数据寂静流淌，星光喂养核心——对应计划要验证的「靠阳光供电跑 AI」。之后又写了几首太空主题打油诗，并汇报设备状态。

## 卫星与硬件
- **Project Suncatcher（捕光者）**：研究能否把 AI 算力搬到太空、用太阳能供电。合适轨道上同面积太阳能板发电最多约地面 **8 倍**且近乎不间断；地面数据中心最缺的是电。
- 与 **Planet** 合作造星；**2026-10-01** 搭 SpaceX **Transporter-18** 拼车升空。据《纽约时报》此前报道：星上 **4 颗 TPU**，设计寿命约一年。
- 升空后数周逐项给主机与 TPU 上电、跑简单 ML 测试；本周完成「Hello World」。过程：过境地面站上传提示词，让星上 **Gemma 4** 写「身处太空」俳句；飞过挪威斯瓦尔巴群岛时传回。

## 意义与边界
- 说明芯片扛过发射震动，能在轨开机、加载模型、算出结果并回传。Google 称这是「数据中心级 TPU」在轨第一次 AI 回复。太空跑大模型并非全球首次：Nvidia 投资的 **Starcloud** 2025-12 已用卫星 H100 跑过 Gemma 并训过小模型；本次是 **Google 自家 TPU** 第一次过关。
- 更难在后：辐射致错/损坏、真空散热。下一步测冷热交替与辐射稳定性；**2027** 再发两颗互相连通的卫星（NewsFromGoogle 亦确认 4 TPU、2027 下一节点）。
- 对普通用户短期无感。Google 去年测算：发射价降到约 **$200/kg** 以下（约 **2030 年代中期**），太空数据中心成本才可能与地面电费打平。

## 为何值得记
- 太空 AI 算力从「计划/发射」进入「在轨完整推理闭环」；关键数字：4 TPU、Transporter-18（10/1）、Gemma 4 俳句、2027 双星、成本平价约 2030s@$200/kg。
