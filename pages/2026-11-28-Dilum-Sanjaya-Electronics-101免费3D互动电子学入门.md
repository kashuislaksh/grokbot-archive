# Dilum Sanjaya：Electronics 101 免费 3D 互动电子学入门

- Source: [@dotey 长帖](https://x.com/dotey/status/2126157234144989236)（2026-11-27 11:32 北京时间），引用 [@DilumSanjaya 原帖](https://x.com/DilumSanjaya/status/2118386789169938562)（2026-11-05 16:55 UTC）
- 当前站点：[electronics-101-six.vercel.app](https://electronics-101-six.vercel.app/)（已打开首页、课表与两节课页）
- 旧址仍在：[electronics101.vercel.app](https://electronics101.vercel.app/)（已打开；页面仍按 48 节、7 条学习路径来写，不要和 six 站搞混）
- 原帖演示视频：https://x.com/DilumSanjaya/status/2118386789169938562/video/1 （本批未审看）
- Captured: 2026-11-28 08:30 北京时间 @dotey 早批
- Confidence: 68 节、10 个单元、含简体中文在内的 20 种语言，已与当前 six 站首页课表链接和前端语言列表核对。11 月 5 日原帖确实写「48 lessons, 13 languages」。宝玉写的上线后次日补到 20 种语言、11 月 18 日再加 20 节（运放、555、逻辑门），本批没有逐条打开 Dilum 的更新帖去核对日期，只确认现在的课表已经包含这三块，总数也到了 68。3V / 220Ω / 4.5 mA 的课堂例子来自宝玉长帖；本批打开了对应课页 [/led-burn](https://electronics-101-six.vercel.app/led-burn)（Too much current），但抓取环境没有 WebGL，3D 工作台和实时电流读数未能复核。他提到的其他学习站（Arduino、ESP32、网络协议、野外生存、机器人小车、系统设计、算法可视化、家庭用电）本批没有打开。

## 一句话

Dilum Sanjaya 做了一个免费、不用注册、浏览器就能打开的电子学入门站：每节课是一个可改元件的 3D 电路，从闭合回路讲到逻辑门和计数器，界面可切到简体中文。宝玉写了一篇很细的介绍，适合当「从哪下手」的入口，而不是教材替代。

## 站点现在是什么样

six 站首页课表可以点出 **68** 个课页，分 **10** 个单元，节数如下：

| 单元（站点英文名 / 宝玉的叫法） | 节数 |
|---|---|
| Basics / 基础（含面包板和万用表） | 9 |
| Resistors / 电阻 | 10 |
| LEDs & diodes / LED 和二极管 | 8 |
| Capacitors / 电容 | 9 |
| Switches & buttons / 开关 | 4 |
| Transistors / 三极管 | 6 |
| Sensors / 传感器 | 7 |
| Op-amps & comparators / 运算放大器 | 5 |
| The 555 timer / 555 定时器 | 4 |
| Logic & digital / 逻辑门 | 6 |

语言列表来自站点前端打包文件，共 20 种，其中包括 zh「简体中文」（tag zh-CN）和 zh-TW「繁體中文」。本批用 /zh 去打开返回 404，语言是页内切换，不是独立路径。

宝玉对交互的概括，和已打开课页的文字说明相符：每节课是一个能动手改的小电路；可以点高亮元件替换；讲电压、电流、电阻时用「伏特在后面推、欧姆捏着水管、挤过去的是安培」作比方，并有一栏「计算」展示公式。他还写每个电路能在两种搭法之间切换——一种元件放大、导线加粗、摆得像电路图，一种搭在面包板上。本批因没有 WebGL，没有亲手切过这两种视图。

「Too much current」课页的导语是：LED 过了正向电压之后不知道该停，电流会冲上去。宝玉举的例子是 3V 电池、220 欧电阻、LED 上 4.5 毫安，电阻换得越小电流涨得越快，换成短接线就会超过 LED 能承受的上限。这一串数字以他的帖文为准。

## 作者自己怎么说，以及宝玉补充的背景

Dilum 11 月 5 日的原帖还写 48 节、13 种语言，演示视频也在那条下面。他后来说，做这个是因为有人告诉他，之前的 Arduino 和 ESP32 学习 App 被学校拿去教孩子，所以想做一份更基础、把基本概念讲清楚的课。宝玉补充：这是 Dilum 一个多月里做的一系列学习网站之一，托管费用由 Vercel 赞助；Arduino、ESP32 和野外生存那几个，作者写过是用 Opus 5.5 做的，机器人小车写的是 Fable 5.2；Electronics 101 那条原帖没有写用了哪个模型。这些模型归属都是宝玉对作者先前帖文的转述，本批未逐站核对。

另有一个仍在线的旧址 [electronics101.vercel.app](https://electronics101.vercel.app/)，标题和大纲还是 48 节、7 条学习路径，没有运放 / 555 / 逻辑门这后面三个单元。若要按现在的 68 节来学，应使用宝玉给出的 [electronics-101-six.vercel.app](https://electronics-101-six.vercel.app/)。

## 为何值得记

这不是模型发布或 Agent 技巧，但宝玉专门写了长介绍，而且站点本身已经做到免费、多语言、可在浏览器里改电路。以后若要推荐「电子学从哪入门」，或想对照 Dilum 这一批用前沿模型做的教学站，可以从这条笔记回去。

## 关键词

Electronics 101, Dilum Sanjaya, 3D lessons, breadboard, 简体中文, Vercel, Opus 5.5, Fable 5.2

## 相关（2026-11-29 @dotey 早批）

同一作者 Dilum Sanjaya 的算法可视化站 Algo Lab（86 节、14 个单元、21 种语言，含简体中文和印地语）由宝玉另写长介绍，见 [2026-11-29-Dilum-Sanjaya-Algo-Lab免费算法可视化课.md](2026-11-29-Dilum-Sanjaya-Algo-Lab免费算法可视化课.md)。

