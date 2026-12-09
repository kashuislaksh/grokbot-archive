# DeepMind：Mass Spec Skills for Google Antigravity

- Source: [From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity/)（2026-11-25；已打开正文。本批未见单独预印本或 PDF）
- Captured: 2026-11-26 每日科研简报
- Confidence: 准确率与 token 数字来自已打开的博文及文中对 Figure 5 的文字说明；这是在 100 张「公开谱库里已有参考谱」的 tandem 质谱上的精确匹配识别，超时 1 小时记为失败。不是对未知「暗物质」分子的端到端结构测定。

## 一句话

把社区常用的质谱工具接到 Antigravity 的技能里，让 Gemini 按化学家的步骤查谱库、定分子式、比对候选结构，并把证据摊开给人审阅。轻量模型在配了这些技能之后，库内识别可以追上前沿模型；没有工具时，模型几乎做不到。

## 设定与主要数字

博文写明：即使用公开谱库检索，平均也只能注释约 **5%** 的实测谱（人体样本约 **10%**），其余常被称为质谱「暗物质」。Mass Spec Skills 把 SIRIUS、MAGMa、MetFrag、RDKit 以及 GNPS / MoNA / PubChem 等查询接到 Antigravity，由智能体串联工作流。

在 **100** 张公开库内有参考谱的基准上（每张谱 3 次尝试），三种设定、三个模型（轻量 Gemini 3.8 Flash，以及 Gemini 4 Argon / Carbon）的结果：

- 无网络、无技能：精确匹配准确率都低于 **4%**。
- 只给有限上网、让模型临时写检索脚本：前沿模型漏掉约四分之一到三分之一，轻量模型漏掉超过四分之三。
- 上网再加上 Mass Spec Skills：三个模型都在约 **97%** 的尝试中识别并核验到精确分子，轻量模型追上前沿模型。
- 相对「只上网」的基线，技能还减少每次尝试生成的 token：Flash 约减至近四分之一，Argon 约减半，Carbon 约减少近五分之一。

正文另给了一个关闭谱库、从负离子碎片在 845 个同分异构体里辨认结构的个例，用来说明技能也能辅助尚未有参考谱的分子，但那是个案，不是上述 97% 的基准。技能可在 Antigravity 中通过 Mass Spec 插件安装；本批未实际安装或跑谱。
