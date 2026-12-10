# Dongxi：LLM 其实是一个 reward model（DPO）

- Source: [@dotey](https://x.com/dotey/status/2118779449772794294) RT [@dongxi_nlp](https://x.com/dongxi_nlp/status/2118682698684178878)；X Article：[LLM 其实是一个 reward model：DPO](https://x.com/i/article/2118652439049986048)
- Full text: [clippings/2026-11-07-LLM其实是一个reward-model：DPO.article.md](../../clippings/2026-11-07-LLM其实是一个reward-model：DPO.article.md)
- Captured: 2026-11-07 09:00 SGT @dotey 批次；2026-11-07 补全文（此前 API/WebFetch 未取到 article body）
- Confidence: 全文来自 X `article.plain_text`（约 10k 字）

## 一句话

DPO 不训外部 reward model：用相对冻结 reference 的 `β × log(new/ref)` 当 implicit reward，再对 preference pair 套 Bradley–Terry loss，从而在离线配对上逼近 RLHF 要找的最优策略。

## 核心观点

- 斯坦福 2023 论文副标题 *Your Language Model is Secretly a Reward Model*：LLM 相对起点把回答概率调高/调低的量，就是该回答的分数。
- Implicit reward：`score = β × log(new share / reference share)`，只需两个概率，不要打分头。
- 对人比较过的 chosen / rejected 配对，用 Bradley–Terry loss；训练是在大量配对上降 loss，无采样、无外置 RM、无 RL 循环。
- 与 KL 篇衔接：RLHF objective = 平均 reward − β×KL；最优策略形如 `∝ ref · exp(reward/β)`；反过来 `β × log ratio = reward − const`，比较时常数抵消。
- 每个配对更新力度约 `σ(−m)`：顺序反了时大、已赢下时小；只有配对里的回答被直接更新，覆盖不全就偏目标。

## 要点

1. **鸡蛋示意**：五种回答占比下，chosen 最好回答 vs rejected「About 10 minutes」；起点分差 0 / loss 0.693，小幅移动与最优折中逐步降 loss。
2. **为何 log ratio 能当 reward**：由最优策略反解，β×log ratio 与 reward 只差一个与回答无关的常数。
3. **为何降 BT loss 对准 RL 目标**：在理想覆盖下，DPO 只靠谁赢了的记录就能接近最优模型；β 决定移动多远。
4. **真实 LLM 注意**：盯留出集、chosen/rejected 各自概率、样本测出的 KL、生成回复上的 gold；分差变大只说明相对领先，不等于生成质量已好。
5. **局限与位置**：只能从给定配对学，训练中不能自采样新回答；优势是简单（Tülu 2/3 流程里放在 SFT 与 RLVR 之间）。系列下接 PPO / GRPO（训练时采样，reward 来自 RM 或 verifier）。

## 对用户的启发

- 读 DPO 时先抓住「隐式 reward = 相对 reference 的 log 概率比」，再对上 Bradley–Terry，比死记 loss 公式更稳。
- 配对覆盖与 β 比「跑没跑通 DPO」更决定是否贴着 RLHF 目标；评估要看生成与 KL，不能只看 train loss / 分差。
- 与同作者 [KL：模型，你变了多少](https://x.com/dongxi_nlp/status/2118241835348893885) 对照读更顺。

## 关键词

DPO, implicit reward, Bradley-Terry, RLHF, reference model, KL penalty, dongxi_nlp
