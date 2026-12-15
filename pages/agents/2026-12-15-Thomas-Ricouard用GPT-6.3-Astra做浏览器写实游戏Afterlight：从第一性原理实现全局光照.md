# Thomas Ricouard 用 GPT-6.3 Astra 做浏览器写实游戏 Afterlight：从第一性原理实现全局光照

- Source:
  - 宝玉 [dotey/2132532523557122376](https://x.com/dotey/status/2132532523557122376)（2026-12-15 01:45 北京时间），引用 [@Dimillian 的可玩泳池区域](https://x.com/Dimillian/status/2132519915836088373)
  - 宝玉跟帖 [引用 Dimillian 的起步方法串](https://x.com/dotey/status/2132533341669019918)（01:49）
  - 宝玉跟帖「更详细的文章」[dotey/2132533713175015893](https://x.com/dotey/status/2132533713175015893)（01:50）
  - 文章全文备份：[clippings/2026-12-15-Thomas-Ricouard：用GPT-6.3-Astra做浏览器写实游戏Afterlight.article.md](../../clippings/2026-12-15-Thomas-Ricouard：用GPT-6.3-Astra做浏览器写实游戏Afterlight.article.md)，原文 https://developers.openai.com/blog/building-afterlight-with-astra
- Captured: 2026-12-15 08:35 北京时间 @dotey 批次
- Evidence: fulltext-verified（文章全文已读；演示视频未看）

## 宝玉的介绍

「看看这个 GPT 6.3 Astra 作品《Afterlight》，相当的精致，跟 AI 一起打磨，是可以做出很好的作品的。」没有用现成的 3D 游戏引擎，点开网页链接就能在浏览器里走进一座废弃多年的市政泳池：午后斜阳穿过破窗照在积水瓷砖上，反射的光把太阳直射不到的暗墙也映亮了。作者 Thomas Ricouard（@Dimillian）。

## 文章要点

- **目标**：让 GPT-6.3 Astra 从第一性原理实现全局光照，同时考虑直接照到表面的光和从周围反弹过来的光。作者选废弃建筑，是因为杂物多、窗玻璃残缺，适合检验间接光。
- **起步提示词**（作者编辑后的版本）要求：浏览器里的写实第一人称场景，带全局光照和 HDR；废弃建筑、涂鸦、有人居住过的痕迹；黄金时刻；像随身相机一样走动；从空项目开始；用参考图、检查渲染结果、必要时拆给多个 Agent。
- **持续模式中途改方向**：Astra 在 Persistent mode 下工作时，作者打开本地链接走进工坊，觉得光线平、杂物少，于是要求把房间做大并放进一个排干的泳池，没有从头再来。Astra 在首次提示后 28 分钟给出可玩工坊链接；不到一小时已在用 4K 测试泳池。
- **技术栈**：Three.js 负责网格、相机和 WebGL 2 渲染；Astra 写了光照系统，包括在 CPU 上预先计算光线反弹的 C++ 路径追踪器，以及在浏览器里更新水坑反射的 JavaScript 和 GLSL。用 Vite 构建，sharp 处理纹理，Playwright 检查运行中的游戏。
- **烘焙与实时混合**：太阳不动，所以漫反射的多次反弹可以预先算好存成 lightmap；原泳池平均每个 lightmap 像素 768 个样本、每条路径最多 5 次反弹。另有贯穿房间的 light probe 网格。天空直射光与反弹光分开存储，所以能按 G 关掉反弹光看差别。手电筒会移动，引擎在 GPU 上估算它的一次反弹。代价是新开一个门洞或改变太阳角度就要重新烘焙；后来一次光照烘焙约 41 分钟。
- **材质**：作者说墙面纹理重复，Astra 按建筑本身决定磨损位置：窗下的雨水痕、金属件下的锈迹、旧水位线一带缺失的瓷砖。生成瓷砖贴图时 Astra 特意要求贴图无高光，再写 shader 排出砖缝、凹进勾缝、改变粗糙度，让反光随视角变化（Fresnel 效应）。墙砖用多个反射探针，地面水坑用镜像相机实时渲染平面反射。
- **截图加动作描述来修 bug**：作者发来湿地面上奇怪方块的截图，Astra 发现是地基顶面与完成地面同高导致 z-fighting，把地基降低并检查。另一次作者说「走进走出这条走廊时灯光闪烁」，Astra 写了浏览器测试：把相机放在门槛两侧相距 10 微米处比较画面，并保留了这个测试。作者建议反馈时说明自己怎么走、朝哪看，并让它保存视角、修复后重复同一动作。
- **第二个泳池**：作者先让 Astra 逐房间描述过渡，暂不实现；再建时拆给子 Agent 做房间、水、玩具、光照和声音。移动的漂浮玩具需要单独的动态阴影图。声音用 Web Audio API 在浏览器合成。之后又加了彩色玻璃天窗的第三个区域，同一张代码绘制的图案同时用于玻璃颜色、烘焙时的滤光和运行时投影。
- **作者给的起步提示词**（可改用）：

  > Build me the most photorealistic first-person experience you can get running in a browser. I want to see how far we can push a custom game engine with HDR and a global illumination system built from first principles. I'm imagining an abandoned municipal swimming pool. It's been empty for years. Broken tiles, graffiti, a little water left in the deep end, traces of people who've been living there. It's filthy. But outside it's a beautiful sunny day, late in the afternoon. Low sunlight comes through the broken windows and holes in the roof. I want to see it hit the wet tiles and light up a wall the sun never touches. I want to feel like I'm walking through this place with a body camera. Let me walk right up to things, look down at my feet, and turn around. The view back into the room should be just as convincing as the opening shot. Study real photos for scale, materials, and light. Build the scene in code. Work out what you can bake ahead of time and what needs to react as I move.

  作者建议：挑一个想探索的地方，告诉 Astra 想在那里能做什么，并尽早要一个能玩的版本；走进第一个房间带来的想法比能写进提示词的多。

## 为何值得记

这是一份有过程细节的长任务案例：持续模式中途改需求、尽早拿到可玩版本、用截图加动作描述反馈、让 Agent 把问题固化成回归测试。起步提示词可直接改用。也呼应宝玉「跟 AI 一起打磨，是可以做出很好的作品的」的评价。
