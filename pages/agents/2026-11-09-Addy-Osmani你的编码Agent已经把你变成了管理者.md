# Addy Osmani：你的编码 Agent 已经把你变成了管理者

- 原文：[@addyosmani](https://x.com/addyosmani/status/2119332146485891501)《Your coding agents made you a manager》（2026-11-08 15:32 北京时间）
- 作者简介：Claude Code @ Anthropic（核对时约 49.3 万粉）
- 热度（2026-11-09 04:16 北京时间读取）：约 23.9 万浏览、2772 赞、4943 收藏、282 转发、206 回复、118 引用
- 全文存档：clippings/2026-11-09-Addy-Osmani你的编码Agent已经把你变成了管理者.article.md
- 相关既有： [2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md](2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md)（批判性思维/三种债）、[2026-11-05-Addy-Osmani一天3万次合并，人看的是AI交上来的证据.md](2026-11-05-Addy-Osmani一天3万次合并，人看的是AI交上来的证据.md)（软件工厂验证/证据）、[2026-10-21-Claude-Code审代码：瑞士奶酪叠层+兜底网.md](2026-10-21-Claude-Code审代码：瑞士奶酪叠层+兜底网.md)
- 文中引用（未打开）：[Claude Code best practices](https://code.claude.com/docs/en/best-practices)、[coding-agents-manager 博客](https://addyosmani.com/blog/coding-agents-manager/)、[cognitive-surrender](https://addyosmani.com/blog/cognitive-surrender/)、`CLAUDE.md` 文档
- 性质：作者把「管 Agent」比作「管团队」的实操框架；对齐 Claude Code 最佳实践；非官方产品发布说明

## 一句话
整天带编码 Agent，你其实已经在做管理：选任务、写指令、委派、跟进、评结果、决定上什么。吃得最开的人，未必最会写 prompt，而是学会了**用管理方式出结果**——且不必真去当那种「消失在日历里」的经理。

## 与前文关系
- 批判性思维文：防认知投降、假说、验证习惯、编排税
- 软件工厂对谈：人审**证据**而非逐行码
- 本文：把上述能力组织成一套「IC 也能练」的管理习惯清单（大致按杠杆从高到低）

## 高杠杆习惯（摘要）

### 1. 给它自检办法
- 正：测试 / 构建 / lint / 截图等可过可不过的机制；让 Agent 自己跑到绿
- 反：把「看起来做完」当确认 → 你成了它的测试套件
- Claude Code：`CLAUDE.md` 里写清验证命令；Ask / `/goal` / Stop hook / `/code-review`（新鲜上下文子代理）收紧「做完↔验完」环

### 2. 写清 Agent 读仓读不到的上下文
- 正：目标与为何重要、约束、out-of-scope、本次成功标准（指挥官意图 / Netflix「context not control」）
- 反：一行任务或把仓库里本就能读到的东西全写进 brief
- 例：把「让 dashboard 更快」写成含 p95、Why、约束、范围外、Check 命令的 brief；也可先让 Agent 采访你写出 spec，再新会话按 spec 实现

### 3. 让每次纠正复利
- 同一纠两次 → 写入团队 `CLAUDE.md` 或做成共享 skill；关注新模型是否已不需该纠偏
- 适合写进 CLAUDE.md：如何验证、易误导代码区、仓外决策、纠过两次的事

### 4. 默认可决策，只强制不能弯的
- Prompt / CLAUDE.md / skills = 请求；hooks / deny / managed settings = 硬要求
- 任务相关成熟度（Grove）：按该任务历史表现给自由度；别 ALL CAPS、别把偏好做成 hook；随模型升级丢掉过时习惯（「think harder」「don't be lazy」等）

### 5. 先计划再动手
- Plan mode 对齐假设；大任务可用第二会话做设计审；`/batch` 切成 worktree 并行任务时先查重叠、共享接口先落地——假并行只换来五人合并冲突

### 6. 早纠、快重置
- 第一分钟盯方向；偏了就 Esc；**两次纠偏失败就清会话、写更好 prompt**（第三次多半在喂失败史）
- `/rewind` 让大胆尝试成本低；教训可回写 CLAUDE.md

### 7. 委派任务，永不委派判断
- Agent 干重活；产品取舍、安全边界、上不上线由人定；每个 diff 当「出了事会叫你值班」来审
- 作者自述差点把竞品差距研究 + 本地 PR 直接推出去——差点连**决策**也委派了
- 外环（约束、读多少、要什么证据、谁签字）归人；改动保持小单位

### 8. 设计「不需要你盯着」的无人值守跑
五问：done 长什么样？自检机制？边界？护栏（轮次/花费）？产出落哪、谁批不可逆动作？先小样试点、新任务先盯几轮再放飞。

### 9. 放大验证，不放大注意力
- **编排税**：过了头几个 Agent，每个新开会话吃掉的注意力比上一个更多
- 用自检、goal、新上下文审稿人接管监视；度量周期时间、回滚/返工，别只度量「AI 写了多少码」（Grove：指标配反指标）

### 10. 决定不做什么
Agent 让「能不能做」太便宜 → 稀缺的是审与验证；谁要、怎么知成功、何时停、限制 WIP——「不」仍是管理核心词。

## 类比失效处（节选）
管人更难、技能不能反向证明你会管五个人；返工几乎免费可做多方案对比；Agent 无跨会话团队经验（auto memory 单机）；Agent 太顺从易致过度信任（Wharton 认知投降研究）；全员同一强弱且随模型发布漂移；仍要故意给初级开发留练习；别挤掉真实团队协作时间。

## 收束可试清单
每任务要有可跑检查并看证据；告诉它看不见的、省略它能读到的；先谈计划；纠两次写进 CLAUDE.md；两次失败重启重写 prompt；审 diff 如将被叫值班。工作越来越少是「写代码」，更多是「让好代码被写出来」。

## 对用户的启发
- 与批判性思维文：本文把「验证习惯 / 编排税 / 不委派问责」落成 Claude Code 操作件（hook、goal、batch、rewind）。
- 与软件工厂笔记：同一「人看证据」线，补 IC 日常管理动作。
- 落地 Grok Bot / 本地：archive 与 AGENTS/skills 当「纠偏复利」；无人值守 routine 先答完五问再挂。

## 相关笔记
- [2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md](2026-11-04-Addy-Osmani-Agent干活时如何保住批判性思维三种新债务.md)
- [2026-11-05-Addy-Osmani一天3万次合并，人看的是AI交上来的证据.md](2026-11-05-Addy-Osmani一天3万次合并，人看的是AI交上来的证据.md)
- [2026-10-21-Claude-Code审代码：瑞士奶酪叠层+兜底网.md](2026-10-21-Claude-Code审代码：瑞士奶酪叠层+兜底网.md)
- [2026-11-04-Matt-Pocock-chief-of-staff技能精读.md](2026-11-04-Matt-Pocock-chief-of-staff技能精读.md)
