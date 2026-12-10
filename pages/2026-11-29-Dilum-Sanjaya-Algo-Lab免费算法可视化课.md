# Dilum Sanjaya：Algo Lab 免费算法可视化课

- Source: [@dotey 长帖](https://x.com/dotey/status/2126782185541689809)（2026-11-29 04:56 北京时间），引用 [@DilumSanjaya 原帖](https://x.com/DilumSanjaya/status/2124547118220316851)（2026-11-22 16:54 UTC）
- 站点：[byte-sized-algorithms.vercel.app](https://byte-sized-algorithms.vercel.app/)（已打开首页；课表、语言列表与若干课的文案来自站点前端打包文件。本批还打开了作者的 Primers 汇总页 [dilum.dev/primers](https://dilum.dev/primers)）
- 原帖演示视频：https://x.com/DilumSanjaya/status/2124547118220316851/video/1 （本批未审看）
- 相关：[2026-11-28-Dilum-Sanjaya-Electronics-101免费3D互动电子学入门.md](2026-11-28-Dilum-Sanjaya-Electronics-101免费3D互动电子学入门.md)（同一作者上一批介绍的电子学入门站）
- Captured: 2026-11-29 08:30 北京时间 @dotey 早批
- Confidence: **86** 节、**14** 个单元、**21** 种语言（含简体中文、繁体中文和印地语），已与当前站点前端课表对象和语言列表核对。宝玉写的「快速排序 / 最短路径 / LRU 缓存」在课表里对应 `quick-sort`、`shortest-paths`、`lru-cache`；动态数组课里的「In real life」注确实写 Python 的 list、Java 的 ArrayList、C++ 的 vector。课页是同一套前端应用，路径如 [/quick-sort](https://byte-sized-algorithms.vercel.app/quick-sort) 会打开，但本批没有在浏览器里逐步点过动画，立体示意图是否「点下一步就动一步」、伪代码是否同步高亮，以宝玉长帖和作者原帖为准。作者原帖未写用了哪个模型；第三方目录 Prompt Shipped 写「made with Opus 5.5」，本批未向 Dilum 原帖或站点核验这一归属。

## 一句话

Dilum Sanjaya 又做了一个免费、不用注册、浏览器就能打开的算法课：每节是带等距示意图的逐步演示，从大 O 讲到 P 与 NP，界面可切到简体中文。宝玉写了很细的介绍，适合当「看见指针和交换在干什么」的入口，而不是刷题替代。

## 站点现在是什么样

前端课表可以点出 **86** 个课页，分 **14** 个单元，节数如下：

| 单元（站点英文名） | 节数 |
|---|---|
| Foundations / 基础（大 O、内存与指针、递归、分治） | 4 |
| Arrays & Strings / 数组与字符串 | 10 |
| Linked Lists / 链表（含 LRU Cache） | 6 |
| Stacks & Queues / 栈与队列 | 7 |
| Hashing / 哈希 | 5 |
| Trees / 树 | 8 |
| Heaps / 堆 | 6 |
| Graphs / 图（从表示、BFS/DFS 到最短路、并查集、最小生成树和 Prim） | 13 |
| Sorting & Searching / 排序与搜索（含 Quick Sort） | 8 |
| Greedy Algorithms / 贪心 | 3 |
| Backtracking / 回溯 | 4 |
| Dynamic Programming / 动态规划 | 8 |
| Bit Manipulation / 位运算 | 3 |
| Hard Problems / 难问题（仅 P vs NP） | 1 |

语言列表来自站点前端，共 **21** 种，按代码为：en、es、pt、fr、it、de、nl、pl、tr、id、vi、el、uk、ru、zh-Hans「简体中文」、zh-Hant「繁體中文」、ja、ko、hi「हिन्दी / Hindi」、ar、he。这比 Electronics 101 当时核过的 20 种多了印地语，与宝玉的说法一致。语言是页内切换，不是独立路径。

宝玉对交互的概括：每个数据结构和算法画成立体示意图，点「下一步」，图就跟着动一步；「快速排序」里 8 个方块、最后一块当基准，指针 i、j 移动并把小的换到左边；「最短路径」旁有一张表，从无穷大一步步更新到答案；「LRU 缓存」说明为什么要让链表和哈希表搭档。本批在打包文件里看到了 LRU 课的逐步文案（限 3 格、用哈希表 O(1) 找到节点、用双向链表卸下并放到头部、满了就淘汰尾部），以及动态数组课的「In real life」注（Python list / Java ArrayList / C++ vector）。示意图动画和伪代码高亮没有在本环境里逐步点过。

## 作者自己怎么说，以及和 Electronics 101 的关系

Dilum 11 月 22 日的原帖写：You don't need to memorize algorithms. You need to see them move. 并写 86 lessons、21 languages，站点就是现在的 [byte-sized-algorithms.vercel.app](https://byte-sized-algorithms.vercel.app/)。他在 [dilum.dev/primers](https://dilum.dev/primers) 把这批免费浏览器学习站归在 Primers 下，本批打开时列表是：Algo Lab、System Design、Protocol Explorer、Electronics 101、Backcountry 101、Learn ESP32、Learn Arduino、RoverKit。宝玉说这是 Dilum 最近一个多月做的一系列免费学习网站之一，托管费用由 Vercel 赞助；后一句是对先前介绍的转述，本批未重新核验赞助安排。

## 为何值得记

这不是模型发布，但和昨天的 Electronics 101 是同一作者、同一类「可在浏览器里动手看」的课，而且宝玉又写了长介绍。以后若要推荐算法可视化入门，或想对照 Dilum 这一批教学站，可以从这条笔记回去。

## 关键词

Algo Lab, Dilum Sanjaya, byte-sized-algorithms, 算法可视化, 简体中文, LRU, Quick Sort, P vs NP
