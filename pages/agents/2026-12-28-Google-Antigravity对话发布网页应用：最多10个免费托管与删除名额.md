# Google Antigravity 对话发布网页应用：最多 10 个免费托管，删除可腾出名额

- Source:
  - 宝玉 [dotey/2137059469611630721](https://x.com/dotey/status/2137059469611630721)（2026-12-27 13:34 北京时间），引用 @_mohansolo
  - @_mohansolo [2136898716070227969](https://x.com/_mohansolo/status/2136898716070227969)（2026-12-27 02:55 北京时间）：Antigravity 用户可以从托管在 Google Cloud 上的 remote agents 直接部署应用
  - 宝玉回复名额 [dotey/2137062480333390260](https://x.com/dotey/status/2137062480333390260)（2026-12-27 13:46 北京时间），回复 [@WEEXAILabs 的提问](https://x.com/WEEXAILabs/status/2137059820155150356)
- Captured: 2026-12-28 08:42 +08:00
- Evidence: x-thread

## 发布

宝玉介绍：Google Antigravity 能把 AI 写好的网页应用直接发布上线。在 Antigravity 里开发好网页应用后，在对话里说一声「发布」，它会给出一个能直接分享的网址。最多 10 个免费托管，需要 Pro 或 Ultra 订阅。

@_mohansolo 的原帖说，所有 Antigravity 用户现在都可以从托管在 Google Cloud 上的 remote agents 直接部署应用，并说会给做出并分享最酷应用的人一些礼物。

## 名额怎么算、怎么删

有人问这 10 个名额删掉项目能不能腾出来。宝玉回复：能。这 10 个名额算的是同时在线的应用。他说官方文档写明，到了上限，删掉一个不用的就能再发新的。在 AI Studio 里发布的也占同一份名额，下线或删除同样能腾出来。

要删的是单个应用。直接在对话里让 Antigravity 删，并让它把绑定的 `.cloud.run` 网址一起删掉。如果去 Google Cloud 控制台手动删，网址绑定不会自动清除，得另外删一次。

本批没有打开 Google 官方文档核对上述「官方文档写明」一句，以上以宝玉帖文为准。

## 旁注（评论，不是宝玉的结论）

- [@toolroam](https://x.com/toolroam/status/2137083838895665477)：应用如果已经在自己电脑上做好，先推到 GitHub，或在 Remote Agents 的项目里当 Resource 传上去，再让它发布；本地会话里发不了。发完要改，在对话里说改哪里，让它重新部署到同一个服务。这条是评论者的操作说明，本批未独立核实。
