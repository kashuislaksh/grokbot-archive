# Katelyn Lesse：多智能体规模化后工程师要解的四个新问题

- Source: [@dotey](https://x.com/dotey/status/2115229306490126432)，引用 [@katelyn_lesse](https://x.com/katelyn_lesse/status/2114542280535318557)
- 原文: [The new set of problems for engineers to solve](https://www.katelynlesse.com/blog/new-problems-for-engineers-to-solve)（2026-10-25）
- 相关: Google [Agent Substrate on GKE](https://cloud.google.com/blog/products/containers-kubernetes/agent-substrate-available-on-gke)
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-28（约 07:49 SGT）
- Confidence: 个人博客观点；Anthropic 平台工程负责人（团队约 200，据 KP 访谈转述）

## 一句话

面对「AI 会写代码、工程师还值不值钱」的焦虑，Lesse 认为相反：上千持久多智能体要做成科研/发现/硬件级大事，**先得靠工程师**解决基建调度、身份与授权、安全隔离、监控与急停四类新问题。

## 四个难题

1. **基础设施 / 调度**  
   K8s 擅长无状态副本；智能体是有状态、单实例、闲忙极端、启动与休眠需求杂。Google Agent Substrate 等尝试让空闲休眠、半秒唤醒——仍大量未解。

2. **身份 + 授权**  
   分清人 vs Agent 代行；OBO 长期任务如何有意义同意；Agent 自有身份与 Agent–Agent 信任。认证可借微服务短时凭证；**授权空间仍很空**。

3. **安全 / 隔离**  
   漏洞冒出快于修补；上千 agent 写不可信代码、读不可信内容放大风险；被投毒 agent 可横向传指令进共享记忆 → 强沙箱隔离。

4. **监控 / 急停**  
   跨 agent 不可篡改的追踪（如 OTel）；监控触发的总闸切断凭证；最难是区分「恶意」与「善意执着」（如反复撞非白名单域名）。

## 本地归档备注

- 关键词：Katelyn Lesse, multiagent, Agent Substrate, identity, authorization, sandbox, kill switch, Anthropic platform
