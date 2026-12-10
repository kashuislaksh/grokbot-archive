# 知识放进 Harness、可靠性放进权重：无教师的 Agent 共演化

- 论文：[Knowledge in the Harness, Reliability in the Weights: Teacher-Free Co-Evolution of an LLM Agent](https://arxiv.org/abs/2611.15268)（[HTML](https://arxiv.org/html/2611.15268v1)），arXiv 2026-11-11 提交，周五（11-13）挂牌；作者 Yujia Zhang、Xinqi Ren、Shixiong Zhou、Jia Meng
- 代码：[Brightendata/knowledge-in-the-harness](https://github.com/Brightendata/knowledge-in-the-harness)

## 一句话
小的开源模型在私有客服部署里常有两个缺口：该读的政策没读到，已经知道的事又做不稳定。作者让模型只从自己的部署日志和参考结局出发、不请更强教师，把规则写进 on-demand skill，再用 GRPO 把多轮、带工具的完整对话打进 LoRA。

## 做法
起点是 Gemma 4 12B，政策不写进系统提示，而是按需读 skill。每一轮用新任务跑部署；基座模型诊断失败对话并把规则写入 skill，规则要先后通过代码检查、反例自审、成对复测，以及经过噪声校准的验证门。随后用 GRPO 在完整多轮工具对话上训练 LoRA。评测在 τ²-bench 的零售与航空域，**不在官方题上训练或做选择**。

## 主要结果
两轮之后，相对该起点：零售 / 航空的 pass¹ 分别高 **12.5 / 19.5** 分，pass⁴ 分别高 **18.4 / 22.0** 分。也超过基准里「同一模型、整份政策放进系统提示」的参考 agent：pass¹ 高 **11.8 / 8.0**，pass⁴ 高 **22.8 / 16.0**，并在同一协议下缩小了与三个前沿模型的差距。2×2 消融：规则能救回模型从未做对过的题，而且这些政策知识不会被「规则在上下文里再做 RL」内化；训练后的权重则让已经能做对的题更稳。

## 为何值得记
与昨日 Teaching the Harness（有教师、按学生学习画像写 Skill）对照：这里没有更强教师，知识和稳定性被拆到 harness 与权重两边，而且规则写入有明确的准入门。
