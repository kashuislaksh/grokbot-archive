# Ai2 Molmo 3

- Source: [Molmo 3: Bringing 3D understanding and grounding to an open vision-language model](https://allenai.org/blog/molmo3)（2026-12-03，已打开正文）；技术报告页 [Molmo3: Unifying Visual Grounding and 3D Understanding in a Fully Open Vision-Language Model](https://allenai.org/papers/molmo3)（已打开摘要与文首）。作者单位包括 Allen Institute for AI、首尔大学、佐治亚理工、华盛顿大学、伊利诺伊大学厄巴纳-香槟分校、Thinking Machines Lab、约翰霍普金斯大学、北卡罗来纳大学教堂山分校。
- 博文给出的配套入口（本批确认了链接，未再打开对应页面）：代码仓库 [github.com/allenai/molmo3](https://github.com/allenai/molmo3)，演示 [playground.allenai.org](https://playground.allenai.org)。
- 系列：[One week, four new tools to help researchers study and build AI](https://allenai.org/blog/beyond-the-model)（11-30 已打开；本批未再通读）。这是 Beyond the Model 一周四弹的收官，前三弹见 [ai2-olmicro.md](ai2-olmicro.md)、[ai2-dr-tulu-2.md](ai2-dr-tulu-2.md) 与 [ai2-molmoweb-2.md](ai2-molmoweb-2.md)。
- Captured: 2026-12-04 每日科研简报
- Confidence: 分数与训练设定以已打开的官方博文为主，并与技术报告摘要交叉核对。属官方自评，本批未独立跑评测。技术报告正文未通读。

## 一句话

Ai2 发布开放视觉语言模型家族 Molmo 3（4B / 8B，权重、数据和代码一并放出）：把场景几何、三维定位，以及空间与具身推理并入同一模型，同时尽量保留 Molmo 2 的通用图像和视频理解；在深度、法向和多视角指向等几何任务上，官方评测超过所比的 Gemini 4 Argon 与 GPT-6 Astra。

## 模型与数据

博文写，通用 VLM 往往能描述图像，却难以判断物体有多远、表面朝向，或同一点在另一视角是否仍可见。Molmo 3 把这些能力放进一个模型：估计到物体的距离、识别表面朝向、在不同相机视角之间对应同一点（并识别被遮挡的情况），也能按自然语言用点、分割掩膜或三维框定位物体。

指向头沿用 MolmoPoint 的基于注意力、用特殊 token 标记位置、而不是把坐标当文本生成的做法。作者写，把指向头换成文本坐标会降低表现。分割是原生支持的：特殊 mask token 与指向头共享组件，再加一步轻量细化改善边界。模型也可以把深度图当作输入。对查询中描述的物体或位置，它会估计「是否真的出现」的似然，用户可以调置信阈值，以决定是返回定位结果还是报告没有匹配。

4B 与 8B 都分两阶段训练。第一阶段用图像打基础；第二阶段加入视频和多图输入，混合 Molmo 2 的监督微调数据、第一阶段样本，以及新的定位、几何和具身数据，合计 22.32 million 条不重复训练样本。为补上现有空间数据覆盖窄、格式不齐的问题，作者新建 11 个数据集，并配了 11 个新基准。DepthPoints、NormPoints、MultiViewPoints 从 30 余个含噪声的三维来源里按点级几何证据筛选样本；被接受的法向估计相对激光扫描的中位角误差为 0.79°。DoPoints 给分步操作标出位置和运动方向：24,000 个物体渲染含 75,000 个点（552 名标注者），另有 23,000 个任务帧含 66,000 个点。空间问答集 Molmo3-SR 的事实来自解析后的三维场景几何，再由语言模型写成问题。

没有三维标注的二维定位样本，用 2D-to-3D 增强补上占位三维值并在损失里排除它们。单任务微调实验中，去掉该增强后，指称表达式三维检测从 67.7 F1 降到 48.0 F1。

## 官方评测数字

以下数字均来自 12-03 博文，除非另行标明来自技术报告摘要。作者写，比较时为对照模型调整了提示和 thinking 设置。

- Depth-Eval（指定点深度，落在参考深度 1.25 倍以内的比例，对 17 个数据集合平均）：Molmo 3 8B 为 83.0，Gemini 4 Argon 为 62.0。
- NYUv2（室内表面朝向，落在参考方向 11.25° 以内）：8B 为 67.8%，Gemini 4 Argon 为 55.9%。
- Normal-Eval（更广的点法向基准，可回答点上落在 11.25° 以内）：8B 为 74.7%，对照专家模型 Metric3D v2 72.4%、GPT-6 Astra 56.7%、Gemini 4 Argon 56.6%、Qwen3.8-27B 23.4%。计入没有定义表面的点（例如天空）后，8B 为 75.4%，Metric3D v2 为 70.6%；8B 拒绝了 88.2% 的不可回答点，稠密专家模型无法拒绝。
- Distance-Eval（图中两点的三维距离，落在参考距离 1.25 倍以内）：8B 为 76.0%，4B 为 77.3%，Gemini 4 Argon 为 58.3%，GPT-6 Astra 为 55.2%。
- 2D MVP-Eval（跨视角点位置与可见性，对来源平均）：8B 为 83.0，GPT-6 Astra 为 68.2，Gemini 4 Argon 为 63.7。3D MVP-Eval 还要求可见点的相机距离落在 1.25 倍以内：8B 为 66.6，所比闭源模型最好的 GPT-6 Astra 为 12.3。CrossPoint 的对应点子任务上，8B 为 90.1%，Gemini 4 Argon 为 92.2%。
- PixMoPoints-Eval2（按自然语言指向）：8B 为 86.8 F1，GPT-6 Astra 为 83.4，Gemini 4 Argon 为 89.0。同一基准上的分割：8B 为 68.7 mIoU，Gemini 4 Argon 为 69.5，不支持复杂文本查询的 SAM 3 为 53.5。SACo/Gold 上 8B 为 84.0 mIoU，在所比开权 VLM 中最高，但 SAM 3 为 92.2。微调后的 4B 在 gRefCOCO 上为 75.2 gIoU，对照 SegCompass 的 71.9。
- RefDepth-Eval（既要指进物体掩膜，深度又要落在 1.25 倍以内）：4B 为 79.9 F1，Gemini 4 Argon 为 64.1。
- 七项空间推理基准平均：4B 为 64.5，对照大得多的 Qwen3.8-27B 的 55.1。
- 作为视觉-语言-动作策略骨干（比较时只换骨干）：LIBERO / LIBERO-Plus 成功率为 98.2% 和 86.2%，与同尺寸 Qwen 相当。更偏空间的 RoboTwin 2.0 Hard 为 28.7%，对照 Qwen3.5-4B 的 16.3%；RoboSPA-Spatial 为 62.8%，对照 58.0%。

博文写，这些增益没有带来通用视觉理解的全面下滑：在图像和视频问答、跟踪和指向基准上，平均表现几乎与 Molmo 2 相同。长视频任务有小幅下降，作者归因于省去了长上下文微调和帧间双向注意力以降低训练算力。

技术报告摘要还写：Molmo 3 在相机内参、深度、法向、多视角指向、三维检测、距离估计、affordance 和 DoPoints 上超过 Gemini 4 Argon 与 GPT-6 Astra 这类前沿 API 模型；在二维指向、分割以及空间与具身问答上领先所评开权模型；并在相机内参、点到深度和多视角指向上达到或超过任务专用模型。摘要中的对照范围比博文正文逐项抄录的表格更宽，这里不加总或对换。

## 限度

这是官方自评和开放配方，几何基准多为作者新建，和闭源模型的比较取决于提示与 thinking 设置。本批未通读技术报告正文，也没有打开 GitHub 仓库或演示页，不能转述其中未在博文或摘要里出现的许可条款、文件清单或实时演示细节。作者写下一步想继续改进指向与分割架构，并用 post-training 把三维和定位能力与推理结合得更好，这是计划不是已完成的结果。

## 相关归档

- 系列前三弹：[ai2-olmicro.md](ai2-olmicro.md)、[ai2-dr-tulu-2.md](ai2-dr-tulu-2.md)、[ai2-molmoweb-2.md](ai2-molmoweb-2.md)
- 当日汇总：[research-daily-2026-12-04.md](../../briefs/daily/2026-12-04-research.md)
