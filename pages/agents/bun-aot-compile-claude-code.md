# Bun 的 AOT 编译与 Claude Code 性能提升：`bun build --compile` 和 `bun compile` 不是一回事

- Source: 宝玉 [dotey/2130539386123026490](https://x.com/dotey/status/2130539386123026490)（2026-12-09 13:45 北京时间）引用 [Jarred Sumner](https://x.com/jarredsumner/status/2130400680649359760)「Claude Code is now compiled ahead of time to native code with Bun」
- 讨论串：[lawson_ste3476 的纠正](https://x.com/lawson_ste3476/status/2130539809592795146)（宝玉 13:57 以 "FYI" 转发）→ [vkay81603481 贴文档](https://x.com/vkay81603481/status/2130554891445912024)（宝玉 14:52 回复"文档"）
- 文档（本批已读开头部分）：[Ahead-of-time compilation | Bun Docs](https://bun.com/docs/compiler/aot)（标注 experimental）
- Captured: 2026-12-10 08:30 北京时间 @dotey 批次
- Evidence: x-thread + Bun 文档部分核验

## 一句话

Jarred Sumner 宣布 Claude Code 已用 Bun **提前编译（AOT）为原生代码**：内存少 40%、CPU 少 40%、启动快 20%、二进制冷小 22%。讨论串里有人纠正"严格说不是编成原生机器码"，另一人贴出 Bun 新的 AOT 文档。两者说的是两个不同命令：**`bun build --compile`** 是把 JS 和运行时打成一个可执行文件（可加 `--bytecode` 预转 JSC 字节码），**`bun compile`**（= `bun build --compile --aot`）才是在构建时生成机器码、运行时不用 JIT。

## 三种方式对照（据 Bun 文档）

| 方式 | 运行方式 |
|---|---|
| `bun run` / `bun build --compile` | 从解释器起步，JIT 在运行中编译热点函数 |
| `bun compile --no-aot` | 可执行文件里带 JavaScript，用 JIT 跑 |
| `bun compile`（AOT，experimental） | 构建时为程序能到达的每个函数（含 npm 包）生成机器码，加进一份 Bun 运行时副本；**可执行文件运行时不用 JIT** |

## 文档列出的收益与代价

- 收益：启动更快（没有源码要解析、没有预热）；大应用内存更少（进程里没有字节码、JIT 代码和性能分析数据）；有类型的代码更快（属性访问变成固定偏移的一次加载，类似 Go/Rust 的结构体字段）；小程序文件更小（去掉 `bun` CLI 和 JIT），大程序的机器码可能抵消这一点，`--trim` 可去掉不用的 Bun API。
- 代价：构建更慢、构建间不缓存；**无类型代码可能比 JIT 慢**（JIT 靠运行时观察对象形状，AOT 要在构建时证明，证明不了就退回运行时查找；`bun compile --explain` 列出这些位置）；类型错误会让构建失败（`bun run` 不检查类型）。
- 不适合 AOT 的情况：热点是无类型 npm JS；跨平台构建（只能为本机平台编译）；库用 `new Function` 生成热点代码；依赖改写内置对象方法；大量运行时 WebAssembly；需要断点调试。
- 串里 vkay 的说法："把他当 golang 就行了，带 gc runtime 的机器码，不过为了兼容性他还是带了完整的 jsc，以兜底动态代码"。

## 为何值得记

对用 Bun 分发 CLI / Agent 工具的人，关键是分清打包（`--compile`）和真正的 AOT（`bun compile`）。Claude Code 的四项数字说明 AOT 对大型 CLI 的启动和内存有实际收益，但未类型化代码可能变慢，需要两种方式实测对比。

## 关键词

Bun, AOT, bun compile, bun build --compile, bytecode, JIT, Claude Code, 启动性能, 宝玉
