# Addy Osmani：Agent 干活时如何保住批判性思维（三种新债务）

- 中文摘要：[@mylifcc / lifcc](https://x.com/mylifcc/status/2117534221283606608)（2026-11-03 16:27 北京时间）；核对时约 1.8 万粉，自称 Claude Code / Codex / Agentic engineering 用户
- 原文长文：[@addyosmani](https://x.com/addyosmani/status/2117512471930167377)《Critical thinking when agents do the work》（2026-11-03 15:01 北京时间）；前 Chrome 工程主管、现 Claude Code 相关核心成员（帖文/摘要口径）
- 热度（2026-11-04 04:54 北京时间读取）：摘要帖约 6.1 万浏览、509 赞、622 收藏、74 转发；Addy 原文约 **82.5 万**浏览、6286 赞、1.37 万收藏、860 转发
- 全文存档：transcripts/addy-osmani-critical-thinking-agents.article.md
- 性质：工具内部人倡议「多 Agent 并行可以、但要把批判性思维写进日常」；文中概念多指向作者既有博客/Substack 与他人论文，外链未逐一打开核实

## 核心论点（摘要帖 + 原文）
作者**非常推崇**并行多 Agent，并不主张少用。反直觉点：模型越强、低级错误越少、输出越通顺「大多正确」，提问到答案的思考空档被压到几秒——体验太顺，人反而最容易放松警惕。你仍只有一双眼睛看输出；批判性思维必须**主动排进日程**，默认不会发生。

## 三种新「债」（mylifcc 归纳；原文亦展开）
| 债 | 含义 |
|---|---|
| **Cognitive Debt（认知债务）** | 产出很多，理解没有同步积累；常在「系统心理模型不存在」时才暴露（Storey 谈团队共享系统理论侵蚀） |
| **Comprehension Debt（理解债务）** | 代码能跑、测试绿，但开发者越来越不懂实现（Jeremy Twei 用语；作者另有专文） |
| **Intent Debt（意图债务）** | Agent 替你做了大量产品/设计决策，原始目标、约束、理由没人真正写清——**别人替不了你还** |

收束句（摘要）：当 Agent 一天能写出过去一个团队一个月的代码时，关键能力可能不再是写码速度，而是**能否证明这些代码值得上线**。

## 卸载光谱：Offloading → Deferral → Surrender
- **认知卸载**：委派任务，但仍对结果负责（作者全天都在做，也建议你做）
- **推迟/ deferral**：工具输出变成你的新输入，结果不再是「假说」
- **认知投降（cognitive surrender）**：Wharton 的 Steven Shaw & Gideon Nave 用语——AI 输出悄悄变成「你的」，不再想检查；逐步滑入：认真读 → 扫一眼 → 只看骨架 → 被人问到某行却连 Agent 帮忙也解释不清

赌注低可全权委派（作者例：选录课酒店）；关乎钱、孩子职业、以及工作上「建什么 / 影响谁 / 能否上线」——推理权要留在人这边。无法维持整仓心智模型没关系（Claude Code 团队也是按需让 Claude 解释切片）；关键是**知道自己缺哪块，并能局部重建**。

## 自问清单（原文「新版」）
1. 提问前有没有先立假说？（哪怕是烂猜；否则易被漂亮回答锁死想象。完全没方向时可做 Thariq 的 **blind spot pass**：把已知交给模型找 unknown unknowns）
2. 是请它**帮我思考**，还是**替我思考**？两者都行，但要自知。
3. 要错的话，哪些条件必须为真？去做可执行检验，别迷信模型自评置信度。
4. 有没有从另一角度听反方？（可让不同模型唱反调）
5. 敢不敢在「以后要维护的人」面前为这答案下注？（可问责底线）
6. 我不再练习的是什么？放弃可以，但要有意为之。

## 验证习惯（瓶颈：从写码 → 确认你是对的）
- 给 Agent **可自跑的验证手段**（E2E / property / 真机交互）——Boris Cherny：「给 Claude 一种验证自己工作的方式」
- 也可「投降式验证」：只问「是不是变绿了」。绿测只证明一个属性；与功能同错的测试也会绿 → **每条绿勾：写明检了什么、没检什么**
- 事先定义「verified」（测试过、截图、日志/trace）；看总结前先看命令与输出
- 新鲜上下文子代理自检；收尾常问「Did I miss anything?」
- 瑞士奶酪式经验法则（Claude Code 团队 code review）：**说不出检查会漏什么，就别快速批准，要真审**
- 非代码同样：抽查源文档与关键数字

## 编排税与注意力
**Orchestration tax**：Agent 产出量 vs 你愿意署名背书量的缺口。堆得比你审得快时，再开一会话没用——收紧检查或减速。产出超过你能站台的量 = 你在**希望**，不是在审。

读 600 行 PR 时：当「不是 AI 写的」来读；再问 Agent **列决策与假设**；随机考自己几行；长会话可「写变更报告 + 文末测验，满分才 merge」。

## Prompt = 批判性思维技能
人的心智模型移到**前端（任务描述）与后端（审输出）**。含糊请求不会被同事顶回来，Agent 会补洞交「看起来做完了」的东西——这就是 Intent Debt。用自己的话写 brief（受众、out-of-scope、DoD）；第二轮改还不行就重写 prompt，别微调。协作循环（Andy Clark）：互相放大心智模型；可让 Agent 采访你不懂之处。别让第三跳 Agent 只吃上一跳摘要。排版精美不再是质量信号——**不愿署自己名就不发出去**；不达标原因写入共享 config / hook / 测试，品味才复利。

## 监督悖论与日常校准
Anthropic 研究点名：**监督 Claude 需要的正是可能因过度用 AI 而萎缩的编码技能**。可卸载劳动与大量审计，**不能卸载问责**。更好的模型也解不了：建什么、值不值得、影响谁、愿意牺牲什么。

日常：每周无 Agent 写一点或做一件「忘了会很惨」的事（校准）；每月列出停做的事并决定哪些可永久放下；「如果 AI 不存在你会有多迷路？」把「认真检查机器」排进日程当真实工时。

## 带走的习惯（原文收束）
有意设计测验/采访/证据；诚实标光谱位置；先假说；绿勾问检了/没检什么；先看命令输出再看总结；追问替你做的决策；打磨 prompt；设署名门槛；题目前写预期、结束后写一条它没检查的点。

## 对用户的启发
- 与 [claude-code-swiss-cheese-review.md](claude-code-swiss-cheese-review.md) 同一作者线：那边偏审码叠层，这边升维到**认知/理解/意图债务 + 编排税**。
- 与 [mattpocock-chief-of-staff-skill.md](mattpocock-chief-of-staff-skill.md)、[khazix-agent-automation-system-1yr.md](khazix-agent-automation-system-1yr.md) 对照：多 Agent 并行要配「验证环 + 人侧假说/署名门槛」，否则只是加快堆积债务。
- 落地到 Grok Bot / 本地归档：sources 与笔记本身可当「历史型理解」；对 Agent 产出坚持「先证据后总结」「列决策与假设」「绿测写明未覆盖属性」。

## 相关笔记
- [claude-code-swiss-cheese-review.md](claude-code-swiss-cheese-review.md)
- [mattpocock-chief-of-staff-skill.md](mattpocock-chief-of-staff-skill.md)
- [khazix-agent-automation-system-1yr.md](khazix-agent-automation-system-1yr.md)
- [dotey-multi-loop-agent-manager.md](dotey-multi-loop-agent-manager.md)
- [agent-usage-practice-checklist.md](../agent-usage-practice-checklist.md)

## 传播补记（2026-11-09 用户手动再归档）

- 用户再次提交原文链接 [2117512471930167377](https://x.com/addyosmani/status/2117512471930167377)；**不另建笔记**，挂本篇。
- 热度更新（2026-11-09 04:16 北京时间读取）：约 **532 万**浏览、20367 赞、49662 收藏、3160 转发、589 回复、972 引用（相对 2026-11-04 读取的约 82.5 万浏览 / 6286 赞明显继续扩散）。
- 同作者后续长文《Your coding agents made you a manager》见 [addy-osmani-coding-agents-made-you-manager.md](addy-osmani-coding-agents-made-you-manager.md)。
