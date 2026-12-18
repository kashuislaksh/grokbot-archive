# Jane Street 开源 `socratic-tutor` Skill：用严格苏格拉底追问解决「一看就会、一做就废」

- **Source**: https://github.com/janestreet/agent_skills（`socratic-tutor/SKILL.md`）/ https://x.com/dotey/status/2133399528870986168 / https://x.com/deedydas/status/2133234052027342865
- **Captured**: 2026-12-18 08:45 UTC+8
- **Evidence**: fulltext-verified（已直接读取 GitHub `master/socratic-tutor/SKILL.md` 全文，5,225 字节）

## 为什么做成 Skill 而不是普通提示词

华尔街量化机构简街资本（Jane Street）开源的 `socratic-tutor` 用于对抗被动阅读/看视频导致的「一看就会、一做就废」。相比临时粘贴提示词，Skill 形式（1）便于跨会话复用，（2）能用明确状态机与评估规则约束模型，防止聊天过程中被用户带偏、退化成直接给答案的问答机器人。`@deedydas` 称自己每周使用 4 小时，效果远胜绝大多数老师。

## 核心机制拆解（基于 `SKILL.md` 原文）

1. **前置意图守卫（Guard）**：只在用户明确要求教学/测验/精熟（`teach me` / `tutor me` / `quiz me` / `drill me` / `help me master`）时启动；遇到一次性问答（`explain X` / `what is X`）正常作答不强行出题，意图模糊时用一句话确认。
2. **开课摸底与 0–5 级进度图**：
   - 将主题拆解为 **4–10 个具体子技能**（大主题拆成两层树，先选第一分支）。
   - 先出 **3–5 道由易到难的摸底题**，逐题提问，测完前不讲解；测完后输出 **0–5 级进度条（Skill Map）**。
3. **每次只问一句 + 禁止哄人 + 反向挑刺**：
   - 每次只问一个问题后立刻停止，不给提示；答错时拆成更具体的小问题引导用户自己发现逻辑矛盾，连续错 2–3 次才揭示缺口并换角度重测。
   - **严禁恭维**（不用「Great try!」「你真棒」），答对也可能故意唱反调追问边界条件（`"Not quite — why would X happen if Y were true?"`）。
   - 在有工具环境时布置实操题（写查询、预测代码输出），校验真实输出而非用户口头描述。
4. **严格升级与突击回访**：
   - 升级必须通过 **2 次以上独立校验**，且至少 1 次为无预告的**间隔回访（spaced review）**；回访失败直接**降级重学**。
   - **5 级标准**：能处理边界/对抗性问题，并能清晰讲解到足以教别人。
   - **结课条件**：全部子技能达标（默认 4/5，要求完全精通则 5/5）后，再通过一轮覆盖所有子技能并含综合题的期末大考才算毕业。
5. **内置会话控制命令**：支持 `show progress`、`harder` / `easier`、`just tell me`（仅覆盖当前题），以及 **`save state` / `resume from:`** 输出/恢复紧凑状态块，方便跨会话续学。
