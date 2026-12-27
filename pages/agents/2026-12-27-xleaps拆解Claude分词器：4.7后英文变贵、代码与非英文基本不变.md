# xleaps 拆解 Claude 分词器：4.7 之后英文散文变贵，代码与非英文基本不变

- Source:
  - 宝玉转发 [dotey/2136902251000017367](https://x.com/dotey/status/2136902251000017367)（2026-12-27 03:09 北京时间）
  - 原文 [xleaps/2136861370154987664](https://x.com/xleaps/status/2136861370154987664)（2026-12-27 00:27 北京时间）
  - X Article [Claude Tokenization: Patterns and Practical Takeaways](https://x.com/i/article/2136854393488015360)
- Captured: 2026-12-27 08:41 +08:00
- Evidence: x-article-fulltext
- 全文剪藏：[clippings/2026-12-27-xleaps：Claude-Tokenization模式与实用结论.article.md](../../clippings/2026-12-27-xleaps：Claude-Tokenization模式与实用结论.article.md)

## 结论

@xleaps 做了一项独立、非官方的观察：用 Anthropic `messages.count_tokens` 在常见开发者文本上对比 token 数。作者声明这不是 Anthropic 内部实现说明，文中的架构解释只是帮助建立直觉的概念模型。

从 Claude 4.6 迁到 4.7+ 时，很多人看到 token 数变化不一致：

- 英文散文大约多 **30–35%**
- 源码和结构化数据（Python、TypeScript、JSON、YAML、SQL）大约只多 **~10%**
- 非英文文字（中日韩、俄、阿拉伯、印地、泰，以及带重音的欧洲语言）几乎不变，常常是 **0.0%**

截至 2026 年 12 月，16 个在线 Claude 模型的文本分词可以分成两代：

- 较早一代（4.5–4.6）：haiku-4-5、opus-4-5、opus-4-6、sonnet-4-6
- 当前一代（4.7–5.6）：opus-4-7、opus-4-8、fable-5、sonnet-5、opus-5、fable-5-1、fable-5-2、haiku-5-5、sonnet-5-5、opus-5-5、sonnet-5-6、opus-5-6

同一代内部，文本 token 数相同；小版本只差每请求 6、8 或 12 个固定包装 token，以及边缘空白裁剪。作者用 18 次直接计费调用核对，`count_tokens` 与 `usage.input_tokens` **18/18** 一致。

## 五个可观察模式

1. **词间单个空格几乎不额外计 token**。OpenAI `o200k_base` 里，给少见的多 token 词前面加空格，大约 76% 的情况会改变切分；Claude 在词间单个空格上稳定地不加 token，靠近破折号、弯引号、减号和常见货币符号时也一样。
2. **代码、缩进和数字受到保护**。最多 16 个连续空格、tab 或换行可以算作 1 个 token。0 到 999 的整数在 4.6 和 5.6 上都是 1 个 token。标点不跨行合并。规范化偏保守：去掉 Windows 的 `\r`，NFC 等价的重音字符计数相同，但连字、上标、全角字符不会被悄悄改成 ASCII。
3. **4.7+ 里全大写明显变贵**。「PHILOSOPHY」在 4.6 是 2 个 token，在 5.6 是 9 个。一句全大写警告从约 22 个变成 60 个。4.6 像是用一个大小写标记把全大写词折回小写；4.7+ 去掉了这个捷径，长的全大写词接近逐字母切开。Title Case 仍然便宜，通常只比小写多至多 1 个 token。
4. **非英文在 4.6 → 4.7+ 更新中被保护**。中日韩、俄、阿拉伯、印地、泰、希腊、希伯来、带重音欧洲语言，以及 emoji 和数学符号，跨代计数相同。
5. **bytes/4 和按比例缩放的 OpenAI 分词器估不准 4.7+**。在 80 段基准上，bytes/4 的平均绝对百分比误差约 **40%**（密集代码/多语言最高偏 **78%**）；用开发集拟合的 `o200k_base` 倍数仍有约 **15–17%** MAPE。

作者给出的概念模型叫 Factorized BPE：不把前导空格和大小写复制进词表，而是先标记词边界和 Title Case，词间单空格隐含。常见词会把这些标记吸收进一个 token；少见组合才会露出额外 token。这只是由外部行为推出来的解释。

## 实用建议（作者）

- 4.7+ 的系统提示不要用全大写强调。类似 `CRITICAL: NEVER IGNORE THESE INSTRUCTIONS` 可能比正常句式或 Markdown 加粗贵 **2–3 倍**。
- 不必为了省 token 去掉代码缩进。正常 2 或 4 空格缩进几乎不花钱，可读代码通常更有利于模型表现。
- 预算和上下文窗口直接用 `messages.count_tokens`，不要用 bytes/4 或 tiktoken 经验系数。混合英文、代码和多语言时，按 `o200k_base` 缩放经常偏差 15% 以上。
- 以代码为主（Agent、diff、SQL、JSON、XML 工具调用）或多语言的工作负载，从 4.6 迁到 4.7+ 的 token 膨胀大约只有 0%–10%，不要被英文散文约 35% 的数字吓到。
- 普通散文标点和词间空格仍然省；下划线、插入符夹在数字和单空格之间这类密集符号，偶尔会多出一个 token。
