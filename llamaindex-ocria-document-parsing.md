# LlamaIndex 公开 OCRia-1 与 OCRia-nano-1：文档转 Markdown 的开权模型

- Source: [@dotey 长帖](https://x.com/dotey/status/2125317908326744410)（2026-11-25 03:57 北京时间），引用 LlamaIndex 创始人 [@jerryjliu0/2125266115874144473](https://x.com/jerryjliu0/status/2125266115874144473)（2026-11-25 00:31 北京时间）
- 本批已打开：[OCRia-1 博客](https://www.llamaindex.ai/blog/parse-ocria-1)、[OCRia-nano-1 博客](https://www.llamaindex.ai/blog/introducing-ocria-nano-1)、[OCRia-1 模型卡与许可证](https://huggingface.co/llamaindex/OCRia-1)、[OCRia-nano-1 模型卡](https://huggingface.co/llamaindex/OCRia-nano-1)、[nano 技术报告 PDF](https://www.llamaindex.ai/ocria/ocria-nano-1-report.pdf)、[Qwen3.5-4B 模型卡](https://huggingface.co/Qwen/Qwen3.5-4B)
- Captured: 2026-11-25 08:30 北京时间 @dotey 早批
- Confidence: 发布时间、架构、许可证门槛和主要分数已与官方博客、模型卡、许可证正文和 nano 技术报告核对。ParseBench 由 LlamaIndex 维护；olmOCR-bench、PulseBench-Tab、fr-bench-pdf2md 的题库来自外部，但卡片和博客里的分数仍是 LlamaIndex 自己跑、自己整理的，本批未见第三方复现。宝玉写 LlamaParse「每月送 1 万积分、换上 OCRia-1 后价格不变」，本批未打开计价页，不写入正文当作已核实。

## 一句话

LlamaIndex 把两款文档解析模型的权重放到了 Hugging Face：旗舰 **OCRia-1**（40 亿参数视觉语言模型，面向复杂表格、图表和公式，需 GPU）和 **OCRia-nano-1**（合计 810 万参数的 CPU 流水线，走开源解析器 LiteParse）。OCRia-1 从阿里的 **Qwen3.5-4B** 微调而来。个人、研究和小公司可以按修改版 Open RAIL-M 免费使用；上年营收或累计融资超过 200 万美元，或拿去提供与 LlamaParse / LlamaCloud 竞争的解析服务，都要另买授权。

## 时间线

- **2026-10-22**：官方博客介绍 OCRia-1，并写它当天已在 LlamaParse 中提供。
- **2026-11-23**：发布 OCRia-nano-1 博客，并开放 nano 权重。
- **2026-11-24**：Jerry Liu 宣布开放 OCRia-1 权重，称这是两天内的第二次开权发布；同时给出 Hugging Face、Ollama 和 LlamaParse 链接。本批对 Ollama 页做 HEAD 时返回 405，未读到正文。

## OCRia-1

模型卡写明：OCRia-1 starts from Qwen3.5-4B（该基座为 Apache-2.0）。训练数据约 **100,979** 页，后训练是监督微调加带可验证奖励的强化学习（博客称 RLVR）。它把一页图像写成 Markdown，表格用 HTML，并保留上标、下标、删除线、下划线和勾选框等格式，公式写成 LaTeX，图表则抽成带行列标签的数据表。

博客给出的 ParseBench（35B 以下对照）整体分为 **87.4**，比第二名 LightOnOCR-3-4B 的 75.3 高 12.1 分；图表 85.1 对 66.1，格式 83.4 对 67.9。表格方面，它在博客列出的四项里都领先，其中包括三个外部基准：olmOCR-bench 表格 92.9 对 92.1（Chandra-OCR-2），PulseBench-Tab 84.1 对 82.4，fr-bench-pdf2md 长表格 83.2 对 80.6。模型卡补了 350 亿参数的 Infinity-Parser2-Pro：在报告按统一 1,288 px 渲染的 olmOCR-bench 八类官方总分上，OCRia-1 是 **83.5**，Infinity-Parser2-Pro 是 83.2。带视觉定位的 ParseBench 2 完整榜上，模型卡写 OCRia-1 得 **85.24**，61 个系统中排第 7，开放权重 23 个里排第 1。

速度数字来自 LlamaParse 的优化服务栈（单张 B200，混合量化加推测解码和定制内核）：单请求约每秒解码 **4,700** 个 token，64 路并发每秒约 **10.2** 页。Hugging Face 上放的是未优化的 BF16 权重；模型卡写用标准 vLLM 跑单页大约每秒 320-330 个 token，比优化栈慢约九倍（另一处写作优化栈大约快十倍）。本批未在模型卡上找到宝玉所写「约 10GB」的体积数字，故不收录。

## OCRia-nano-1

nano 不是单个小模型，而是七个组件合计 **8.1M** 参数：行检测、脚本路由，以及拉丁、CJK、从右到左和「world」四套识别器，再加上约 **4.27M** 的联合表格/版面模型 LayoutNet。电子版 PDF 尽量读自带文字层，只对扫描件和缺字区域做识别。输出可走 Markdown、JSON 或纯文本。官方写它没有图表模型，图表会原样留成图片。

在 ParseBench-2 上，技术报告给出（均为作者自测）：nano **59.2**（表格 59.5，图表 3.1），同表里 LiteParse 默认 Tesseract 配置是 48.7，Datalab 的 Indra 1.1.2 是 55.1，Marker (fast) 是 52.5；同一基准上作为教师模型的 OCRia-1 是 87.0。16 个 vCPU 上吞吐 **27.8** 页/秒，是该 Tesseract 配置（14.2 页/秒）的两倍；单核平均每页 426 毫秒（博客还写 90% 的页在 862 毫秒内完成）。博客开头的「比默认 Tesseract 快 2-5 倍以上」是宣传句，和技术报告里「吞吐两倍」应分开读。模型加 ONNX Runtime 一次下载约 60-75MB；执行 lit models pull ocria-nano 之后，LiteParse 默认改用它。也支持 Node.js；模型卡还写了浏览器 / WebAssembly 路径。

常用命令（官方博客）：

    pip install liteparse
    lit models pull ocria-nano
    lit parse doc.pdf --format markdown

## 许可证

两款权重都是 LlamaIndex 在 AI Pubs Open RAIL-M 上改过的许可证。OCRia-1 许可证 Attachment A 的限制是：

- 你（或所属机构）上一年度总营收超过 **200 万美元**，不能免费用于个人使用和「研究目的」之外的用途；
- 累计股权或债权融资超过 **200 万美元**，同样如此；
- 无论公司大小，都不能用它提供与 LlamaIndex 产品（包括 LlamaParse、LlamaCloud）竞争的文档解析 / OCR / 字段抽取服务（研究目的除外）。

「研究目的」包括非商业研究、评测，以及不进入面向第三方产品或生产流程的内部研发。许可证还规定：除研究目的外，不得用模型输出（例如蒸馏）训练同类派生模型。LiteParse 本身是 **Apache 2.0**，不受上述权重许可限制。

## 关于「有没有 Qwen3.5-4B」

[@mschinamodel](https://x.com/mschinamodel/status/2125318570657890762) 在宝玉长帖下提醒：阿里开源的是 Qwen3 系列，没有 Qwen3.5-4B，表述可能信源出错，并且自家榜单自测分数参考意义有限。宝玉回了一句，并贴出 [huggingface.co/Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)。本批打开该页，模型卡写它是带视觉编码器的因果语言模型，**Number of Parameters: 4B**，上下文原生 262,144、可扩展到约 101 万 token。因此「不存在 Qwen3.5-4B」这一疑点不成立；「ParseBench 等分数主要是官方自测」这一提醒仍然成立。

## 关键词

LlamaIndex, OCRia-1, OCRia-nano-1, LiteParse, LlamaParse, Qwen3.5-4B, document parsing, OCR, Open RAIL-M
