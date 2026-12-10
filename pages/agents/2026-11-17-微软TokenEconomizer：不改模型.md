# 微软 TokenEconomizer：不改模型，用仓库经验给编程 Agent 省 token

- Source: [TokenEconomizer: Learning from Experience to Make AI Coding Agents More Efficient](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)（Microsoft Research 博客，2026-11-16）；论文页 [TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://www.microsoft.com/en-us/research/publication/tokeneconomizer-experience-driven-black-box-cost-control-for-coding-agents/)（标注 October 2026）；项目页 [tokeneconomizer.github.io](https://tokeneconomizer.github.io/)；开源仓 [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer)（本批已打开仓库页，页面信息很少，未继续翻文件）
- Captured: 2026-11-17 每日科研简报
- Confidence: 费用降幅、仓库覆盖与机制描述已与打开的博客正文核对；博客作者列表与论文页略有出入（论文页另列 Charlotte Siska、Acar Tamersoy，并把 Chandan Singh 写作 Chinmay Singh）。论文页有 arXiv 入口，本批未取得具体 arXiv 编号，未打开 PDF。

## 一句话

TokenEconomizer 是一个外挂控制器：不改编程 Agent 及其底层模型，只根据同一仓库里已经完成的 session，注入微技能、裁掉很少用的工具，并在反复失败时介入。博客写，在 277 个 SWE-Bench 任务、五种 Agent–模型组合上，平均费用下降 **18.4–30.9%**，且 30 个「仓库 × 组合」全部更便宜。

## 机制

作者先在 SWE-Bench 上对 Claude Code 连续跑了某仓库的 60 个任务，看到三类反复浪费：仓库内已完成至少 5 个任务后，**30%** 的工具调用重复了更早任务里的动作（跨仓库重复只有 7%）；每轮带着 **23** 个工具描述，其中 **16** 个从未被调用；失败的 **17%** 任务占了 **32%** 的花费。他们还试过三种固定策略的开源插件，有的仓库更省、有的更贵，因此主张费用控制必须适应仓库，而不是到处用同一套策略。

插件在每次 session 结束后读日志、更新对该仓库的认识，再通过 Agent 已有接口起作用：

- **Micro-skills**：跨 session 提炼一行笔记，需多次确认后才写入起始上下文，后续证据矛盾则撤回。
- **Tool pruning**：按历史判断不太会用的工具先拿掉，命令执行与文件编辑等核心工具始终保留，需要时可恢复。
- **Failure-loop intervention**：由 judge 模型判断是卡住还是仍在进展；若卡住，给一条改换思路的短提示。开源插件里，若提示后仍卡住，会提醒开发者，而不是自行中止。

博客写，上报的节省已经计入 TokenEconomizer 自身的模型调用费用。项目页补充：它把 Agent 当黑盒，只动指令前缀、已加载工具和实时事件流。

## 数字与限定

评测从零历史起步，覆盖 6 个仓库、277 个 SWE-Bench 任务、五种编程 Agent 与模型组合。平均费用降 **18.4–30.9%**；「在全部 30 个仓库–组合里都最省、且没有性能损失」。同一段图注写：Pass@1 在五组中的 **四组**上升。节省随经验累积：前期任务可能更贵，但用 Claude Code 时，每个仓库在第 **6** 个任务时累计费用已低于默认。三个机制单独都有贡献，合在一起降幅最大。

迁移：顺序 Web 开发（Web-Bench）费用低 **16.0–21.2%**；安全审计（每项任务都是新仓库）低 **6.4–19.6%**。博客把降低模型 reasoning effort 当作对照：省得差不多或更多，但成功率明显下降。

项目页写明可用于 Claude Code、Codex、GitHub Copilot CLI 和 Pi。博客还写：插件不必自备 API key，学到的内容留在开发者本机。

## 相关归档

- 本批日报：[research-daily-2026-11-17.md](../../briefs/daily/2026-11-17-research.md)
