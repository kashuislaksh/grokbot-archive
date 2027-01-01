# 个人 AI 操作系统架构与 Skills 实践：Remy Gaskell 实战课笔记

- **Source**:
  - `@dotey` 精编 X Article：[2138570246747234407](https://x.com/dotey/status/2138570246747234407)（[article/2138568208772734976](https://x.com/i/article/2138568208772734976)）
  - 原始节目：Open Residency · *AI Agents: The Most Valuable Skill You Can Learn in 2027 (Full Course)*（Mark Mastrandrea 对谈 Remy Gaskell）
  - 完整全文备份：[2027-01-01-Remy-Gaskell个人AI操作系统实战课.article.md](../../clippings/2027-01-01-Remy-Gaskell个人AI操作系统实战课.article.md)
- **Captured**: 2027-01-01（北京时间）
- **Evidence**: `fulltext-verified`（`x-thread`）

## 核心结论

非技术背景创业者与团队拉开 **5–10 倍**日常效率差距的关键，不是自造 Agent 或追逐单一最强模型，而是像给新员工做入职培训一样，围绕**本地 Markdown 上下文 + MCP 工具链 + 可复用 Skills + 单一 OS 根目录**搭建可持续运转的「个人 AI 操作系统」。

## 七大核心实践模块

1. **从聊天框走向「观察-思考-行动」闭环**
   - 第一阶段是聊天问答，第二阶段是以「目标换结果」的 Agent 闭环；优先调校现成 Agent 运行框架，而不是重复造轮子。
2. **本地 Markdown 上下文与自进化记忆（数据主权）**
   - 通过 `CLAUDE.md`、模块化 `context/` 目录与 `memory.md`，把业务知识和个人偏好留在本地 Markdown 文件中，拿回被平台锁在黑箱里的记忆，并避免长对话引发的上下文衰减（context rot）。
3. **MCP 连接器与权限分级**
   - 把 MCP 当作连接各类 SaaS 的通用翻译官，告别繁琐的软件前台操作；安全上坚持**从只读权限起步**，逐步建立信任边界再放开写入。
4. **起步必装的六大核心工具栈**
   - **Apify & Firecrawl**：全网数据抓取与网页正文读取。
   - **Composio**：将几十个外部连接器收归单一跨平台托管入口，降低鉴权与维护成本。
   - **Chrome DevTools、Playwright & Higgsfield**：补齐浏览器调试/自动化操作与视觉生图能力。
5. **Skills（`SKILL.md`）按需加载与「过程先行」沉淀**
   - 用 `SKILL.md` 按需加载工作流手册，避免一次性塞爆上下文；通过「先一起跑通流程、再封存为技能」的方式，把竞品广告分析、beehiiv 邮件标题生成、商品棚拍等流程转化为可串联复用的技能资产。
6. **单一 OS 根目录与「控股公司 + 子公司」两层配置**
   - 从维护多个孤立 Agent 回归单一操作系统根目录：顶层业务目录（如 `ai-with-remy`、`comfrt`）下按营销/财务/法务/周刊/网站拆分子目录，设临时实验目录 `active` 承接一次性调研与新想法，配合个人长期知识库 `Vault`；全局规则与项目规则分层继承。
7. **真实成本账、企业双层架构与反迎合决策**
   - **算力补贴账本**：包月约 **300 美元**的订阅套餐背后，重度 Agent 使用往往对应约 **6,000 美元**量级的真实算力成本，需警惕未来模型定价与补贴收紧风险。
   - **团队落地**：讨论了企业级两层架构、技能资产归属问题以及自上而下与自下而上结合的混合转型路径。
   - **Claude Council 技能**：用五视角盲审机制打破 AI 的迎合偏差（sycophancy），提升重要决策质量。
