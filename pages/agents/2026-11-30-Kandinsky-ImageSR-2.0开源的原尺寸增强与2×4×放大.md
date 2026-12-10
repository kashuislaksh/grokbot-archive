# Kandinsky ImageSR 2.0：开源的原尺寸增强与 2×/4× 放大

- Source: 宝玉引用评测 [@dotey/2127178148689109172](https://x.com/dotey/status/2127178148689109172)（2026-11-30 07:09 北京时间），引用 [@lencx_/2126831339710403045](https://x.com/lencx_/status/2126831339710403045)（2026-11-29 10:09 北京时间，原帖有演示视频，本批未审看）
- 已打开：Hugging Face 模型页 [kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)（与其 README 一致）
- 原帖还给出在线演示：https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo（本批只解析了短链，没有打开演示页，也没有运行模型）
- Captured: 2026-11-30 08:30 北京时间 @dotey 早批
- Confidence: 参数量、磁盘体积、H100 耗时和显存峰值以本批打开的模型卡为准。宝玉的「8.1 GB 模型文件、大约 16G GPU 显存」是他本地实测，与模型卡上的 7.39 GiB / 9.35 GiB 不是同一组数字，分开记录。效果评价分别来自 lencx 原帖和宝玉的本地试用，本批没有自己跑图。

## 一句话

Kandinsky Lab 开源了 ImageSR 2.0：可以在原尺寸下做增强，也可以把宽高放大到 2 倍或 4 倍。不用写提示词，创造力参数 0–8 可调；核心 Transformer 约 4B 参数，MIT 协议。宝玉说自己已经在本地试过，效果相当不错，但资源占用也明显。

## 官方模型卡里的规格

模型卡写：这是一套 Diffusers 打包，支持原分辨率增强（×1）以及 ×2 / ×4 放大。BF16 Transformer 带有预计算的 zero-text conditioning，以及 26 个时间步的 visual modulation；**Transformer 在磁盘上是 7.39 GiB**，模型大小写为 **4B params**。创造力参数在每个尺度上都是 0–8，默认 4。

H100 80GB 上、1024×1024 输入、25% overlap、每次一个 tile、Creativity 4（×1 用 `t = 0.025`）的测量（三次预热后的中位数，不含导出 PNG）：

| 尺度 | Eager | Compiled |
| --- | --- | --- |
| ×1 | 0.327 s | 0.172 s |
| ×2 | 2.86 s | 1.46 s |
| ×4 | 7.96 s | 4.04 s |

compiled ×4 的 PyTorch 显存峰值是 **9.35 GiB**。从 2048×2048 放到 8192×8192 的配对 compiled BF16 运行，单卡 19.56 s，双卡 11.88 s。

许可证：Transformer 和 pipeline 是 MIT；捆绑的 VAE 来自 Apache-2.0 的 `black-forest-labs/FLUX.1-schnell`。因此「核心权重 MIT」成立，但整包并不只有 MIT。模型卡还提供 ComfyUI 安装和 GGUF 目录下的 Python wheel。

## lencx 和宝玉怎么说

lencx 的概括与模型卡大体相符：不用提示词、也不需要庞大的文本编码器，只需调 0–8 档创造力，在「忠实原图」和「补全细节」之间找平衡；发丝、织物纹理和物体边缘还原不错，但原本就高度模糊的小字或五官，推断出的细节仍会有偏移。他写的 H100 上 1K 放 4K 峰值显存约 9.35 GB、编译后约 4 秒，与模型卡一致。演示视频未审看。

宝玉引用后说：已经本地实测过，效果很好；不过资源消耗也相对较大，**8.1 GB 模型文件以及大约 16 G GPU 显存**。这两个数字与模型卡上的 7.39 GiB（仅 Transformer）和 H100 compiled ×4 峰值 9.35 GiB 不同，可能包含他本地的完整权重、VAE 或未编译运行，本批没有复现，只作为他的实测记录。

## 关键词

Kandinsky, ImageSR, super-resolution, upscaling, Diffusers, ComfyUI, lencx, 宝玉

