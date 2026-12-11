# Cooperation Bench：工具调用都对也可能做不成事，最好的模型只稳定完成 38.7%

- Source: [Cooperation Bench: Tools Are Easy, People Are Hard](https://arxiv.org/abs/2612.15271)（arXiv 周四场；已打开摘要页与提交历史，v1 为 Wed, 9 Dec 2026 16:37:57 UTC）。作者：Razvan-Gabriel Dumitru、Tu Trinh 等 29 位。45 页。数据集：https://huggingface.co/datasets/ScaleAI/cooperation-bench
- Captured: 2026-12-11 每日科研简报
- Evidence: abstract-only

## 一句话

现有办公智能体基准多看工具用得对不对；Cooperation Bench 评的是与同事协作：问知道情况的人、等做决定的人、通知受影响的人。22 个模型里最好的也只稳定完成 38.7% 的任务。

## 设置

- 75 个任务，25 个公开、50 个私有，场景是一家模拟的物业管理公司，11 项办公服务、287 个工具。
- 员工请假，留下一个请求；智能体接管其账号，与会回复的同事协作，同事几分钟后才回，且掌握只有问了才能知道的信息。时钟按真实速度走，工作期间会有新消息到达。
- 任务很长：通过的运行里工具调用中位数 217 次，最多 2,449 次；所有运行中最长 5,557 次。

## 结果

- 22 个模型、12 家提供方，每个任务跑三次。
- 失败分三类：不问、不等、不告知。75 个任务中有 69 个，最常见的失败是不问。
- 两个领先模型分数几乎相同，失败方式不同：Claude Fable 5.2 主要是不问，GPT-6.2 Astra 主要是不告知。

## 限度

只读了摘要。没有核对各模型的分数表。

## 相关归档

- 当日简报：[2026-12-11-research.md](../../briefs/daily/2026-12-11-research.md)
