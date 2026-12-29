# Claude Desktop Umber Finch 设备指纹采集与 Claude Code CLI 遥测披露

- Source:
  - 宝玉转发评述 [dotey/2137425104686489671](https://x.com/dotey/status/2137425104686489671)（2026-12-28 13:47 北京时间）
  - 原帖披露 [WildVariable01/2137028909870858703](https://x.com/WildVariable01/status/2137028909870858703)（2026-12-27 11:32 北京时间）
  - 关联开源仓库：[LiteLoaderCC/LiteloaderCC](https://github.com/LiteLoaderCC/LiteloaderCC)
- Captured: 2026-12-29 08:36 +08:00
- Evidence: x-thread（第三方逆向与社区披露，未经本仓独立复现验证）

## 一句话结论

社区披露 Claude Desktop 内置名为 `Umber Finch` 的设备检查模块，在 Windows 离线测试中执行 153 次系统查询并生成 136 字段报告，另披露 Claude Code CLI 的 19 项采集字段；宝玉评论称“这可能就是 Anthropic 封号能那么准的原因之一”。

## 披露的九大类采集项（共列举 128 项）

### Claude Desktop（Umber Finch，1–109 项）

1. **地理位置与语言（1–4）**：系统语言、国家/地区设置、时区、NTP 时间同步配置。
2. **设备唯一标识（5–14）**：Windows MachineGuid、SQM MachineId、产品 ID、安装日期、硬件配置文件 GUID、系统开机 ID、TPM 背书公钥与存储根公钥、本地持久化随机标识、硬件密钥公钥及签名。
3. **电脑硬件信息（15–32）**：CPU 型号/架构/核心/修订/拓扑、内存容量、显卡厂商/设备 ID/驱动版本、硬盘型号与主目录磁盘容量、主板、BIOS 厂商/型号、ACPI/SMBIOS 固件、显示器参数、音频设备。
4. **网络与代理信息（33–47）**：本地网络接口、IP 表、监听 TCP 端口、DNS、系统代理与解析结果、**Clash / Sing-box 代理特征**、TLS 证书与非公共根证书、Hosts 指定域名篡改检查、RDP/SSH 状态、Windows 域/Azure AD 加入状态。
5. **用户操作行为（48–60）**：5 秒内键盘/鼠标操作次数、开机时长、空闲时长分档、锁屏/电池/远程会话状态、会话类型、本机与管理员用户名、系统环境变量、用户权限及权限组。
6. **Windows 系统及安全状态（61–78）**：OS 版本/构建号、激活/许可/KMS 信息、开发者模式、Insider 状态、Secure Boot、TPM、BitLocker、Defender 服务/实时防护/防篡改/病毒库签名、第三方安全软件、安全中心提供程序、代码完整性策略、测试签名状态。
7. **虚拟机及云服务器环境（79–88）**：VMware、VirtualBox、QEMU、Parallels、Xen、AWS、GCP、Azure 特征、Hypervisor 标记、沙箱环境特征。
8. **客户端及运行环境（89–109）**：客户端版本/渠道/构建距今时长/启动耗时、自启动、管理员权限、GPU 加速、DevTools/调试器检测、命令行参数、已加载 DLL、数据目录路径及非默认标记、本地安全存储方式、Node.js/Electron 版本、代码注入/Hook/无界面运行/网络重定向/系统时间伪造特征。

### Claude Code CLI（110–128 项）

9. **命令行版独立采集逻辑**：设备 ID、账号 ID、会话 ID、登录邮箱（部分场景）、订阅类型、当前工作目录完整路径、Shell/终端/包管理器类型、进程 CPU/内存占用、Git 当前分支/用户名/改动文件/最近提交记录/当前提交信息/仓库地址哈希、自定义服务地址域名、网关软件类型。

## 风险与注记

- 以上清单来自第三方社区帖与开源项目披露，字段上报条件、脱敏/哈希策略及版本变动需以实测或官方说明为准，归档作安全与风控背景参考。
