# ChatGPT 推出 Skydive：语音实时操作 Mac，官方称比原电脑操作快 10 倍以上，很耗额度

- Source:
  - 宝玉 [dotey/2132572492434682273](https://x.com/dotey/status/2132572492434682273)（2026-12-15 04:24 北京时间），整理帖全文，附 140 秒视频（未看），引用 [OpenAI 发布帖](https://x.com/OpenAI/status/2132557293476823050)
  - 宝玉回复 @jxnlco [dotey/2132572873143255510](https://x.com/dotey/status/2132572873143255510)（04:26）
  - 宝玉 [dotey/2132577002725020126](https://x.com/dotey/status/2132577002725020126)（04:42）：折千纸鹤案例
  - 宝玉 [dotey/2132608578628268226](https://x.com/dotey/status/2132608578628268226)（06:48）：帮助残障人士操作电脑的案例，引用 [OpenAI](https://x.com/OpenAI/status/2132580140375040288)
  - 宝玉列出的来源（本批未打开）：[OpenAI 博客](https://openai.com/index/meet-skydive/)、[帮助页](https://help.openai.com/articles/20001745)、[系统卡附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)
- Captured: 2026-12-15 08:35 北京时间 @dotey 批次
- Evidence: x-thread（依据宝玉整理帖；速度与测试数字为 OpenAI 自测）

## 是什么

OpenAI 在 12 月 14 日于 ChatGPT 的 Mac 桌面版推出 Skydive。用户打字或直接说出要求，它看着屏幕点鼠标、敲键盘、切应用把活干完，用户能实时看着它做，随时插话改方向。宝玉的描述：「有点像原来的 Live Chat + Computer Use，通过视频和你实时交互，然后还可以操作你的电脑。」OpenAI 说它比 ChatGPT 现有的电脑操作快 10 倍以上，不额外收费，但很耗额度。

## 谁能用

目前只有 Mac 桌面版，逐步推送。可用的是 Pro 用户（100、200、500 美元三档，欧洲经济区、英国、瑞士除外）和 ChatGPT Business 的高级席位（不限地区）。Plus 用不了，仍只能用原来较慢的 Computer Use。Windows 和上述地区的 Pro，OpenAI 只说「很快」。

## 额度

Skydive 与 Codex 等共用一份额度（当天 ChatGPT 刚合并 Chat 与 Work）。官方换算：整周额度全花在 Skydive 上，Pro 100 能用 5 小时，Pro 200 能用 10 小时，Pro 500 能用 25 小时，Business 高级席位 5 小时。开着就计时，后台听着、用户没说话也算；用到一半暂停一次询问是否继续；用光后 Pro 可买 credits。Pro 500 可切「最快」档，全花上每周只够 2.7 小时，消耗约是默认档的 9 倍。

宝玉回复 @jxnlco 对 Skydive 的看法：「但是太贵用不起」[帖](https://x.com/dotey/status/2132572873143255510)。

## 快在哪

以前的电脑操作是截图、发给模型、决定动作、再截图的循环。Skydive 把整个桌面画面当视频实时传给模型，语音也以音频流直接送入，所以用户话没说完它往往已开始第一步。

- 从看到新画面到做出点击的反应时间：默认档比现有电脑操作（GPT-6.1 Terra 的 Fast 档）快 17 倍，最快档快 26 倍。
- OSWorld 2.1：每个任务约 2 分钟，原来要 11 分钟，人类中位数 1.6 小时；准确率官方只说「和原来相近」。
- 模型：博客只说来自 GPT-6 家族，系统卡写明是 GPT-6.1 Terra，与现有电脑操作同一模型，快是因为整条链路重做。TechCrunch 报道研究员 Hanson Wang 说最快档每分钟能点 300 次。
- 它还能在屏幕上画圈、写字、标注，例如圈出修图软件里该点的位置，让用户自己学。

## 开关与接管

更新桌面版后，点左下角头像右边的新图标，按提示打开「屏幕录制」「辅助功能」权限，用语音再给麦克风权限。默认 Control + 空格唤出，Command + D 切换语音和打字。停止：点停止按钮，或 1 秒内按两次 Esc。帮助页写，动鼠标或打字会让它暂停，但有些动作可能仍在继续，停手后它可能又接管指针。发消息、永久删除文件前它会停几秒请用户确认。

## 隐私与安全

OpenAI 说 Skydive 的屏幕图像、视频和麦克风录音一律不存，也不拿去训练；例外是安全检查标记出问题时，可能保留语音文字记录、屏幕内容文字摘要和操作记录。系统卡：18 名红队测试员找到 31 个问题，修补后复测其中 24 个，仍有 6 个能完全复现、2 个部分复现；「未经授权对外发消息」一项比在 Codex 里略有退步。

## 与别家比较（宝玉整理）

DeepSeek 同日发布的电脑操作要装客户端，后台模拟点击，走 API 按 Token 付费。Claude 在 Cowork 和 Claude Code 里也能操作 Mac，9 月起有后台模式。Google 当天的新 Gemini agent 在自己的浏览器里办事，不碰桌面。Skydive 的路线是在用户眼前的屏幕上干活，靠速度和语音边看边指挥。

## 案例

- 折千纸鹤：Skydive 根据用户进度控制教学视频。宝玉：「杀鸡用牛刀的感觉」[帖](https://x.com/dotey/status/2132577002725020126)，引用 [@案例帖](https://x.com/i/status/2132561445179314680)。
- 残障人士：OpenAI 发布 @TheSteveWay 第一次试用 Skydive 的视频，他说如果身体开始衰退时就有这个工具，不会经历那么多精神上的痛苦和自我贬低。宝玉：「一个 Skydive 特别好的案例，帮助残障人士操作电脑，AI 就是应该更多的帮助人类。」[帖](https://x.com/dotey/status/2132608578628268226)

## 追加（2026-12-16 @dotey 批次）：案例与定位讨论

- 实时标注辩论：宝玉转发一个 Skydive 案例，在总统辩论上实时叠加事实核查、谎言计数和肢体语言分析，称「一个很好的 ChatGPT Skydive 案例」。原帖作者称演示运行流畅、实时，并认为以后的辩论转播都会这样。[宝玉帖](https://x.com/dotey/status/2132650005441999242)（12-15 09:32 北京时间）← [原帖](https://x.com/AlexFinn/status/2132624959583461882)
- 成本玩笑：宝玉：「新的土豪标准：不用订阅账号只走 API，24 小时开着 ChatGPT skydive 操作 Mac Studio Ultra+ Claude Code + Fable」。[帖](https://x.com/dotey/status/2132680137712054351)（11:32）
- 背后团队：宝玉转发并在回复中链接 @yetone 的说法：Sky 团队核心成员以前在 Apple 做快捷指令 Shortcuts，所以 OpenAI 收购后真正 all in Computer Use。宝玉回复 @newS0ulnewS0ul：「苹果确实拉跨，有意思的是背后的团队就和 Shortcuts 有关系」。这是社区说法，本批未核实。[转发](https://x.com/dotey/status/2132864508746137967)（23:45）· [回复](https://x.com/dotey/status/2132874973886783921)（12-16 00:26）
- 定位：@lifesinger 认为 Skydive 还是在卷效率，令人失望。宝玉回应：「我不觉得 Skydive 是为了卷效率，目标更像是 AI 助理。最终形态的 AI 助理不会是聊天机器人形式的，也不需要在电脑面前操作，最自然的就是配合便携设备随时随地语音视频指挥。但很多任务还是需要有电脑，所以 computer use 绕不过去，Skydive 就像是一个中间成果，可以通过语音视频在电脑面前指挥电脑。但这应该不是最终形态，过度产物。」有人问出门电脑睡眠怎么办，宝玉答「云端电脑」。[帖](https://x.com/dotey/status/2132872613022044549)（12-16 00:17）· [回复](https://x.com/dotey/status/2132875188861886548)（00:27）
- 具身：@suwakopro 认为关键不是效率而是实时，实时音视频理解加操作鼠标键盘「其实不就是机器人吗」，是为具身做的前置技术。宝玉：「对，具身是个巨大的应用场景，看起来 Skydive 效果很好」。另有人猜 Skydive 是为 OpenAI 个人 AI 设备「Donut」热身，宝玉回「OpenAI 甜甜圈 😂」。[回复](https://x.com/dotey/status/2132969573750391052)（06:42）· [回复](https://x.com/dotey/status/2132913790631182791)（03:00）
- 仿制品：宝玉转发 @hidecloud 批评发布 12 小时内冒出十来个「OpenSkydive」仓库，只是把语音转文字、截图和悬浮球拼起来，模仿了界面却与原生实时音视频流的技术方向相反。宝玉回复：「这很像 OpenAI 刚推出实时语音的时候，一堆开源项目用 ASR + TTS 拼接模仿」。[转发](https://x.com/dotey/status/2132869418736554101)（12-16 00:04）· [回复](https://x.com/dotey/status/2132876482439479373)（00:32）

## 追加（2026-12-17 @dotey 批次）：看屏幕还是读无障碍树，以及逆向分析

- 有人问 Skydive「到底是看屏幕还是读无障碍树？这俩稳定性差太远了」。宝玉回复：「Skydive 是两者结合的，它会持续看屏幕，同时客户端也具备读取无障碍树的能力。看屏幕是为了感知发生了什么好做出响应，真要操作的时候会借助 AX。」[帖](https://x.com/dotey/status/2133276738436112856)（12-17 03:03 北京时间）
- 宝玉推荐 gaocegege 的逆向笔记《Codex 里的 Skydive 是如何实现桌面端 Computer Use 的》：Skydive 在视频流之外维护完整的 AX 树通道，精简后只把 diff 喂给模型，与「操作时借助 AX」的说法吻合。[帖](https://x.com/dotey/status/2133228456020254807)（12-16 23:51）→ 新卡 [2026-12-17-gaocegege逆向Codex-Skydive桌面端Computer-Use：三进程、WebRTC实时链路、多屏拼图与AX树.md](2026-12-17-gaocegege逆向Codex-Skydive桌面端Computer-Use：三进程、WebRTC实时链路、多屏拼图与AX树.md)
- Google 发布的 Gemini Live Duplex 1 也能看屏幕和用户讨论，但不会操作电脑；宝玉在整理帖中以此对比 Skydive 会直接替用户点击、输入。见 [2026-12-17-Google发布Gemini-Live-1与Duplex-1：全双工实时语音，Duplex-1能边听边说边看.md](2026-12-17-Google发布Gemini-Live-1与Duplex-1：全双工实时语音，Duplex-1能边听边说边看.md)
