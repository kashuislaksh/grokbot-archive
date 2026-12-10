# AutoPILOT：让视觉智能体在实时游戏里写出可自行运行的控制器（arXiv:2611.28202）

- Source: [AutoPILOT: A Visual Agent Harness for Real-Time Gameplay](https://arxiv.org/abs/2611.28202)（Mark Zhao、Pengcheng Wang、Rui Yang 等；UIUC / Georgia Tech / Northwestern；arXiv 周二 2026-11-24 新稿。摘要页 Comments 写 32 pages, 10 figures, 21 tables。本批打开了摘要页，未打开 PDF）
- Captured: 2026-11-25 每日科研简报
- Confidence: 成功率与代价数字来自已打开的摘要，以及摘要页正文里的实验设定说明。评测是浏览器游戏上的官方成功判定，不是通用计算机使用任务。

## 一句话

多模态基础模型在「游戏会等它想完」时往往能玩，世界继续走时却容易失败。作者认为很大一部分差距在 harness：它决定模型看见什么、记住什么，以及输出如何随时间变成动作。既有 harness（如 VISTA）改进了前两项，但每次模型调用最多发出一个动作，因此智能体的出手频率被思考速度卡住。AutoPILOT 改第三项：一次调用可以发一个原子动作、启动一段开环宏，或写出一个闭环控制器，由控制器直接根据画面继续玩，直到把控制交回模型。

## 评测与主要数字

为了测实时表现，作者发布 AFK-Bench： **120** 个多样的浏览器游戏，按「什么都不做会发生什么」分成敌对实时、良性实时和回合制三类，并且同一批游戏可以在实时或暂停时钟两种协议下玩。摘要中的主结果（GPT-6.1 Sol、相同预算）：

- AFK-Bench 实时成功率：AutoPILOT **68.6%**，VISTA **38.3%**。
- 在 GameWorld 上，AutoPILOT 实时仍保持 **80.0%**，VISTA 则从暂停时钟的 **84.1%** 降到实时的 **42.9%**。
- 摘要称增益在多种模型上成立，并且 AutoPILOT 用大约 **五分之一** 的 API 费用达到 VISTA 的最终成功率。

摘要页还说明：控制器在沙盒里跑（最多 120 秒、1 CPU、1 GB 内存、无网络），约每 **0.4** 秒读一帧并行动，无需再调用模型；可用 handoff、场景变化、决策画面、超时等事件把控制交回。本批未核验 PDF 中的完整消融表。
