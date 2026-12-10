# Matt Pocock `chief-of-staff` 技能精读（uehaj 日文笔记中译要点）

- 精读帖：[@uehaj](https://x.com/uehaj/status/2117595481346015405)（2026-11-03 20:31 北京时间；原文日文）
- 被引用：[@mattpocockuk](https://x.com/mattpocockuk/status/2117570433134313951)（2026-11-03 18:51 北京时间）——设想「本机长跑编排器（可用 /chief-of-staff）+ 沙箱 software factory」组合试验
- 热度（精读帖，2026-11-04 04:47 北京时间读取）：约 6.9k 浏览、71 赞、104 收藏、5 转发、0 回复、1 引用；被引 Matt 帖约 4.6 万浏览、350 赞、333 收藏
- 作者 uehaj 自述：AI 工程师（「君はAIを信じるか?」）；核对时约 1.5k 粉
- 技能集（文中提及，未打开仓库）：[mattpocock/skills](https://github.com/mattpocock/skills)，路径约 `in-progress` 下实验性技能；`disable-model-invocation: true`（不自动触发，需显式调用）
- 日文原文全文：clippings/2026-11-04-uehaj-mattpocockskills「chief-of-staff」精读.article.md
- 性质：第三方精读摘要，非官方文档；技能是否仍在 `in-progress`、命令是否可用均未独立核实

## 一句话
把主编排器设成「首席参谋 / DRI」：实活全派给干净上下文的子代理，跨会话记忆用**只追加历史的 Markdown wiki**，并在每件事上同时追求「把 Agent 的工作环境变好」。

## 角色设定
- 主 Agent = chief of staff = 目标直接责任人（DRI）
- 始终并行两线：**战术**（眼前任务怎么干完）与**战略**（怎么改环境，让下一任务更容易成功）

## 子代理运营
- 实作业一律委派，保护主会话上下文
- 后台跑子代理，同时继续跟用户对话
- 子代理每次**全新上下文启动（不 fork）**
- 交接尽量少：用调查笔记、commit、wiki 页等「上下文指针」传递

## Wiki 长期记忆
- 跨会话 Markdown wiki：`index.md` + 一题一页
- 已有共享 wiki 优先；否则与用户约定位置
- 三操作：**Ingest / Query / Lint**；Lint 建议定期调度

## 「写历史，不写当下」
- 每条主张带日期
- 谈代码时写明「哪仓、哪次 commit 时点」
- 禁止「现在是……」；变更时不改旧文，标 **superseded** 再追记新条  
  → uehaj 评：这是对「wiki 追不上代码变化」的干脆解法

## 与其它技能联动
- 约 1/5 子代理会话做 **retro**（优先失败案例），改进项自行判断执行
- 大活流水线：**to-spec → to-tickets → implement-spec**

## 战略：环境改善（pit of success）
- 任何工作先问：怎么改善 Agent 环境？
- 用强约束 API、强制正确的 lint、`CODING_STANDARDS.md` 铺「成功陷阱」
- 给日志、测试 DB、浏览器等数据源
- **禁止 workaround**；偏离规约须先于功能开发修好
- 甚至要求：把用户每条消息都当环境改善线索

## 安装（帖文所写，未实测）
```bash
npx skills add mattpocock/skills --skill chief-of-staff
# Claude Code:
# /plugin marketplace add mattpocock/skills
```
因会相对路径引用 retro / to-spec 等，**整包装入**比单拷一个 skill 更稳。

## 对用户的启发
- 与 [2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md](2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md) 同属「编排器 + 分工人手/模型」：卡兹克偏事件中台与飞书批奏折；chief-of-staff 偏**单会话内**子代理分业 + wiki 历史记忆 + 环境自举。
- 与 [2026-10-28-Agent使用实践清单.md](../2026-10-28-Agent使用实践清单.md)、[2026-10-23-yetone-Magpie三条loop自动化维护开源项目.md](2026-10-23-yetone-Magpie三条loop自动化维护开源项目.md) 可对照：都强调 loop / retro / 标准文档，chief-of-staff 把「环境改善」升成主 Agent 常驻职责。
- 与 [2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md](2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md)、[2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md](2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md) 同属 `npx skills add …` 生态；若引入 Grok Bot / Claude Code，可试「主控 = chief-of-staff 风格 + archive 当 wiki」。
- Matt 原帖试验配方：本机长跑编排器 ↔ CLI 打 software factory（沙箱实现者 / 探索），人只说自然语言——可与本地 box / cloud agent 分工对照。

## 相关笔记
- [2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md](2026-11-04-卡兹克：折腾1年的Agent自动化系统事件中台+多模型分工+本地CI.md)
- [2026-10-28-Agent使用实践清单.md](../2026-10-28-Agent使用实践清单.md)
- [2026-10-23-yetone-Magpie三条loop自动化维护开源项目.md](2026-10-23-yetone-Magpie三条loop自动化维护开源项目.md)
- [2026-11-02-DeepSeek-Harness「Super-agent」架构.md](2026-11-02-DeepSeek-Harness「Super-agent」架构.md)
- [2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md](2026-10-22-Agent-Skills捐赠开放标准，希望Claude-Code读.md)
- [2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md](2026-11-01-Stageshow让Agent做“假产品UI”插图动效的SkillBenji.md)
