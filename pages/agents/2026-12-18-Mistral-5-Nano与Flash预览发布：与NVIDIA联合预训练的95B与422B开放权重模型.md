# Mistral 5 Nano 与 Flash 预览发布：与 NVIDIA 联合预训练的 95B 与 422B 开放权重模型

- Source: Mistral 官方公告 [Mistral 5. Nano and Flash](https://mistral.ai/news/mistral-5/)（2026-12-17）
- Captured: 2026-12-18 每日科研简报
- Evidence: official-blog（已阅读官方发布博文全文，未独立复测模型）

## 一句话

Mistral AI 联合 NVIDIA（Nemotron Coalition、DSX AI Factory Platform）发布 Mistral 5 系列预览版（内部戏称 NemoChonks），含 **Nano（95B/7B 激活）** 与 **Flash（422B/24B 激活）** 两款高效率开放权重模型，官方主打「同体量/同成本下的前沿智能体与编码能力」。

## 核心要点

- **合作与分工**：由 Mistral 与 NVIDIA Nemotron 预训练团队在 DSX AI Factory Platform 上联合预训练，Mistral 负责后训练；距 Mistral Large 4 发布仅隔十周。
- **Mistral 5 Nano**：总参 95B、激活 7B，可在单张 NVIDIA Hopper GPU 上运行；官方称每美元智能密度在当前开放模型中领先，且在智能体网络防御、漏洞修补与恶意任务拒答率上表现突出。预览 API 定价：$0.105 / M 输入（缓存 $0.0125 / M）、$0.30 / M 输出。
- **Mistral 5 Flash**：总参 422B、激活 24B；Artificial Analysis Intelligence Index v5.0.2 得 **40.4**，Nano 与 Flash 在 AA 开放权重总榜前五占两席。预览 API 定价：$0.21 / M 输入（缓存 $0.025 / M）、$0.60 / M 输出。
- **编码与真实工作流评测（均为官方披露）**：
  - Mistral 内部 200 条未入训 monorepo 合并 PR 任务：Devstral 2 为 6% → Mistral Large 4（10 月）为 60% → Mistral 5 Flash 达 **77%**（官方称接近 Claude Opus 5.5、持平 DeepSeek V4.1 Flash）；Nano 超越 ML4 且速度快 15 倍以上。
  - 内部 301 条多轮编码与知识工作严格量规评测：Flash 比 ML4 高 45 个百分点。
  - Surge AI 第三方智能体编码盲测胜率：Flash 对 Kimi K3.1 为 **68%**，对 DeepSeek-Flash-4.1-1214 为 **64%**。
  - 前端设计（100 项多语言生产级请求）：Flash 超越 Kimi K3.1 Pro 与 Claude Haiku 5.5，距更大的 DeepSeek-V4.1-Flash-1012 约差 2 分。
- **许可与获取**：权重上线 Hugging Face，API 支持 Mistral 平台、OpenRouter 及 Mistral Vibe 付费用户；采用 **Mistral Ecosystem Open-Weight 5** 协议（修改版 MIT，允许免费使用与评测，限制高营收模型托管商与大型商业机构）。

## 为何值得记

MoE 稀疏激活下，422B/24B 与 95B/7B 两个档位把开放权重模型在编码与知识工作智能体上的成本-能力前沿又往前推了一截，且 Nano 的单卡 Hopper 部署与高拒答/网络防御定位有明确工程落地场景。
