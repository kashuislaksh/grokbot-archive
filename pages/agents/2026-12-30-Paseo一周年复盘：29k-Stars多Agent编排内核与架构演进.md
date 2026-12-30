# Paseo 一周年复盘：29k+ Stars 多 Agent 编排内核与架构演进

- **Source**:
  - 官方一周年博文：https://paseo.sh/blog/first-year-of-paseo （Mo Boudra，2026-12-29）
  - GitHub 仓库：https://github.com/getpaseo/paseo
  - 作者发帖：https://x.com/moboudra/status/2137918700288159807
  - @dotey 推荐：https://x.com/dotey/status/2137948729605075168
- **Captured**: 2026-12-30 (Asia/Shanghai)
- **Evidence**: fulltext-verified + x-thread

## 一句话结论

Paseo 最初只是作者 Mo Boudra 在 2025 年 9 月为散步时用手机和 Agent 对话写的小工具，开源一年后已成长为 **29,000+ GitHub Stars、~38,000 并发 Daemon** 的多 Agent 编排基础设施。@dotey 明确表示自己最早在 **BaoCut** 中加入多 Agent 支持、直接调用系统本地 Agent 就是借鉴的 Paseo，评价其「轻量简洁、设计合理，非常适合二次开发或复用内核做自己的 Agent 编排 App」。

## 一周年核心数据（截至 2026-12-29）

- **GitHub Stars**：29,000+，**贡献者**：360+
- **社区插件**：1,200+（不含企业内部私有插件）
- **在线规模**：官方 opt-in Relay 上约 **38,000 并发 Daemon**；移动端（iOS + Android）约 **35,000 MAU**
- **分发量**：GitHub Releases 约 **200 万次**下载；npm 包 `@getpaseo/cli` 下载量超 **70 万次**
- **团队与模式**：目前仍主要由作者一人（借助 Agents 与社区贡献者）全职维护，靠个人/企业赞助与 Paseo Cloud 订阅实现独立可持续。

## 2027 架构与路线图五大方向

1. **保持核心极小（Keeping core small）+ 押注插件生态**
   - 拒绝把流行形态（如各种 Bot 编排）硬塞进核心；真正难且脏活累活是远程连接、端到端加密、多端适配、多 Harness 兼容以及跟上模型/工具链变化。
   - 目标是让底座足够稳固、可组合，使开发者「在 Paseo 上写个插件」比「自己 vibe-code 一个 App 或维护 fork」更省事；甚至可直接在 Paseo 内让 Agent 帮你写侧边栏、评审队列、主题和内部工具插件。
2. **原生化与性能提速（Going Native）**
   - 解决同时跑近百个 Agent 时的卡顿与内存占用：实验性推出 **原生 GPUI + V8 桌面客户端**（macOS/Linux nightly 已可下载），不依赖 DOM API 的现有插件可零修改运行。
   - Daemon 侧转向 **Bun AOT 编译**，显著提升性能并降低内存占用。
3. **Daemon 即基础设施（The daemon as infrastructure）**
   - 从第一天起就是 Client/Server 架构，配套 CLI、编排 MCP 与 SDK，UI 能做的几乎都能通过 CLI/SDK 驱动。
   - 社区已基于同一 Daemon 做出 TUI、Apple Watch、Stream Deck、Neovim、桌面硬件小屏及多个 Rust/Swift 原生客户端；企业则将其部署在 devcontainers、Kubernetes、云 VM 中，以编程方式配置插件、账号与工作流。
4. **多人协作（Multiplayer）**
   - Paseo 0.23 已上线首个实验版：本地、仅限邀请的访问控制密钥（无需云账号）、基础权限与消息归属标识（多人共用同一 Agent 时能看清是谁发的），插件已支持自定义鉴权（含 SSO）。
5. **把 Hub 工作流下沉回自托管 Daemon**
   - 作者 dogfooding 后认为，不需要云端的能力就不该强绑独立服务：工作流与访问控制直接下沉到用户自己的 Paseo Daemon，支持单 Daemon 自托管完整「软件工厂」、主权可控且 **零遥测（zero-telemetry）**。
   - **Paseo Cloud** 保持严格可选，仅服务真正需要托管基建的场景（中继、隧道、云 VM、组织级权限与审计）。
