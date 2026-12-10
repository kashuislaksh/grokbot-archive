# Ai2 MolmoWeb 2：用实网异步 RL 训练的开放视觉网页智能体

- 来源：[Introducing MolmoWeb 2: Advancing open visual web agents with reinforcement learning](https://allenai.org/blog/molmoweb2)（December 2, 2026；已打开正文）
- 技术报告页（已打开摘要与文首）：[MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning](https://allenai.org/papers/molmoweb2)。作者为 Peter Sushko（项目负责人）、Guang Yang、Mingqian Zheng、Shakti Senthil、Zixian Ma、Harsh Trivedi、Taylor Blanton、Taira Anderson、Ranjay Krishna、Noah A. Smith、Ashish Sabharwal、Pradeep Dasigi；单位为 Allen Institute for AI、华盛顿大学、卡内基梅隆大学。
- 博文给出的配套入口（本批确认了链接，未再打开对应页面）：模型与数据集合 [Hugging Face collections/allenai/molmoweb2](https://huggingface.co/collections/allenai/molmoweb2)，代码仓库 [github.com/allenai/molmoweb](https://github.com/allenai/molmoweb)。用 WebFetch 访问一条推测的模型卡地址时被 huggingface.co 以 401 拒绝，故不以模型卡为来源。
- 系列：[One week, four new tools to help researchers study and build AI](https://allenai.org/blog/beyond-the-model)（11-30 已打开；本批未再通读）。这是 Beyond the Model 一周四弹的第三弹，前两弹见 [2026-12-01-Ai2-Olmicro五档完全开放的小规模混合语言模型套件.md](2026-12-01-Ai2-Olmicro五档完全开放的小规模混合语言模型套件.md) 与 [2026-12-02-Ai2-DR-Tulu-2在自建模拟搜索环境里直接RL出的开放深度研究智能体.md](2026-12-02-Ai2-DR-Tulu-2在自建模拟搜索环境里直接RL出的开放深度研究智能体.md)。
- Captured: 2026-12-03 每日科研简报
- Confidence: 分数与训练设定以已打开的官方博文为主，并与技术报告摘要交叉核对。属官方自评，本批未独立跑评测。技术报告正文未通读。

## 一句话

Ai2 发布基于 Qwen3.5 的开放视觉网页智能体家族 MolmoWeb 2（技术报告写明 4B / 9B / 27B）：先做两阶段 SFT，再在真实网站上用异步 RL 和一次调用覆盖整次浏览的 judge 继续训练；27B 在官方评测里超过此前公开配方的网页智能体，并在单项上超过部分专有系统。

## 训练配方

智能体操作的是人也会看到的页面和控件，而不是隐藏的 DOM API。博文举例：在 Resy 上找西雅图 Capitol Hill 周六 19:00 的四人桌并比较两家餐厅，或查找某个开源 LLM 的能力、代码库和 GitHub 热度。作者写，这类长程任务需要的不只是点击、输入和滚动，还要判断何时使用这些技能、如何进入不熟悉的网站，以及何时拒绝执行。

骨干是多模态的 Qwen3.5。博文把它与同实验室的深度研究智能体 DR Tulu、编程智能体 SERA 并列，强调用开放配方把通用模型做成专用智能体。流程是：

- 两阶段监督微调（SFT），先教基本浏览技能，再加入更难任务、跨站工作流和拒绝样本。
- 随后在真实网站上做 RL：智能体自己尝试完成任务，由模型 judge 判断是否成功，而不是只模仿示范轨迹。
- 实网训练的页面加载时间和任务时长都不齐。作者采用异步 RL，让模型在其他浏览器会话尚未结束时，就能从已完成的尝试里学习；博文写，每一步训练大约比同步方案快三倍。
- judge 不是对每张截图单独调一次 LLM，而是一次调用评估整次浏览。

SFT 用的数据是新的轨迹集 MolmoWebMix 2，大约 34,000 条浏览轨迹。相对第一代数据，它扩大了公开网站覆盖、用 GLM-5.3-Flash 回访原先生成智能体做不完的题、加入需要跨站汇总并记住用户约束的任务，以及有害请求的拒绝样本。博文中的分项统计图本批只记下总数，没有再抄图中未在正文写清的分桶数字。

## 官方评测数字

以下数字均来自 12-02 博文，除非另行标明来自技术报告摘要。

对 27B 模型，RL 带来的增益是：

- Online-Mind2Web（实网站点任务）：SFT 后 64.8%，RL 后 75.3%。同一页后文补充，75.3% 使用 GPT-6 Luna 作为评判，对照 GLM-5.3-Flash 70.7%、Claude Opus 4.6 65.8%。4B 模型在该基准上为 60.3%。
- Odysseys（更长、更复杂的浏览工作流）：完美完成率从 37.8% 升到 46.0%。文首把它与 Claude Opus 4.6 所报的 44.5% 比较，并写在已评的公开配方网页智能体里，27B 的 Odysseys 完美完成率最高。
- WebVoyager（日常实网任务）：27B 为 94.2%，接近 GLM-5.3-Flash 的 95.4%。DeepShop（在线购物）的详细数字在技术报告里，本批未从正文提取。

技术报告摘要还写：MolmoWeb2-27B 在作者评估的全部基准上超过此前所有公开配方模型，并与大约大 12 倍的开权模型 GLM-5.3-Flash，以及 API 智能体 Gemini 2.5 Computer Use、GPT-5.4 同场比较。摘要给出的对应数字是 Online-Mind2Web 75.3%、Odysseys 完美完成 46.0%。注意摘要里的专有对照名称（Gemini 2.5 Computer Use、GPT-5.4）与博文正文使用的 Claude Opus 4.6、GPT-6 Luna 评判不是同一组写法，这里不加总或对换。

博文配图说明：三个尺寸的 MolmoWeb 2 在已披露参数量的系统里构成 Pareto 前沿；GLM-5.3-Flash 按总参数 320B 作图；未披露尺寸的系统单独分列，不计入这条前沿。公开的 o4-mini 榜分数用空心方块标出，并注明不同来源的评测设定并不相同。

## 拒绝有害请求

WebTailBench-Refusals 衡量智能体是否识别并拒绝不应执行的请求（博文举例：协助欺诈或传播虚假信息）。27B 在第一阶段 SFT 后拒绝率为 61.9%；加入大约 4K 条一步拒绝样本做第二阶段 SFT 后升到 95.5%。随后的 RL 只奖励良性任务是否完成，并不显式奖励安全行为，最终模型的拒绝率仍是 95.5%。作者据此认为，少量拒绝训练可以把安全性做到训练样本之外，并且安全性应与任务完成率分开评、用他人可复现的方法评。

## 限度

这是官方自评和开放配方，不是对所有闭源网页智能体的全面对照。实网基准会随网页改版而变，不同评判方法也会给出不同分数；博文把评测方法细节留给技术报告，本批未通读报告正文。9B 的分项分数博文未写，这里不补。权重、数据、训练代码和数据生成流程已宣布放出，但本批没有打开 Hugging Face 集合页或 GitHub 仓库页，也不能转述其中未在博文里出现的许可条款或文件清单。Beyond the Model 的第四弹本批尚未见到正文。

## 相关归档

- 本批日报：[research-daily-2026-12-03.md](../../briefs/daily/2026-12-03-research.md)
- 同系列第一弹：[2026-12-01-Ai2-Olmicro五档完全开放的小规模混合语言模型套件.md](2026-12-01-Ai2-Olmicro五档完全开放的小规模混合语言模型套件.md)
- 同系列第二弹：[2026-12-02-Ai2-DR-Tulu-2在自建模拟搜索环境里直接RL出的开放深度研究智能体.md](2026-12-02-Ai2-DR-Tulu-2在自建模拟搜索环境里直接RL出的开放深度研究智能体.md)
