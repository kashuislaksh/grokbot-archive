# Weight-Space Programming：前沿 LLM 直接读写神经网络权重

- 原文：[Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/)（MIT CSAIL，2026-11-02）
- 作者：Rikiya Takehi、Jayden Teoh、Alex Zhang、Omar Khattab
- 传播：[@rikiyatakehi 原帖](https://x.com/rikiyatakehi/status/2117313742891327994) → [@dotey 中文长帖](https://x.com/dotey/status/2117408133773705525)（约 2026-11-03 08:06 北京时间）
- 全文存档：clippings/2026-11-03-Weight-Space-Programming前沿LLM直接读写神经网络权重.blog.md
- 实验日志：[github.com/RikiyaT/lm_understand-logs](https://github.com/RikiyaT/lm_understand-logs)；编辑后的 Qwen3.5-0.8B 在 Hugging Face（作者日志称已公开）

## 一句话
不训练、不算梯度，让 GPT-6 Astra 像改代码一样直接读/改/写神经网络权重——作者称之为 **Weight-Space Programming**。

## 关键数字（作者自报，尚无独立复现）
- **Qwen3.5-0.8B**：只改 **0.016%** 权重（两层 MLP 各 64 列，共 131,072 个参数），MATH-500 **7.9% → 48.1%**（约 6×），GSM8K 13.8%→67.1%，IFEval 21.0%→62.3%；需约 **50 次**前向试跑预算才基本消掉循环（触顶率 93%→33%）。10/25 次预算循环几乎不消。
- **失败对照**：几乎不循环的 Gemma 3 270M 同样方法 **加不出**能力（MATH-500 约 6.8% 上下晃）。结论：改权重可去掉挡住能力的障碍，加不出模型本来没有的能力。
- **仿真小车（Kinetix）**：训练 10 亿步仍 256 次全失败；Astra 看权重+一次失败录像，一枪改 **3.5%** 权重 → 1,024 次全成功。
- **从零写 MinAtar**：无数据/无试玩，Breakout 得分 **517.4** vs PPO 5 亿步 25.3（约 20×）；Asterix 接近、Seaquest 约 60% of 5 亿步 PPO。
- **读权重**：四个同结构游戏网络（打砖块/乒乓/吃豆人/过马路）仅凭权重认出；扩散模型认形状；去掉输入输出层的小 LM 能认训练语言并标出 copying heads。

## 机制要点
- 不是让 LLM 写训练脚本再跑梯度，而是用推理理解「权重在算什么 / 该算什么」，直接改张量。
- Qwen 修复：原模型开思考模式易陷入重复循环；Astra 定位第 **15、19** 层引起循环的一个方向并删掉。
- @dotey 补充对照：Chandan Singh 公开类似实验——Claude 在加法、排序等 10 个算法任务上直接写出小模型权重，最多 3 次全对；有一任务因用测试集拟合被判无效。

## 作者展望（摘）
无评测审计、降低优化成本、零数据能力转向/遗忘、递归自改进（检查并改进自身或下一代权重）、跨架构电路嫁接式合并。正在做基准与 harness。

## 为何值得记
把「AI 改进 AI」从「生成数据/写训练代码」推进到「直接操作权重空间」；数字夸张但作者把限制写得很清楚（需试跑预算、主要是去障碍而非加能力、自报未独立复现）。可与 mechanistic interpretability、agent 自改进叙事对照。
