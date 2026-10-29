# OpenAI 软件工程师面试全流程（网友自述）+ AI 编码轮

- Source: [@dotey](https://x.com/dotey) ([status/2115556902876991894](https://x.com/dotey/status/2115556902876991894))；上游 [@ayesha_fatiima](https://x.com/ayesha_fatiima/status/2115316924087439493)；原始出处 Reddit r/InterviewCoderHQ 用户 little_kwagga《OpenAI Software Engineer Interview 2026》，2026-10-28
- 注意：匿名个人经历，OpenAI 未公布这么细的流程；不同团队/职级可能不同。官方面试指南：初步沟通 → 技能测试（结对/带回家/技术测试）→ 终面 4–6 小时见 4–6 人 → 出结果。

## 流程

1. 招聘官电话：聊背景，被问「AI 会往哪走」；建议先读 OpenAI Charter（官方指南也建议，看使命契合）。
2. 技术初筛（同日两轮各 60 分钟）：编码「带版本的键值存储」（查任意时刻的值）；系统设计「容错任务调度」（机器挂了任务不丢不重）。
3. 48 小时带回家：分布式 webhook 投递系统，失败自动重试、多次失败进死信队列。
4. 技术深挖：面试官预读代码，逐行追问每个决定。
5. 现场四轮：
   - 编码一：渐进式多阶段题（分段放出），题目为 token 级流式比对器，记录每步状态、可回滚；经验是先尽早做出正确版本再迭代。
   - 编码二：状态管理、并发、内存效率；Python 生成器、async、迭代器。
   - 系统设计：「设计 ChatGPT」——GPU 分配、弹性扩缩、多机协调；推理层可当黑盒。
   - 行为面：技术领导力、跨团队架构决策、压力下达成一致；讲具体取舍。
6. **新增 AI 编码轮**（测试中，部分候选人）：给现成代码库 + 手写做不完的问题，要求用 Codex / Claude Code 这类编码智能体完成；评分方式未公开。官方指南：有些形式有意允许 AI，有些要求不靠 AI，准备材料会写清。

## 为何值得记

顶级 AI 公司已把「会用 AI 编码智能体」作为单独考核项，同时保留不准用 AI 的轮次——是评估工程师能力的新范式参考。

## 关键词

OpenAI interview, SWE, take-home, progressive multi-stage, AI coding round, Codex, Claude Code
