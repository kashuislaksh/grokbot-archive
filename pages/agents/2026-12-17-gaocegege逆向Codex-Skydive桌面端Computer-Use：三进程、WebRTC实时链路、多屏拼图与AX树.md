# gaocegege：Codex 里的 Skydive 是如何实现桌面端 Computer Use 的

- Source: 宝玉推荐 [dotey/2133228456020254807](https://x.com/dotey/status/2133228456020254807)（2026-12-16 23:51 北京时间），引用 [@gaocegege 帖](https://x.com/gaocegege/status/2133105251935007214) → 博客 [gaocegege.com/Blog/genai/codex-skydive](https://gaocegege.com/Blog/genai/codex-skydive)（2026-12-15，CC BY-NC-SA 3.0）
- Captured: 2026-12-17 08:37 北京时间 @dotey 批次
- Evidence: fulltext-verified（已读博客全文；内容来自作者对本地二进制的静态逆向，未经 OpenAI 确认）

## 背景

作者查看 Codex 桌面端本地交付产物，发现内置代号 Skydive（历史别名 Hyperdrive）的原生 macOS 应用，Bundle ID `com.openai.sky.dive`，要求 macOS 26 及以上，负责让模型实时观看屏幕、接收语音并直接操作桌面。分析对象是 `Skydive.app`、`SkydiveHelper.app` 与宿主 Electron 包 `app.asar`。

作者归纳早期同步截屏式桌面 Computer Use 的三个限制，Skydive 的架构基本围绕它们展开：多轮往返延迟高；多屏高分辨率与视觉 token 预算难兼顾；实时桌面上用户移动鼠标或敲快捷键，会让基于上一帧算出的坐标点偏。

## 进程架构

- 宿主 `ChatGPT.app`（Electron）：负责分发、配置与入口。启动时校验内置 Skydive 的 `CDHash`，同步到 `~/.codex/skydive/Skydive.app` 后做 `--verify --deep --strict` 验签；通过 `/tmp/codex-skydive-*/settings.sock` 的 Unix Domain Socket 加一次性 token 收发 NDJSON 控制消息。设置页里的 Skydive 配置项由原生进程提供描述结构、宿主动态渲染。
- `SkydiveHelper.app`：约 255 KB 的沙盒 LaunchAgent，开机常驻，用 Carbon API 注册全局热键（可临时借用 Spotlight 或输入法切换键），主程序未运行时由它拉起；XPC 连接时校验对端签名与版本。
- `Skydive.app`：约 18.2 MB 的原生 Swift + Metal 二进制，开启 Hardened Runtime 但不开沙盒，以便申请屏幕录制、辅助功能权限。升级时宿主先发 `update-if-idle`，再 `--retire-agent`，然后原子替换。
- 登录不另起 OAuth，而是拉起 `codex app-server` 子进程经 stdio JSON-RPC 复用宿主凭据。

## 建连与传输

- `POST /realtime/sd` 用 `application/json`（整包上限 10 MiB）把会话初始化与 SDP 协商合并：`session` 携带不超过 8 MiB 的启动快照（`state_snapshot` 上限 7 MiB，自定义指令上限 32 KiB），`transport` 放 SDP offer。
- 媒体锁定 Opus 音频（48 kHz 立体声）与 H.264 视频，硬编码开启 DTLS 1.3 并入 ICE 检查等选项以降低首帧时延。
- 带外预协商 SCTP 0 号流作为 JSON 控制通道，省去 DCEP 握手。
- `WebRTCReservation` 提前取回预留票据，加密存在本地 SQLite `rtc_reservation` 表；下次启动直接复用，过期则回退常规建连。

## DataChannel

- 等服务端 `session.created` 并核对会话 ID、`state_revision` 后才就绪。
- 单条 JSON 事件上限 64 KiB；大块状态、历史分页、最大 8 MiB 的附件按 `index/count/data` 分片顺序传输。
- 服务端用 `computer.commands`（begin/delta/ready/cancelled）流式推送增量指令；高危动作前推送 `computer.safety.*`。
- 每帧 H.264 在 SEI 里写入采集时刻 NTP 时间戳，服务端回传时原样带回，客户端 `AVASTiming` 把端到端耗时拆成 12 个阶段，经 `telemetry.report` 上报。

## 多屏与 AX 树

- `MultiDisplayComposition`：鼠标所在显示器作为高清大图（红框标出），其余显示器缩成侧边缩略图条放进同一帧；点缩略图即可切主视图。
- `DisplayFrameFence`：切屏时递增画面代际，拦截基于旧屏幕坐标的过期动作（`StaleDisplayInput`）。
- AX 通道：`AXEnablementAssertion` 为主动为 Electron/Chromium 开启无障碍树；`ComputerUseCore` 做 9 项精简（标题关联控件、拍平冗余容器、裁剪不可见子树、链接转短 Markdown 等），只把与上一版的 diff 喂给模型。
- 浏览器自动化 `cua_repl` 把同一份 Swift `ComputerUseCore` 编译成 Wasm 复用，桌面端与浏览器端看到一致的结构化上下文格式。

这与宝玉 12-17 03:03 的回复一致：Skydive「持续看屏幕」用于感知，真正操作时借助无障碍树（AX）。见 [Skydive 卡片](2026-12-15-ChatGPT推出Skydive：语音实时操作Mac，官方称快10倍以上但很耗额度.md)。

## 输入与共享控制

- 四种输入后端：`CGEvent`、`CGEventPointerLock`、`IOHIDPostEvent`、`IOHIDManager`；按系统指针加速曲线插值相对位移。
- 双光标分离：用户物理指针与模型虚拟光标分开渲染。
- 物理输入抢占：`EventTap` 检测到用户介入，立即释放按住的修饰键和鼠标按钮，向云端发 `computer.input.nack`，要求丢弃未执行指令，看到新画面再规划。
- `SecureInputFocus` 防止在密码输入等安全输入状态下注入；`SystemFocusStealPreventer` 拦截焦点被抢；云端 `GuardianCard` 审批高危动作，本地 `ClickPacing` 可在点击前倒计时复核。
- `SoftLink`：运行期遍历系统与私有框架符号表，用 SipHash 匹配符号名动态绑定，二进制里不留明文私有 API 名。

## 本地存储与其他模块

- 任务状态与记忆以本地 SQLite（`user_version=4`）为主，带乐观锁版本号的 `state` 表与 `pending` 队列保证断网重连一致。
- 模型通过本地 VFS 读写任务笔记与跨会话记忆（`memory.md`、`preferences.md`），密文存 `files` 表；历史截图与音频在 `history_blobs`，单条上限 8 MiB，云端按需分页或分片拉取。
- `ink` 指令可在桌面透明覆盖层或最多 32 个 `CanvasWindow` 上画矢量标注；`SkyPermissions` 在系统设置旁显示权限引导浮窗。
- 二进制内还有基于 TLS 证书摘要配对的跨机远程桌面模块（`RemoteDesktop`），可把另一台主机的画面拉到本地并转发模型指令。
- 日志文案在编译期被替换为哈希索引。

## 作者结论

Skydive 不是在截图脚本上小修小补，而是按实时音视频客户端的标准重构了整条 Computer Use 链路；代价是与 macOS 26 和私有系统接口绑定很深，几乎没有跨平台复用空间，每次系统大版本更新都会带来适配成本。
