# Google DeepMind 发布 AI Agent 实时安全监督代理（Security Oversight Agent）

- Source: [Bringing real-time security oversight to AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)（Google DeepMind，Pushmeet Kohli & Raluca Ada Popa，页面日期 2026-12-21 / RSS 2026-12-22 14:02 UTC）
- Captured: 2026-12-23 每日科研简报
- Evidence: official-blog（已读官方博客正文；未单独下载白皮书 PDF）

## 一句话

Google DeepMind 公开其内置的 Agent 实时安全监督代理，用“确定性规则与安全工具为主、选择性调用 AI 推理为辅”的混合机制在动作执行前拦截提示注入与高危操作，已在 Google 内部保护数千万次开发者操作并开始向 Antigravity Auto 模式与 Gemini App 推送。

## 要点（官方自报）

- **核心设计（混合执行期防御）**：静态规则难以应对开放式任务，纯 AI 监控器又容易在长任务中失焦或被提示注入欺骗。新方案把绝大多数判定交给确定性代码规则与持续更新的 Google 安全工具（如 Open Source Insights），并追踪会话内文件与数据的来源以识别多步攻击，仅在必要环节选择性调用 AI 推理。
- **工作流体验**：常规操作静默放行，检测到的威胁自动阻断，高风险动作（如向陌生站点外传数据、删除未保存工作）暂停请求人工审批或直接拦截。
- **部署进展**：已在 Google 内部保护数千万次实时开发者操作；开始面向个人用户在 Google Antigravity 的 Auto 模式（先覆盖命令执行与网页链接访问）以及 Gemini App 代码执行中灰度推送。
- **评测数据（官方与第三方）**：
  - 面对使用外部开源攻击框架的对抗 Agent 直接攻击，攻击成功率比纯 AI 监控器低 **4 倍（4x fewer）**。
  - 在 Gray Swan AI 对基于 Gemini 3.8 Flash 的 Agent 所做的第三方评测中，叠加既有防护后成功提示注入减少近 **3 倍（nearly 3x fewer）**。
  - 在多智能体协同构造间接提示注入的自动化红队测试中，攻击成功率**减半**。
  - 在 Google 内部真实工作流中，近 **99%** 的正常操作无中断通过。

## 为何值得记

为自主 Agent 的执行期安全给出了清晰的工程范式——不把最终安全裁判权全部交给单个大模型监控器，而是代码规则 + 数据溯源 + 选择性 AI 推理的纵深防御。
