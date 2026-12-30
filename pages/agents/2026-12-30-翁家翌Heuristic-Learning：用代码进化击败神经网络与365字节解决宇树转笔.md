# 翁家翌 Heuristic Learning：用代码进化击败神经网络与 365 字节解决宇树转笔

- **Source**:
  - 博客原文：https://trinkle23897.github.io/beating-neural-nets/ （Jiayi Weng，2026-12-24）
  - 宇树转笔 365 字节演示：https://x.com/Trinkle23897/status/2137789994047852852
  - 博客发布帖：https://x.com/Trinkle23897/status/2136741783677829219
  - JEPA Demo 讨论：https://x.com/Trinkle23897/status/2137792253796175998
  - @wzenus 关于「代码参数量」的讨论：https://x.com/wzenus/status/2137967868822360255
  - @dotey 推荐串：https://x.com/dotey/status/2138054552997798119 / https://x.com/dotey/status/2138054766072910128 / https://x.com/dotey/status/2138055035900625231 / https://x.com/dotey/status/2138058705086414849
- **Captured**: 2026-12-30 (Asia/Shanghai)
- **Evidence**: fulltext-verified + x-thread

## 一句话结论

翁家翌（@Trinkle23897）提出 **Heuristic Learning（启发式学习，HL）**：不训练神经网络、不做梯度下降，而是让前沿 Coding Agent（GPT-6.2 / 6.3 Astra max）直接根据环境或评测反馈反复修改策略代码。在最新实验里，纯代码策略已在 ImageNet-1K 超过 AlexNet、在 Atari/MuJoCo/19×19 围棋上大幅超越此前基线，甚至用 **365 字节** Python 代码零样本解决了宇树（Unitree）转笔任务。

## 核心定义与方法论

- **Heuristic Learning（HL）**：梯度下降通过反向传播更新神经网络权重；HL 的反馈可以来自任意智能形态，每次迭代直接修改策略代码本身。
- **为什么用代码替代神经网络**：翁家翌认为神经网络本质上是「人类智力稀缺」时的权宜之计——人类给图片打标只需 1 秒，但手写规则需要一辈子。当 Coding Agent（如 Codex / Astra）的智力指数级上升、单位成本迅速下降时，直接在离散程序空间里搜索、测试、修改与组合算法变得可行。
- **长期赌注（Heuristic AGI）**：第一个 AGI 很可能是神经网络，但它会用 HL 写出第一个**不依赖神经网络**的 Heuristic AGI。

## 关键实验数据（均由 6.2 / 6.3 Astra max 编写）

1. **宇树转笔任务（2026-12-29 新演示）**
   - 无神经网络、无人类演示、无外部奖励，仅用 **365 字节** Python 代码（含压缩权重/查表字符串）即解决宇树笔旋转任务并保持泛化能力；方法同样可直接迁移到其他机器人任务。
   - 同日补充：近期热议的 "solved jepa" 4 个 demo + 1 个扰动 demo，也可由 HL + Astra 6.3 max 用约 **5 KB** 代码同时解决 5 个任务，成功率均在 **99%+**，无需演示数据。
2. **ImageNet-1K（无神经网络、无梯度下降）**
   - **HL (6.3 Astra)**：Top-1 **66.0%**、Top-5 **83.9%**，权重体积 **62.18 MiB**，H200 单图 p95 **20.77 ms**。
   - 对照：AlexNet（TorchVision）Top-1 **56.5%**（233.09 MiB）；HL (6.2 Astra) **59.3%**；ResNet-18（TorchVision）**69.8%**（44.66 MiB）。仅 6 个月前在 LBG 博文中作者还认为无法想象纯 Python 解决 ImageNet。
   - 跨任务迁移（Fisher + ridge vs CNN）：Fashion-MNIST 93.61% vs 94.77%；Omniglot 20-way one-shot 90.00% vs 93.25%；CamVid mIoU 45.1 vs 55.2；NYU Depth V2 RMSE 0.83m vs 0.71m。
3. **Atari（104 款）与 MuJoCo v5（11 个任务）**
   - 在前后两次均测试的 57 款 Atari 游戏中，6.3 Astra HL 均分对比此前 LBG 最佳成绩取得 **53 胜 2 平 2 负**。
   - 典型难点 **Montezuma's Revenge**：半年前卡在 **400**，本次均分达 **389,348**（对照 Agent57 均分 9,352.01）。Breakout 864（Agent57 790.40）、Space Invaders 70,345（Agent57 48,680.86）。
   - MuJoCo v5：Ant 6,573（SAC 5,829）、Walker2d 7,406（SAC 6,956）、Swimmer 378.99（SAC 316.08）、HumanoidStandup 393,579（SAC 391,702）。
4. **19×19 围棋（2,000 行 C++，推理零 token）**
   - 用 6.3 Astra 的 token 直接下棋，对 Pachi 500 胜率仅 **18.75%**；把 token 花在迭代围棋策略代码上，最终 2,000 行 C++ 程序对 Pachi 500 胜率达 **75.0%**（384/512）、对 GNU Go 10 达 **54.5%**（279/512）、对 KataGo S65M (1 visit) 达 **12.5%**（64/512）；对两档 Leela Zero（#43/#57）128 盘合计估分 **1,364 Elo**（6.2 Astra 为 972 Elo），且对弈时不再消耗任何 LLM token。
5. **CIFAR-100 极致压缩**
   - 含推理程序与数据总计 **1.62 MB**（1,624,148 字节）在官方 1 万张测试集上认对 **7,207 张**（72.07%）；758 B 版本测试集 11.90%，1,696 B 版本 21.85%。

## 社区延伸思考：「代码参数量」与可解释性

- **@wzenus（@dotey 转发）**：智能是极致的信息压缩，但压缩不一定只能以 LLM 的向量与矩阵形式存在。365 字节里同时塞入了逻辑、参数与物理规律抽象；若舍弃人类可读性、像设计逻辑电路/机器指令一样用图灵完备的代码构建智能，可能形成区别于「矩阵参数量」的「**代码参数量**」，表达效率高出数个量级，且连「迭代算法的算法」本身也能被写成代码继续迭代，同时潜在具备更强的可解释性。
- **翁家翌本人的视角**：代码也是模型的一部分（CNN 的归纳偏置本就是先验写死在代码里的规则）。把「用推理 token 直接解题」改为「用推理 token 进化出零 token 开销的专用程序」，在工程与成本上极具启发。
