# Anthropic 开源形式化验证语言 Rattle：从源码证明到 x86 机器码

- **Source**: [anthropics/rattle](https://github.com/anthropics/rattle) · [@dotey 拆解帖](https://x.com/dotey/status/2133981150892728435)
- **Captured**: 2026-12-19（北京时间）
- **Evidence**: `fulltext-verified`（已验读 GitHub 仓库主 README 与 @dotey 原帖）

## 一句话结论

Anthropic 以 Apache 2.0 开源研究预览版编程语言 **Rattle**（类 Rust、依赖类型），核心思路是押注「未来多数代码由 LLM 编写，模型也将越来越擅长写数学证明」，通过自研证明器 **AnTT** 与可执行的 **x86 + Linux 形式化模型**，把函数的 `requires`/`ensures` 正确性承诺一路证明到最终 x86 机器码。

## 核心架构与三大组件

仓库包含三个核心目录：

1. **`rattle/`（语言与验证编译器）**：语法类 Rust，支持在函数上以 AnTT 编写前置/后置合同（例如 `Vec::at` 由调用方证明 `index < length self.now`，从而省去运行时边界检查）。Rattle 在中间表示 **MIR** 上定义了完整形式化语义，合同被提升为 MIR 证明义务；自举的 O3 级验证后端每一步降级都必须证明保持语义等价，直至产出 x86 Linux 可执行字节。
2. **`antt/`（AnTT 依赖类型证明助手）**：类似 Lean 的证明器，既是合同与证明语言，也用于自举 Rattle 编译器。
3. **`x86-model/`（x86 处理器与 Linux 进程形式化模型）**：同时提供 Lean 与 AnTT 版本，可直接执行真实 Linux 内核与用户态程序，作为所有 Rattle 机器码证明的落地目标。

仓库还在 `skills/` 中附带了 **2 个 Agent Skills**（遵循 Agent Skills 规范），专门教 AI 编程工具编写 Rattle 代码与证明。

## 仓库内置演示与关键数据

- **已验证 zlib 解压库**：正确性规格仅约 500 行，三种实现（含手写内联 AVX-512 汇编）全部证明满足同一规格；Anthropic 初步测试中，整文件解压速度约为 **libdeflate 的 1.5 倍**（对比中最快的未验证库）。
- **已验证光线追踪渲染器**：从实数上的渲染方程一路证明到浮点、SIMD 与多线程实现；数百万物体的复杂场景性能与 Intel Embree 持平，小场景慢 20%–60%。
- **AnTT 数学规模验证**：几乎完整翻译并重检了 Lean Mathlib（**23 万+ 条定理**，仅差 88 条）；将 Levent Alpöge 与 Claude 的广义黎曼猜想 Lean 证明翻译为 **1.4 GB** AnTT 证明项并完成重检（README 明确注明该证明尚未经同行评审）。
- **x86 + Linux 可执行模型**：可在四核模型上从复位启动 Linux 7.0 至 shell（甚至嵌套虚拟机），运行 GCC、Python、带 JIT 的 Java、nginx、Doom 与 Lean（在模型内运行 Lean 反过来检验关于模型本身的证明）；但 Doom 渲染 70 帧约需 15 分钟。

## 与 Bret Taylor 的 Truss 对比

- 上月 OpenAI 董事会主席 Bret Taylor 发布的 **Truss** 同样在代码内写合同并由编译器校验，但 Truss 仅部分规则经 Lean 审查；
- **Rattle** 将整个编译器后端纳入语义保持证明，并配套可运行真实软件的 x86/Linux 形式化模型。

## 边界、信任基与使用门槛（避坑提醒）

- **明确标为研究预览**：README 开头声明不维护、不接受贡献、未经安全审计，**禁止用于生产或验证不可信/恶意代码**。
- **澄清社区传言**："增量编译 <100ms、比 Rust debug 快 10 倍"与"后端媲美 LLVM O3"在 README 中均为设计目标（aims for）或仅以 zlib/光追两例佐证，尚无系统编译速度实测。
- **未证明的信任基（TCB）**：① 源码到 MIR 的前端编译目前受信任；② 新写的 AnTT 内核尚未逐行审计且与 musl 静态链接；③ x86/Linux 模型与真实硬件/内核的一致性仅靠测试对照（README 坦承故意改错部分模型规则，许多示例仍能跑通）；④ 不覆盖运行时间、内存占用与时序侧信道攻击。
- **构建门槛**：仅支持 x86-64 Linux，需从源码自举数小时，跑全套测试需 **32 GB 内存与 100 GB 硬盘**。

## 2026-12-21 补充：@blackanger《Rattle 初探（上）》

- 宝玉转发了 [@blackanger 的 X Article](https://x.com/blackanger/status/2134330384112554252)（[宝玉转发](https://x.com/dotey/status/2134585949267042714)，2026-12-20 17:45 北京时间）。全文见 [clippings/2026-12-21-blackanger：Rattle初探——人类不再逐行看代码，Anthropic为何重造Rust（上）.article.md](../../clippings/2026-12-21-blackanger：Rattle初探——人类不再逐行看代码，Anthropic为何重造Rust（上）.article.md)。
- 出发点：Anthropic 11 月 25 日文章称 Claude 写的 Rust 版 Messages API 通过约 98% 测试，但用线上真实请求对比，只有约四分之一的输入新旧版本结果一致。作者由此问：如果人不逐行读 Agent 写的代码，凭什么判断改动可以上线（「黑灯软件工厂」）。
- 核心视角：引联合开发者 Ben Driscoll 在 Hacker News 的话「Rattle is a target language for AnTT code, and the agent is a compiler」。人写的是 AnTT 形式化规格（契约），Agent 自选算法、数据结构与内存布局，但要连同实现交出满足契约的证明。作者强调：生成可以有概率性，检查依据要独立于生成者。
- 防偷改题目：引 THREAT_MODEL.md，Agent 可能通过给调用方加前提（如输入不能为空）来绕开难证的情况；因此契约改动要人亲自看，且 specs/ 不能依赖 proofs/，证明里不能留洞、不能私自引入公理。
- 为何沿用 Rust：借用与生命周期信息能让验证器自动解决一部分分离逻辑证明义务；借用检查器参考 Polonius，内存语义与程序逻辑参考 MiniRust、RustBelt，中间表示沿用 Rust MIR。但 Rattle 自行划定兼容范围，即使加 #![dialect(Rust)] 也只是 Rattle 的 Rust 方言。
- 证明链路：普通 Rattle 中下标越界、整数溢出、浮点 NaN 等都要在编译时证明；AnTT 基于立方类型论，证明项由小内核复查，可并行、可缓存。MIR 一层证明契约，再由后端 IsCompiledFrom 定理把保证带到 x86/Linux 可执行文件：可执行文件的每次公平运行都要能对应到 MIR 的一次公平运行；quick、baseline、optimizing 三个代码生成器都须满足。借用检查器不在可信基里。
- 例子：zlib 解压三种实现共用一份规格，在未参与调参的 42 个公开文件上，项目报告初步解压速度约为 libdeflate 的 1.5 倍，但只在 Zen 5 上调过，缺 streaming 与预设字典。
- 文章标注「未完」，下篇预告讨论编译速度、形式化验证过的解析器为何仍有问题、黑灯软件工厂里人还需要看什么。

