# Fei Peng：英伟达真正的护城河是人，尤其是黄仁勋；CUDA 是一整套体验

- Source: [@dotey 转发](https://x.com/dotey/status/2121078844627292249)（2026-11-13 11:12 北京时间）[@fiigii](https://x.com/fiigii/status/2121055679259840982)（Fei Peng，2026-11-13 09:40 北京时间）
- 同批相关：[@dotey 引用 @zack_overflow 时写道](https://x.com/dotey/status/2121104362965537094)「Nvidia is nothing without its people」；[@dotey RT @suwakopro](https://x.com/dotey/status/2121337147613389074) 讨论若无 CUDA / 黄仁勋推销算力，AlexNet 和 scaling law 都会晚很多年，原帖引用 [@Thom_Wolf](https://x.com/Thom_Wolf/status/2121271570505072733)
- 背景人事：[2026-11-13-黄仁勋辞去英伟达CEO，CFO-Colette-Kress任临时CEO.md](agents/2026-11-13-黄仁勋辞去英伟达CEO，CFO-Colette-Kress任临时CEO.md)
- Captured: 2026-11-14 08:30 SGT @dotey 早批
- Confidence: 以下按 Fei Peng 长帖原文整理。作者自称在英伟达做了八年 CUDA 编译器、库和 DSL，从 Volta 做到 Rubin；身份和在职状态本批未独立核对。这是离职或去职背景下的个人判断，不是公司声明。

## 一句话

Fei Peng 认为，外界把 CUDA 理解成一门编程语言加一堆绑定英伟达 GPU 的软件，从而把「迁移成本」当成护城河，这是「极其天真」的。在他看来，CUDA 是英伟达做的一切：一门由独特客户体验定义的产品——写 CUDA 太难时有更简单的路径，代码不够快时有工程师来帮忙，单机不够时平台已经扩到数据中心，别人供不上晶圆和 HBM 时英伟达已经提前锁定产能。把这些人聚在一起、给出共同方向的，是黄仁勋。黄仁勋被推走「不会杀死英伟达的商业」，但「杀死了英伟达的灵魂」。

## 他怎么定义 CUDA

他先澄清：CUDA 不只是语言、编译器和生态锁定。

> When you find GPU programming too difficult, CUDA gives you an easier way. When your GPU code isn't fast enough, NVIDIA engineers respond and help you solve it. When a handful of GPUs can no longer push your technology forward, NVIDIA has already scaled its computing platform from desktops to massive data centers. When you need more data centers than anyone else can supply, NVIDIA has already secured wafer and HBM capacity years in advance to meet your demand.
>
> That experience is CUDA.

他把这种体验归到「英伟达每个人日复一日的工作」，而黄仁勋是把这些人聚在一起的人。

## 他怎么解释 CUDA 能做成

关键词是耐心、坚持和对愿景的承诺。大约 2006 年，英伟达押注未来需要远更强的算力，开始把 GPU 从图形处理器变成通用计算平台。他写，起初这是商业灾难：增加的成本损害利润率，市场没准备好，战略面临巨大怀疑和压力，包括来自董事会的质疑。黄仁勋坚持了下来。大约十年里，英伟达在商业回报尚不明显时持续投入 CUDA 的硬件、软件和开发者生态，直到深度学习到来时已经准备好。

文章结尾把去职写成对这种文化的伤害：「If this is how Jensen Huang is treated today, how will those of us who built CUDA be treated tomorrow?」「I love NVIDIA deeply, but I have to say it: NVIDIA is dead。」这是情绪判断，不是可核验的经营事实。

## 同批两条相邻评论

Hugging Face 联合创始人 Thomas Wolf（@Thom_Wolf）写：2012 年 AlexNet 是在两张英伟达游戏卡上训出来的，黄仁勋比几乎所有人都更早看出这意味着什么并押上公司；最近还在会上认真讨论他们约 400 美元的开源微型机器人该用哪块芯片、功耗多少；黄仁勋在 X 上的第一条帖就是押注开源模型。Wolf 的结论是：开源模型如果只有一个冠军，这一周本该是终点，但它们有数百万建设者，包括英伟达内部仍在让他们「keep building in the open」的人。

@suwakopro 引用 Wolf 后补了一句更强的反事实：没有 CUDA，当年 AlexNet 就训不出来，也就不会在 ImageNet 上拿第一，深度神经网络这条路线也就难获得资本；没有黄仁勋送钱推销算力卡，scaling law 这条路线也不会出来，「所有东西都要晚很多年」。这是评论，不是史料考证。

宝玉另用一句话引用了当时流传的「员工联名信」截图：「Nvidia is nothing without its people」。该截图后来被列为署名人的英伟达副总裁 Bryan Catanzaro 公开称为伪造，详见黄仁勋辞职笔记的 11 月 13–14 日后续，不要把那封信当成真实员工联名。

## 为何值得记

在 CEO 突然更替的背景下，这是一份从 CUDA 内部工程视角出发的护城河论述：护城河不在语法，而在「人 + 响应 + 产能预锁」拼出来的体验。可以和「CUDA 锁定」的常见说法对照着看；结尾「NVIDIA is dead」应视为态度，而不是结论。

## 关键词

CUDA, 护城河, Fei Peng, Jensen Huang, NVIDIA, Thomas Wolf, AlexNet
