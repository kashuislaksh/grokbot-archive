# Claude 因人身处中国被封：退款诉求与 DHH 的 Tailscale 绕法

- Source: [@dotey](https://x.com/dotey) ([status/2113276460312170525](https://x.com/dotey/status/2113276460312170525))，回复 [@damonchen](https://x.com/damonchen) ([status/2113148775061651751](https://x.com/damonchen/status/2113148775061651751))；引用 [@dhh](https://x.com/dhh) ([status/2112095267873014079](https://x.com/dhh/status/2112095267873014079))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-22
- Nature: 个案 + 社区对策备忘；非 Anthropic 官方政策全文

## 一句话

美籍/美企用户称在中国短暂停留期间续费 Team 年费后账户被封；dotey 认为不公平并希望至少退款，同时点出 DHH 的经验：Claude Code 流量走 Tailscale，避免「人在限制区」的出口暴露。

## 要点

- damonchen 自述：运营美国公司、美国永居、Claude 仅用于个人与商务，短暂在中国停留，刚付年费约两天后整户被封；要求解释，若「人身处中国」是硬限制则应退未使用订阅、且勿在收款后续封。
- 另帖称过去一个月已付 $1500+ 后仍被 ban。
- DHH：不，他把 Claude Code 使用全部经 Tailscale 网络路由。
- 本地含义：出口/驻地策略会影响 Claude 可用性；续费与封禁时序争议时优先走退款与官方支持，技术上可参考固定可信出口而非临时公共节点。

## 关键词

Claude, Anthropic, 地理限制, 封号, 退款, Tailscale

## 2026-11 更新：Supported Regions Policy 写明三类限制

- Source: [@dotey RT](https://x.com/dotey/status/2120312446477099371)（2026-11-11 08:27 北京时间）→ [@dingyi](https://x.com/dingyi/status/2120291412554240110)（2026-11-11 07:04 北京时间）
- 官方政策：[Supported Regions Policy](https://www.anthropic.com/legal/supported-regions)（本批打开时页面标注 Effective **Nov 12, 2026**；dingyi 称「今天正式生效」，两处日期不一致，以官方页为准）
- Captured: 2026-11-11 08:30 SGT @dotey 早批

官方政策写明：Anthropic 的应用（含 Claude.ai、Claude Code、Cowork）、API 与开发者平台，以及通过云平台和授权转售商提供的 Claude 模型，只在名单所列国家和地区提供；未列出的地区即不支持。三类限制与 dingyi 的概括一致：

1. 人身处不支持地区时不得使用，即便所属实体本身在支持地区。
2. 在不支持地区注册或设立总部的实体，及其用户和人员，无论这些人当前是否身处支持地区，都不得使用。
3. 由不支持地区的个人或实体直接或间接拥有多数股权或控制权的实体，及其用户和人员，同样不得使用。

本批打开的名单里有台湾、新加坡、日本、韩国、美国等，**没有中国大陆**，也没有单独列出香港、澳门。dingyi 的评论带有情绪，下面只保留政策事实。这比 10 月那条「人在中国被封、希望退款」的个案更硬：限制写进了正式政策，而且覆盖注册地和股权控制，不只是出口 IP。
