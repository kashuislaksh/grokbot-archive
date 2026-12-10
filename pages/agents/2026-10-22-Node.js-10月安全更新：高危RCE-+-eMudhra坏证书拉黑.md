# Node.js 10 月安全更新：高危 RCE + eMudhra 坏证书拉黑

- Source: [@dotey](https://x.com/dotey) ([status/2113067412979433847](https://x.com/dotey/status/2113067412979433847))，引用 [@nodejs](https://x.com/nodejs) ([status/2113037478286221570](https://x.com/nodejs/status/2113037478286221570))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-22
- Urgency: 维护中的 22 / 24 / 26 线已有补丁；停维版本无补丁

## 一句话

2026-10-21 Node.js 给 22.x / 24.x / 26.x 发安全更新（升到 v22.23.4、v24.22.1、v26.12.1）。三条线都有高危，最严重的 Brotli 解压越界写入可能远程执行代码；同批内置拉黑 eMudhra 那 8 枚坏中间证书。

## 版本与停维

- 有补丁：22 → v22.23.4；24 → v24.22.1；26 → v26.12.1。
- 20.x（2026-04-30 停维）、25.x（2026-06-01 停维）这次无补丁；还在用的只能迁到 22 / 24 / 26。

## 主要问题（摘录）

- Brotli（HTTP `br`）解压越界写入：官方称可导致远程执行代码；修法同步 Google Brotli，更早拒绝坏数据。
- HTTPS 证书主机名核对绕过（两个高危、一个中危）：与 IP 写法有关（全角数字、不规范但被宽松认成 IP）；全角数字只影响 24 / 26。
- `dns.resolve` 高危：域名中间夹 NUL 会截断，实际只查前半截。
- 中危：启动快照 / SEA 打包时 `crypto.randomUUID()`、`randomInt()` 随机数缓存被写进包，每次启动“随机”值相同。
- 另更新 c-ares、OpenSSL、SQLite、undici 等已公开漏洞。

## eMudhra 坏证书

印度 CA eMudhra 有 8 枚中间证书私钥过弱；Chrome / Firefox 10-17 拉黑，随后 Apple、Microsoft，Node.js 10-21 在新版本内置黑名单。旧版 Node 无浏览器式动态吊销，假证书仍可能放行。自查：https://emudhra.we-have-a-problem.com/

## 一手链接

- Node.js 公告：https://nodejs.org/en/blog/vulnerability/october-2026-security-releases

## 关键词

Node.js, 安全更新, RCE, Brotli, eMudhra, 证书拉黑, v22.23.4, v24.22.1, v26.12.1
