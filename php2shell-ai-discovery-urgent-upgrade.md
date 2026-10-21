# PHP2Shell：AI 参与发现的免登录 RCE，PHP 站需紧急升级

- Source: [@dotey](https://x.com/dotey) ([status/2112934529916616991](https://x.com/dotey/status/2112934529916616991))，引用 [@OpenAI](https://x.com/OpenAI) ([status/2112907856018309586](https://x.com/OpenAI/status/2112907856018309586))
- Captured for: local Workbuddy / Loci archive
- Date: 2026-10-21
- Urgency: 补丁已出；披露提前、野外探测已开始

## 一句话

PHP 官方紧急发布 8.5.12 / 8.4.27 / 8.3.36 / 8.2.35，修补 CVE-2026-109618、CVE-2026-109619（研究者称 PHP2Shell）。攻击者无需登录，特制请求即可在服务器执行任意代码。OpenAI 称 Calif（Patch the Planet）用 GPT-5.6 Sol 等工具发现；Wiz 也独立发现。

## 影响面

- 对外处理网页请求的 PHP 基本都在范围内（PHP-FPM、Apache mod_php、LiteSpeed 等；mod_php 风险最高）。
- Wiz / Sansec：约自 PHP 5.4（2012）起的版本受影响；WordPress、Drupal、Laravel 等已有免登录演示。
- OpenAI 引用估算：约 70% 网站跑 PHP。

## 现在做什么

- 自管服务器：立刻升到上述四个版本之一。8.1 及更早已停维，仅有源码补丁；用发行版自带 PHP 的跟发行版安全更新。
- 虚拟主机 / 托管 WordPress：问主机商是否已补；改网站或装插件修不了引擎本身。
- 临时配置只能降风险；官方明确升级才是完整办法。Cloudflare 有拦截规则，但只覆盖经 CF 的流量，可被绕开。

## AI 与时间线

- Calif 约 8 月 11 日报给 PHP；OpenAI 称牵头协调约两个月后披露。
- 原定 10-22 公开，10-20 在 Hacker News 提前曝光后，官方提前到 10-21。
- Cloudflare CTO 在补丁前已见早期攻击；watchTowr 称已有 AI 辅助利用尝试。

## 一手链接

- PHP 官方公告：https://www.php.net/archive/2026.php#2026-10-21-5
- OpenAI 协调披露：https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/
- Wiz 技术说明：https://www.wiz.io/blog/php2shell-php-rce

## 关键词

PHP2Shell, CVE-2026-109618, CVE-2026-109619, Patch the Planet, GPT-5.6 Sol, Wiz, RCE
