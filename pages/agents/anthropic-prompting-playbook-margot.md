# Anthropic《The prompting playbook》：公开演讲，不是内部录屏

- 入口帖：[@huxlab](https://x.com/huxlab/status/2115621902958170125)（2026-10-29 ≈09:49 北京时间），自称「Anthropic 朋友年薪 150 万、内部录屏原本不公开」，并提炼 5 条规则
- 真实来源：Margot van Laar（Anthropic Member of Technical Staff / Applied AI，伦敦）在 **Code w/ Claude · London 2026-05-19** 的公开场
- 官方场次页：[claude.com/.../ldn-the-prompting-playbook](https://claude.com/code-with-claude/session/ldn-the-prompting-playbook)（16:50–17:35）
- 官方 YouTube（Claude 频道）：[The prompting playbook](https://www.youtube.com/watch?v=G2B0YWuJUgI)（约 33:49 / 2029s，约 2026-05-22 上架）
- Hux 帖内视频：约 33:24 / 2004s，片头片尾掌声/音乐被剪；画面有 Code w/ Claude 舞台、「The prompting playbook」标题页、讲者名 Margot van Laar，并硬烧英中双语字幕——**不是内部会议录屏**
- B 站镜像（标题吻合；本机抓取遇 412，时长未在此二次核验）：[BV12mGx6JEfW](https://www.bilibili.com/video/BV12mGx6JEfW/)
- 字幕/文稿（私有仓）：`transcripts/prompting-playbook-margot-van-laar.srt`（ASR）、`.asr.md`、`.cleaned.md`（分章精修）、`.txt`；box 副本 `/workspace/huxlab-video/`；store `/cursor/stores/.../transcripts/`
- Captured for: local Workbuddy / Loci archive · Date: 2026-10-29

## 一句话

这是 Anthropic 在 Code w/ Claude 公开讲的「提示词实战手册」：用 eval 驱动，先做提示词卫生，再逐个修失败模式；能力缺口给工具，权衡给两端，复杂任务拆成 Generate→Evaluate→Repair。Hux 的「内部录屏 / 年薪 150 万」是营销包装。

## 演讲结构（带时间戳，对齐官方约 33–34 分钟版）

| 时间 | 内容 |
| --- | --- |
| 0:00–0:20 | 片头音乐/掌声（Hux 版基本剪掉） |
| 0:20–2:52 | 开场；两个场景：生产提示词迁移变差 / 从零做 agent |
| 2:52–3:53 | 先做 eval：区分「行为可调」vs「能力不够、提示词救不了」 |
| 3:53–7:24 | Eval 三类：控制 / 边缘 / 能力边界；案例 Meridian Mobile 客服 bot 五测 |
| 7:24–13:30 | 先做卫生：删假人设与网页粘贴垃圾；用 XML 拆 role/guidelines/policy/tone；输出契约 + stop sequence |
| 13:30–17:07 | 失败 1 热点流量：旧防御补丁导致隐瞒已知账户信息 |
| 17:07–20:18 | 失败 2 按比例计费：喊「务必算准」没用 → 给 `calculate_proration` 工具 |
| 20:18–23:29 | 失败 3 账单争议：只写升级成本 → 两边权衡后才会正确升级 |
| 23:29–32:17 | 场景 2 排班 agent；比 Sonnet/Opus/thinking/加长提示词；**Generate→Evaluate→Repair** 胜出 |
| 32:17–33:48 | 收束与致谢 |

## 关键要点（客观）

1. **没有 eval，改提示词就是赌博。** 控制用例保底、边缘用例防回归、边界用例测升级/拒答。
2. **先卫生再治病。** XML 分块；读提示词时分不清 policy / guidelines / data，模型也会乱。删旧模型补丁、网页粘贴噪音、假人设。
3. **指令不会凭空加能力。** 「务必算准」不如工具调用；复杂算/查/外呼交给 tool。
4. **权衡要给两端。** 只说升级贵，模型会过度避险；同时写错处理的退款与信任损失，聪明模型才会自己权衡。
5. **复杂任务拆流水线。** 一个巨型提示词不如 Generate→Evaluate→Repair（或 classify-then-act / plan-then-execute）；循环里还能在运行时注入软约束。
6. **从零做 agent：** 最小提示词起步 → eval 找失败 → 只为失败加结构（少写禁令清单）→ 可拆就多提示词。

## Hux 提炼的 5 条 vs 演讲本身

| Hux 说法 | 演讲里有没有 | 备注 |
| --- | --- | --- |
| 用 XML 隔离语义块 | 有 | 卫生环节核心演示 |
| 定期清旧模型防御补丁 | 有 | 热点流量「never give wrong info」案例 |
| 指令无法赋予能力，复杂运算给 Tool Calling | 有 | 按比例计费案例，原话级结论 |
| 业务权衡要给博弈两端 | 有 | 账单升级 ~$8 vs 退款+信任 |
| Generate–Evaluate–Repair 取代巨型提示词；token/延迟腰斩 | 有框架；「腰斩」是夸张 | 排班 demo：相对「加长提示词」更省、更稳；相对 Opus+thinking 也更划算；演讲未给统一「减半」数字 |
| 「内部录屏、原本不公开」 | **不成立** | 官方场次页 + Claude YouTube 公开上传；Hux 视频自带大会 branding |
| 「年薪 150 万美元的朋友」 | **无法核实** | 典型引流话术；讲者是公开署名的 Margot van Laar |

## 字幕说明

- Hux 视频硬烧 **英+中** 字幕（黄英 / 白中）。
- 本仓 ASR：`faster-whisper small`（CPU int8）对 Hux 音频转写，语言 en，约 521 段；质量可读，偶有专有名口误（如 agentic→agenting）。
- 另存 `.cleaned.md`：按官方章节整理的英文精修稿，便于通读。
- YouTube 官方字幕因本机 yt-dlp 触发 bot/429 未能拉取；有 cookie 时可再抓 `--write-subs`。

## 关键词

Anthropic, Code w/ Claude, Margot van Laar, prompting playbook, eval, XML tags, tool calling, generate-evaluate-repair, Hux, 字幕
