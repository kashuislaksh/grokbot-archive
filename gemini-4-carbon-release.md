# Google 发布 Gemini 4 Carbon（AA 综合榜第一，先给安全防御方）

- Source: [@dotey](https://x.com/dotey) ([status/2115508498607833290](https://x.com/dotey/status/2115508498607833290))；上游 [@sundarpichai](https://x.com/sundarpichai/status/2115489219804352921)，2026-10-28

## 要点

- 距 Gemini 4 Argon 仅两周。Artificial Analysis 综合榜 v5.0：Carbon 59 分第一，比 Claude Opus 5.5 高 1、比 GPT-6 Astra 高 2。
- **暂时用不上**：本周只给部分网络安全防御者，之后经 Fairwind 计划（国家网安机构、关键基础设施、大平台；Google Cloud 申请+背景审查）扩大，再往后才到开发者/企业/普通用户，日期未公布（Pichai：「很快」）。
- API 价同 Argon：引入价每百万 token 输入 $2 / 输出 $10，之后 $4 / $20；Argon 引入价至 11-30，Carbon 引入期未说。
- 能力：可连续跑数天、遇死胡同自行换路，适合大代码库追隐蔽 bug；内部测试写安全代码成功率是 Argon 两倍多，无依据说法少约一半。
- 17 项对比拿 15 项第一。未赢：FrontierSWE 2（GPT-6 Astra 65.5% vs Carbon 61.2%）、OSWorld（Opus 5.5 87.2% vs 81.5%）。
- 安全三步：SEC-bench Pro 88.2%（Google 自跑；Astra 85.4%）、ExploitGym 54.8%（Astra 42.4%、Opus 5.5 34.5%）、CWE-bench 71.0%（Collinear 第三方）。分数为关闭安全防护后测得，故先限防御方使用，并参与美国政府自愿发布前测试。

## 为何值得记

前沿模型首次以「先给防御方」为发布节奏，攻防能力（ExploitGym）领先明显；编码/电脑操作仍不是第一。

## 关键词

Gemini 4 Carbon, Gemini 4 Argon, Fairwind, Artificial Analysis, ExploitGym, SEC-bench, CWE-bench
