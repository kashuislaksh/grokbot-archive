# OpenAI 发布 Voyager 计划与首个模型 GPT-Ada

- Source: [Introducing OpenAI Voyager](https://openai.com/index/voyager)（OpenAI，RSS 时间 2026-12-21 14:00 GMT，即北京时间 12-21 22:00）；相关：[The next generation of game development](https://openai.com/index/next-generation-game-development)
- Captured: 2026-12-22 每日科研简报
- Evidence: official-blog（已读官方公告正文；合作方评测细节未独立核验）

## 一句话

OpenAI 推出 Voyager 合作计划，让企业和研究机构提前使用新兴的前沿能力并共同开发新能力；首个通过该计划提供的模型是 GPT-Ada。

## 要点（官方自报）

- 定位：建立在迭代部署原则上，把合作中的经验用于尽快、安全地改进面向所有人的模型。
- 内部软件：官方称 GPT-Ada 能显著改进已高度优化的软件，改进幅度超过换一代硬件的预期。
- 芯片设计：按书面规格从零设计高性能 64 位乱序 RISC-V CPU 核，目标是在固定面积限制下超过乱序参考核。最高推理强度下 90% 的设计满足全部三项标准；通过的设计平均估计吞吐为参考核的 5.0 倍，GPT-6.3 Astra 为 2.1 倍，GPT-6.2 Astra 为 1.6 倍。GDPx 芯片设计部分 persistent 模式得分 37.1，Claude Fable 5.2 为 15.6。
- Kernel 优化：一组 GPT-Ada Agent 在相近延迟下把 Codex 中 GPT-6.3 Astra 的吞吐提高 30% 以上；官方还称在 Kimi K3.1-Pro 推理上优化了 NVIDIA GB300 NVL72 与 AMD MI355X 的实现。
- 软件工程：一名工程师两天内用 GPT-Ada Agent 建成 JavaScript 引擎 jillclimb，同时约 70 个 Agent，累计超过 3,000 Agent 小时，写出超过 37.5 万行非空代码与测试。
- 其他展示：可编辑 3D 世界与游戏（与 CRITTERZ 团队合作把动画改编为 Unreal Engine 游戏）、机器人控制、物理工程（PCB 布局布线、产品设计）和预测。

## 为何值得记

这是 OpenAI 以合作计划形式提前放出下一代能力的信号，展示重点在芯片、kernel、软件工程和物理世界；数字均为发布方口径。
