# 每日科研简报归档（2026-11-15）

- Captured for: 情报官每日科研简报（LLM / SFT / RL / Tool-use / Agent；按新闻性质跟踪，不要求每条都有复现价值）
- Date: 2026-11-15（北京时间）
- Nature: 实验室公告与可核验报道；仅记录实际打开过的来源
- Coverage: 今日 arXiv `/list/*/new` 与 `/list/*/recent` 仍显示 Friday, 13 November 2026 挂牌，周末无新场；昨日简报已覆盖该场论文。实验室博客打开了 Anthropic Newsroom / Research、DeepMind 博客与 RSS、Google 模型博客与 AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Hugging Face Blog、Microsoft Research Blog 与 feed、Hugging Face Papers（11-14 / 11-15 均重定向到 11-13）。OpenAI 官网 `/news` `/index` `/blog` 仍返回 403，但本批打开了 [Introducing ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet)、[Release Notes](https://openai.com/products/release-notes/) 与帮助中心说明。信息几何、最优传输、目标跟踪与量化金融不在本简报范围。

## 重要条目

本批没有新的论文或实验室方法帖。下面两条是 11-13 至 11-14 的实验室组织与产品新闻（昨日因 OpenAI 新闻页 403，未写入简报）。

### OpenAI 撤销独立机器人团队，研究并入主研究与 Applied
- Source: [Fortune（2026-11-13 12:05 ET，已打开）](https://fortune.com/2026/11/13/openai-disbands-robotics-team-as-its-general-models-start-running-robots/)；[The Decoder（2026-11-14，已打开）](https://the-decoder.com/openai-reassigns-robotics-researchers-to-other-teams-as-general-purpose-models-might-make-specialized-robotics-ai-unnecessary/)
- 属实验室组织新闻，不单独成篇；见 [inbox/2026-11-15.md](inbox/2026-11-15.md)
- Fortune 称已得到 OpenAI 确认：独立机器人团队撤销，机器人研究并入 Mark Chen 负责的主研究团队，应用机器人与硬件并入 Greg Brockman 负责的 Applied。发言人对 Fortune 表示，机器人仍是长期愿景的核心部分，此次重组是为加速而非放弃；公司还说，年初曾以为应依托 Sora 一类对物理世界的隐含理解来做机器人，但后来发现通用前沿模型（包括 GPT-6 Astra）可直接用于机器人，这是撤销独立团队的原因。Fortune 写到，本周在 Austin 举行的 CoRL 上，OpenAI 已注册的 208 号展位是空的（记者到场查看）。文中转述一项 Nvidia 仿真实验：Astra 驱动的 agent 在仿真操作基准上成功率为 **74.8%**，对比该榜单上最好的专用机器人模型为 **51.0%**——这是仿真而非真机，本批未打开该研究报告原文。The Decoder 11-14 更新称，OpenAI 事后澄清这是重组、机器人工作仍在继续，并更正了初稿「再次解散机器人团队」的表述。

### ChatGPT Wallet：dot 可代付，每笔需本人审核并做生物识别
- Source: [Introducing ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet)（2026-11-13，已打开）、[Release Notes（Nov 13, 2026）](https://openai.com/products/release-notes/)、[帮助中心](https://help.openai.com/en/articles/20001654-making-purchases-with-chatgpt-wallet)；报道对照 [The Verge（2026-11-13 20:45 UTC）](https://www.theverge.com/ai-artificial-intelligence/1033425/openai-chatgpt-wallet)
- 一次性产品新闻，不单独成篇；见 [inbox/2026-11-15.md](inbox/2026-11-15.md)
- 官方公告：先向美国的 ChatGPT Pro 订阅者逐步放开，通过 dots 使用。用户先保存符合条件的卡，结账前核对商家、商品、总额和所用卡，再用 Face ID 或指纹等安全校验授权；之后由支付网络提供替代凭证（token），实际卡号不提供给 agent 或商家。帮助中心补充：须年满 18 岁、居住在美国、卡有美国账单地址；符合条件的卡为美国发行的 American Express、Chase、Mastercard 和 Visa；批准购买需要在受支持设备上做生物识别；Wallet 在与 dot 的对话中可用，不在 Chat、Work 或独立 Codex 线程中。官方写明部分网站可能无意拦截 agent，支付与风控系统也可能拒掉合时代付；批准本身不等于订单一定成功，还需查看商家确认。公告还写，未来希望用户能在消费限额、品类或时段等参数下预先授权，由 agent 代为完成购买；这是规划，不是当前已开放的能力。

## 实验室动态核验（未单独成条）
- arXiv cs.LG / cs.CL / cs.AI 的 `/new` 与 `/recent` 均仍为 Friday, 13 November 2026；Hugging Face Papers 的 11-14、11-15 日期页重定向到 11-13。周末无新挂牌。
- Anthropic Newsroom 页眉日期是 11-15，置顶研究/模型公告仍是 11-09 的 Fable / Mythos 5.2。Research 栏目未见 11-14 或 11-15 的新文；昨日已打开的 [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) 不重复展开。claude.com 上有一篇 [自托管 Claude Managed Agents](https://claude.com/resources/articles/self-hosted-claude-managed-agents)（`datePublished` 为 2026-11-12，私有预览：控制面、沙箱、凭据和会话历史可放在自有云或机房，模型请求仍发往用户选择的提供方），已超出本批窗口中心，不展开。
- DeepMind RSS、Google AI RSS、Google Research Blog、Meta AI Blog、x.ai/news、Microsoft Research Blog / feed 在本批打开的列表里，未见 11-13 之后的新模型或方法帖。Hugging Face Blog 最新仍是 11-13 的 SimReady / XYBench / llama.cpp v1.0.0 等，后两项昨日已写。
- OpenAI `/news`、`/index`、`/blog` 本批仍为 HTTP 403；Wallet 公告页与 Release Notes 可打开，见上。
