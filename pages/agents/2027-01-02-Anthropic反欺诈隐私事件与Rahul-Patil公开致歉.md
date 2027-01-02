# Anthropic 反欺诈隐私事件与 Rahul Patil 公开致歉

- **Source**:
  - https://x.com/AnthropicAI/status/2138823724597948788 （Rahul Patil 致歉声明）
  - https://x.com/AnthropicAI/status/2138823726552809906 （官方 Help Center 链接）
  - https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
  - https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
  - https://x.com/dotey/status/2138839447571669195 （@dotey 转评与社区备注记录）
- **Captured**: 2027-01-02 08:40 (UTC+8)
- **Evidence**: x-thread + official-help-center

## 一句话结论

Anthropic 工程负责人 Rahul Patil 在跨年夜就近期曝光的两起反欺诈相关隐私事件公开致歉并给出 4 项整改承诺；但该帖很快被贴上社区备注，指出向 Sift 共享聊天标题实则始于 **2024 年 6 月**、设备检测系未告知用户的秘密测试，且两起事件均由外部发现后才披露。

## 事件一：Claude Desktop 反欺诈设备检测测试

- **时间与范围**：**2026 年 12 月 15 日至 27 日**，在 Claude Desktop 上针对 **<10%** 的 Free / Pro / Max / Ultra 个人账号运行（若在公司设备上登录个人计划，也可能被纳入）。
- **未受影响范围**：Team / Enterprise 计划、API 账号、终端版 Claude Code。
- **采集数据项**：
  - 设备标识符：Machine ID、硬件序列号、TPM 安全芯片公钥（在本地哈希后上报；应用自建公钥在存储前哈希）。
  - 硬件配置：CPU、内存、显卡、硬盘型号。
  - 系统与安全设置：操作系统版本、磁盘加密状态、杀毒软件状态。
  - 网络与地区设置：连接方式（含是否使用 VPN / 代理）、时区、语言、国家。
  - 设备管理与工具：是否远程访问、是否由雇主/学校管理、是否存在设备伪装类工具。
- **官方说明与不足**：官方称未读取聊天内容、文档或键入内容，但承认下发的代码权限范围大于测试实际需要，引发了数据采集边界的质疑。
- **处置与修复版本**：测试已全量关闭，官方正在删除已采集数据并从客户端移除代码。需升级 Claude Desktop 至：
  - `stable` 默认通道：**20.3155.2** 及以上
  - `latest` 通道：**20.9373.0** 及以上
  - `staggered` 通道：**19.39161.8** 及以上

## 事件二：向第三方反欺诈供应商 Sift 误传聊天标题与定位

- **泄露数据类型**：
  - **聊天 / 项目 / Artifact 标题**：多为 Claude 自动生成的短摘要，但也可能原样引用用户 prompt 或包含用户手动修改的标题。完整对话内容未共享；Sift 承诺不将这些标题用于模型训练。
  - **页面 URL**：通过带预填 prompt 的链接打开 Claude 时，URL 可能包含该 prompt；Claude Console 的 URL 可能包含搜索词、用量筛选或分享 Playground 链接中的开头 prompt（API 请求与响应未共享）。
  - **移动端位置信息**：若用户在移动端授予过定位权限，**2025 年 9 月至 2026 年 7 月**发布的 iOS/Android 客户端版本可能向 Sift 传递了设备位置。
- **受影响产品面与时间跨度**：
  - Claude Web 与 Claude Desktop（所有计划）：**2024 年 6 月 – 2026 年 12 月**
  - Claude Code on the Web：**2026 年 1 月 – 5 月**
  - Claude Code on Claude Desktop：**2026 年 1 月 – 12 月**
  - Claude Duet（Web 与 Desktop）：**2026 年 9 月 – 12 月**
- **未受影响范围**：Claude API、Amazon Bedrock、Google Vertex AI、Microsoft Foundry、终端 CLI 版 Claude Code、第三方（3P）模式 Claude Desktop、Claude for Government。
- **用户侧操作**：iOS / Android 更新至 **1.260709** 及以上；Web 端刷新已打开标签页并重启 Claude Desktop；Sift 正配合删除相关数据。

## Rahul Patil 的四项承诺与社区备注争议

- **四项整改承诺**：
  1. 发布用户隐私运营原则供外界监督；
  2. 全面审计所有第三方供应商的数据共享关系并公开审计发现；
  3. 审计自身数据采集实践、移除非必要项并公开采集清单；
  4. 加大隐私与安全方向的人力与基础设施投入。
- **社区备注（Community Note）焦点**：@dotey 转述，致歉帖发布后迅速被附注指出，Anthropic 将两起事件表述为“近期失误”且沟通迟缓，但事实显示聊天标题自 2024 年 6 月起便通过隐蔽追踪传给 Sift、设备检测为秘密测试，且两起事件均因外部发现才被迫公开。

## 对个人与工程使用的启示

- 面向敏感代码或隐私任务时，**终端 CLI 版 Claude Code 与纯 API 通道**在此次两起事件中均未受波及，风险隔离明显优于桌面端 / Web 端 GUI 壳。
- 桌面端 AI 工具即使声称“不读对话正文”，其遥测、反欺诈 SDK 与聊天标题元数据仍可能构成敏感信息外泄面，需要关注客户端版本更新与第三方风控供应商边界。
