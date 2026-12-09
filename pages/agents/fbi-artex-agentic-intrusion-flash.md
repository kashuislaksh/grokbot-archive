# FBI 就 ARTEX 发出 FLASH：用 agentic 平台把入侵自动化到「机器速度」

- Source: [@dotey RT](https://x.com/dotey/status/2121750143120842772)（2026-11-15 07:40 北京时间）转发 [@mtrainier2020](https://x.com/mtrainier2020/status/2121694663837151311)，原帖引用 [@FBICyberBranch](https://x.com/FBICyberBranch/status/2121317398305186287)
- 官方 FLASH（TLP:CLEAR）：[FLASH-20261113-001，2026-11-13，Threat Overview of ARTEX Autonomous Penetration Testing Framework](https://www.ic3.gov/CSA/2026/261113.pdf)（本批已打开 PDF；下文数字和定性均与 FLASH 或下面两篇微软博客核对，不收录 IoC、狩猎查询或攻击步骤）
- 微软（FLASH 脚注 2、10 引用）：
  - [AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)（2026-10-21，Storm-0940 / ConnectWise，本批已打开）
  - [ARTEX abuse expands as cybercriminals target financial sector](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/)（2026-11-06，Storm-3358 / 金融行业，本批已打开）
- Captured: 2026-11-15 08:30 SGT @dotey 早批
- Confidence: FLASH 摘要、微软对 Storm-0940 和 Storm-3358 的定性，以及文中出现的规模数字，已与原文核对。转发帖里还有一些 FLASH / 微软文中没有写明的情节（例如「国内业余开发者」「大学生攻入韩国银行」），本篇不采用。这是防御向的情况通报，不是工具说明书。

## 一句话

2026-11-13，FBI Cyber Branch 发布 FLASH-20261113-001，警告威胁行为者把开源、由大模型驱动的 agentic 平台 **ARTEX** 武器化，用来按机器速度自动完成入侵的多个阶段。FBI 写：至少从 2026 年 8 月起，已有多种恶意行为者用它打过全球多个行业；有的入侵从最初锁定目标到拿到特权访问不到 3 小时。原作者已在 10 月 8 日撤掉 GitHub 仓库，但分支、镜像和商业版仍在，11 月初还有研究者看到 1,600 多个公网暴露的控制台。

## 官方写了哪些规模数字（分开记，避免把两场活动混成一件）

FLASH 摘要里点名的两场「值得注意的活动」是：

- 韩国金融机构、出于财务动机的攻击，约 **67,000** 人的个人信息被窃取（FLASH 脚注指向 CrowdStrike、Zscaler、CERT-EU 等，本批未再打开这些原文）。
- 影响 ConnectWise Cloud Backup 客户的供应链事件，进而能触及 **2,250 个以上**下游租户（FLASH 脚注 2 指向微软 10-21 文）。

微软 10-21 文把 ConnectWise 相关活动归给 **Storm-0940**（其措辞是 China-state aligned，活跃于 2021 年以来、以窃密为目的）。关键表述是：

- 早在 2026 年 9 月，该行为者就用 ARTEX 对全球数百个组织做自动化攻击，行业面很宽（航空航天与国防、汽车、化工、能源、金融、政府、法律、制造、媒体、军方、半导体、软件、科技、智库与非营利等）。
- 多起 ARTEX 驱动的攻击拿到了云基础设施的特权访问，其中有多次从最初锁定到特权访问**不到 3 小时**。
- 微软评估，近期披露的 ConnectWise 多租户应用供应链事件由 Storm-0940 负责。在拿到多个 ConnectWise 云应用身份之后，行为者用 ARTEX **尝试登录 2,250 个以上租户**。微软写明：这不是微软公司自身系统、产品或服务被攻破。
- 另有一场大规模口令喷洒：遥测记录到 **15.1 万次以上**失败登录，峰值出现在 **10 月 11 日，每分钟 2,900 次失败**，其中超过 11.1 万次失败集中在单日。这组 2,900/分钟的数字属于这场失败登录高峰，不宜直接写成「ConnectWise 事件就是每分钟 2,900 次登录」。

微软 11-06 文则写的是另一组活动：**Storm-3358**（微软称其为以柬埔寨为基地、主要打东南亚金融机构、也打少量全球大型金融机构的入侵集群）在 2026 年 10 月用 ARTEX 针对金融行业。不要把 Storm-0940 和 Storm-3358 合成同一个「中国黑客团队」。

## 对工具本身，FLASH 只需要记住这些边界

FLASH 把 ARTEX 写成用 Go 写的自主多代理渗透测试平台：把自然语言里的高层目标交给专门的 agent 去执行，本身不内置模型，而是接入外部大模型。它写原开发者标识为 “Autumn-27”，2026 年 7 月在 GitHub 发布，约 10 周内星标估计到 1,500–2,000；开发者声称用于授权范围内的安全测试，并在滥用曝光后于 **2026-10-08** 下架仓库。随后仍有社区 fork、本地化改写、归档副本和商业版（ARTEX PRO）。11 月初研究者识别出 1,600 多个公网暴露的控制台，防火墙后的部署可能更多。

本篇不记录具体利用手法、IoC 或操作步骤。需要这些防御细节时，直接看 FLASH 和微软原文。

## FBI 建议里可执行的高层动作

FLASH 的 Recommendations 按「立刻要做的事」写，大意是：

- **缩小对外暴露面**：盘点所有面向互联网的应用，尤其是容易被忽略的周边系统（伙伴/供应商门户、移动后端、内部员工应用、销售支持、遗留服务、第三方集成、各业务线自己搭的应用）；把云管理、设备管理、发布接口、备份平台等敏感入口限制在受信任网络或专用管理路径；能放到 Zero Trust 访问后面的就不要直接挂公网。
- **收紧身份**：对多租户应用权限做最小特权；审查曾经或正在授权受影响 ConnectWise 应用的每个 Microsoft 365 租户（按应用 ID 搜，不要只搜显示名），即使集成已经停用；把成功和失败的服务主体登录分开看，不要只核对厂商公布的 IP；从至少 **2026-10-01** 起回顾与 ConnectWise 相关的活动。
- **给高影响业务 API 加护栏**：速率限制、收件人/交易阈值、对「单次会话里连续查询或读取异常多条记录」告警。
- **先留证据再处置**：保留 Entra 登录与审计、Purview Audit、SIEM 等；确认可疑后再由授权人员撤销非法凭证和授权；在 ConnectWise 给出正式恢复说明前保持相关连接停用，不要把「删除企业应用」当成第一反应，以免毁掉配置和证据。

FBI 还请机构通过当地分局或 [ic3.gov](https://www.ic3.gov) 报告可疑活动。FLASH 标记为 TLP:CLEAR，可无限制分享。

## 为何值得记

这是「开源 agent 框架被拿去自动打真实组织」从厂商博客升级成联邦调查局 FLASH 的一次。对做 Agent 产品的人，它提醒的是：同一套「自然语言目标 → 工具循环」既可缩短授权测试，也会压缩防御窗口；权限代理、批准卡、出站约束这些 always-on 设计，在这里不再只是产品体验问题。数字请用官方文本，不要用转发帖里被合并过的版本。

## 关键词

ARTEX, FBI FLASH-20261113-001, Storm-0940, Storm-3358, ConnectWise, always-on agent risk
