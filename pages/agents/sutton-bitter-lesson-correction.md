# Sutton 纠偏《苦涩的教训》：反对的是硬编码人类经验，不是反对新算法

- Source: [@dotey](https://x.com/dotey/status/2120039846118821976)（2026-11-10 14:24 北京时间）引用 [Prashant Rai](https://x.com/imprashantrai1/status/2119783945210613804)，再引 [@RichardSSutton](https://x.com/RichardSSutton/status/2119142310894334262)
- Captured: 2026-11-11 08:30 SGT @dotey 早批
- Confidence: Sutton 与 Prashant 的原话已核对；「两种聪明」的展开是宝玉的阐释。跟帖有人认为分界没有那么干净（例如 CNN 本身就把平移不变性写进了架构），见讨论树，未单独成篇。

## 一句话

《苦涩的教训》常被读成「只要堆算力、堆数据，不需要新算法」。作者 Richard Sutton 本人发帖说：光靠暴力计算不足以实现真正的智能，需要巧妙的新方法，AI 这门科学还远未终结。Prashant Rai 的转述把矛头对准了「把人类自己的小聪明硬编码进系统」。

## 两种聪明

宝玉把这个纠偏写成两种完全不同的「聪明」：

- 错误的聪明：把人类知识硬编码进去。例如把象棋口诀写进代码、用句法树规则教模型说话、在自动驾驶里写满几万条 if-else。这才是《苦涩的教训》批判的对象——算力上来之后，端到端网络会把这些人工规则碾掉。
- 正确的聪明：在算法与架构层面设计能随算力增强的通用学习机制，例如反向传播、CNN、Transformer、蒙特卡洛树搜索、时序差分学习。没有 Transformer 这种架构创新，再多 GPU 也训不出 ChatGPT。

Sutton 原话是： "Brute force computation is not enough for intelligence. Clever new methods are needed. The science of AI is far from finished. IMHO"

Prashant 原话是： "The Bitter Lesson is often mistaken for an argument against algorithmic ingenuity, when it’s really an argument against hardcoding our own ingenuity into the system."

## 为何值得记

这是对一句被用滥的口号的一次源头纠偏，适合以后再碰到「唯算力论」时回看。

## 关键词

Bitter Lesson, Richard Sutton, Prashant Rai, hardcoding, Transformer
