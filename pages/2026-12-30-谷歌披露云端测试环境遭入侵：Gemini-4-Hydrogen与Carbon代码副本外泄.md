# 谷歌披露云端测试环境遭入侵：Gemini 4 Hydrogen 与 Carbon 代码副本外泄

- **Source**:
  - Google 官方安全博客：https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/ （Heather Adkins & Chris Betz，2026-12-29）
  - Alphabet SEC Form 8-K（Item 1.05）：https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm （2026-12-29 提交，事件日期 2026-12-24）
  - @dotey 帖子：https://x.com/dotey/status/2137993430240219217
- **Captured**: 2026-12-30 (Asia/Shanghai)
- **Evidence**: fulltext-verified + x-thread

## 一句话结论

2026 年 12 月 29 日，Google 博客与母公司 Alphabet 提交给 SEC 的 Form 8-K（Item 1.05 重大网络安全事件）同步披露：12 月 24–25 日，外部攻击者利用涉及员工凭证的漏洞入侵了托管 Gemini 模型的独立云端测试环境，拷走了 **Gemini 4 Hydrogen** 与 **Gemini 4 Carbon** 两个已广泛可用版本的代码副本。

## 官方披露的核心事实（核对博客与 8-K 原文）

- **入侵时间与入口**：2026 年 12 月 24 日与 25 日；攻击者利用「涉及员工凭证的漏洞（a vulnerability involving an employee credential）」，进入一个独立的云端测试环境（standalone cloud testing environment）。
- **受损资产**：获取了两个已广泛可用 AI 模型版本——**Gemini 4 Hydrogen** 与 **Gemini 4 Carbon**——的代码副本（copies of code from versions of two widely available AI models）。
- **未受损与处置声明**：
  - 安全团队已阻断攻击者对该测试环境的访问，并与执法机构合作调查及追查攻击者身份。
  - **无迹象表明**存在模型篡改、内部人员合谋，或对客户数据、用户数据、训练数据的未授权访问。
  - **无迹象表明**攻击者接触了其他模型——包括未发布的下一代模型；产品与业务正常运行。
- **行业背景表态**：Google 安全负责人（Heather Adkins、Chris Betz）指出，近期针对 Google 及其他 AI 公司窃取、蒸馏或外泄模型代码的攻击活动增多，Google 正结合自动化检测、反蒸馏采样（anti-distillation sampling）、快速账号封禁以及 Secure AI Framework（SAIF）分层防御应对。

## 关键观察点（@dotey 提示）

- **「模型权重是否泄露」未正面提及**：无论是 Google 官方博客还是 Alphabet 的 SEC 8-K 原文，通篇仅使用「copies of code（代码副本）」措辞，**未出现 "weights"（权重）字样**——既未承认权重泄露，也未明文排除权重泄露。后续需关注官方或执法调查是否有补充说明。
