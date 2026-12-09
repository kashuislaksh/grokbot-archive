# Manus：AI Native 组织改造要点（@dotey 提炼）

- Source: [@dotey](https://x.com/dotey/status/2114929079975563269)
- 原文（微信）：[《用 Manus 改造 Manus，AI Native 组织改造的实践和思考》](https://mp.weixin.qq.com/s/I_hNNAf7LFBf5nJ0rEJHig)（可能验证码墙；本笔记主体来自 @dotey 长帖复述，原文需手动打开核对）
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-27（约 11:56 SGT）
- Confidence: 二手提炼；非微信原文逐字归档

## 一句话

Manus 一手分享「用 Manus 改造 Manus」的 AI Native 组织改造：基建向 Agent 暴露接口、只给目标要证据、工作流改为 Agent 等人、组织扁平一人多职、Session 成新资产——人负责定义问题、判断质量、为结果负责。

## 六点要点（据 @dotey）

1. **工程基建：从对人友好 → 向 AI 暴露接口**  
   第一性原理是让 Agent 接触真实世界、拿到充足上下文（统一仓库入口、秒级端到端测试、读线上日志/报警、发邮件、控 Feature Flag）。人能看能操作的，Agent 也必须能；形成「修改–验证–排查」闭环才从副驾驶变司机。

2. **人机交互：从过程微管理 → 只给目标、要证据**  
   Slack 需求原文丢给 Agent；用最强模型做代码审核机器人；Agent 用测试账号走注册/支付并录屏，产品经理看录屏验收。

3. **工作流：从人等 Agent → Agent 等人（异步大规模并发）**  
   一人同时开十几二十个 Session；领导把待办丢给主控 Session 拉 Slack/Gmail/Notion 调研并分发；市场数字 Agent 在工作台收任务、拆给子 Session，定时唤醒甚至自提工具需求改系统。

4. **组织扁平：工种边界淡化，一人多职**  
   AI 抹平技术栈鸿沟后，7 人维护 4 个 App；产品经理也提交代码、半数能独立上线。代价：人均每月约 1 万美元 Token——买的是时间/注意力、消除人际沟通损耗。

5. **Session 成为新一代组织资产**  
   对话流取代文档/看板成工作对象与记忆载体；发版流程写进 Agents.md；同项目成员可见彼此 Session。

6. **AI 做了 90% 时人还剩什么**  
   hidecloud：定义问题、判断质量、决定什么值得做、为结果负责，并与 AI 共同成长。执行可交 AI，思考留给自己。

## 补充（@dotey）

- 产品经理用 AI 做成视频当需求文档，降低沟通损耗；也可试 Claude Design 做高精度原型。
- 「传统流程加点 AI」难称 AI 原生；要围绕 Agent 重建分工流程，并舍得用最好的模型。

## 本地归档备注

- 关键词：Manus, AI Native, Agent, Agents.md, Session, 组织改造, hidecloud
- 微信原文若打开后有出入，以原文为准并回补本笔记

## 追加（2026-10-31）：作者英文版帖
- 宝玉推荐关注作者 [@hidecloud](https://x.com/hidecloud/status/2116201052437717175) 并转发其英文长帖：「一年前工程师读我的需求、理解意图再写代码；现在我们的工程师常同时跑 10–20 个请求；9 月我发现我的 Slack 消息被一字不改当成了工程师的 prompt。」——即「用 Manus 重建 Manus」英文版（附 2 分钟视频）。[推荐](https://x.com/dotey/status/2116364406871441755) · [RT](https://x.com/dotey/status/2116364443021873393)

## 追加（2026-11-03）：客户端半透明与「技术没护城河」
- [@xDinoDeer](https://x.com/xDinoDeer/status/2117157617235829090)：Manus 允许自定义 LLM API + Electron 客户端 → 前后端逻辑对专业人士几乎可分析；代码层防护基本不 care。
- [@dotey 评论](https://x.com/dotey/status/2117306470727336321)：提示词 / skills / harness 都可分析出来——**现在有 AI 价值，技术已经没啥护城河**；但克隆版多半没人用，用户选产品看重**品牌信任**；跟在后面克隆永远慢半拍，理解不了产品决策原因。
- 为何补记：把「可逆向的 agent 产品」与「品牌/信任才是护城河」钉在同一条线上，和前面 AI Native 组织改造笔记互补。

## 补记：张涛在 Web Summit 谈招聘——对内已不分前后端

- Source: [@dotey 长帖](https://x.com/dotey/status/2120176641603244488)（2026-11-10 23:27 北京时间）引用 [@hidecloud](https://x.com/hidecloud/status/2120064515429810370) 在 Web Summit 的演讲切片（本批未观看视频，要点来自宝玉转写）
- Captured: 2026-11-11 08:30 SGT @dotey 早批

宝玉注意到 Manus 招聘页上仍挂着前端、后端这类岗位，但联合创始人张涛在 Web Summit 上说，公司内部已经不分这些角色：他手下的产品经理都在往代码库里提交代码，设计师也在写代码；招聘页按老规矩写，是因为「外面的世界还没跟上」。

变化从 2026 年 3 月前后开始。张涛的说法是：会做事的人已经不稀缺了，AI 本身就很会做事，Manus 要找的是能和 AI 一起干活的人。工程师面试也不再考传统编程题，改成：用 Manus 花四小时解决一个问题，然后把完整任务记录（和 AI 从头到尾的每一轮来回）带回来复盘。面试官看的是这个人是不是已经习惯和 AI 一起工作。具体出什么题、复盘看哪些地方，这段采访里没有讲。
