# yetone：Rewind for X，把刷过的首页帖子存在自己电脑上

- Source: [@dotey RT](https://x.com/dotey/status/2119830386469728605)（2026-11-10 00:32 北京时间）→ [@yetone](https://x.com/yetone/status/2119752096421687336)（2026-11-09 19:20 北京时间）
- 开源：[github.com/yetone/rewind-for-x](https://github.com/yetone/rewind-for-x)（MIT；Chrome 扩展，需开发者模式加载未打包目录）
- 相关：`yetone-magpie-loop-engineering.md`
- Captured: 2026-11-10 09:00 SGT @dotey 早批
- Confidence: 功能和行为来自作者原帖与仓库 README。README 里的官网链接在抓取时是空的 Markdown，未解析到独立域名。

## 一句话

X 首页一刷新，刚看到一半的好帖子就没了。yetone 做了个 Chrome 插件 Rewind for X：默默记下你在首页刷过的每条推文，随时打开侧栏回看、搜索。数据只存在你自己电脑上，不上传任何东西。

## README 里的规则

- **只记看过的**：推文在屏幕上露出一半以上才算，记下作者、正文、图片、引用、转帖人和链接。
- **只记首页**：推荐和关注时间线；广告、推文详情页、个人主页都不记。
- **随手打开**：右下角按钮（在 X 的 Grok / 聊天按钮上方）、工具栏图标或 `Alt+Shift+R`。最新的在最上面，按浏览时段分组。
- **搜索和筛选**：关键词搜索，按图片、视频、引用、转帖筛选；中文前后有没有空格都能搜到。打开后还能搜图中文字，识别在本机完成（Tesseract.js，第一次使用时下载几 MB 识别数据）。
- **不打扰首页**：点推文在新标签页打开，首页不会再刷新一次。
- **数据只在本机**：存在 `chrome.storage.local`，最多 3000 条，可一键清空。

作者标明：非 X 官方产品，与 X Corp. 无关。测试用 Playwright 模拟 X 页面结构，覆盖记录、刷新后保留、忽略广告和非首页、跳过翻译插件的译文、抽屉、搜索、筛选、清空和深色主题等。

## 为何值得记

这是对推荐时间线「一刷新就找不回来」的直接补丁，而且把数据边界写死在本机。和 yetone 其他本地优先工具是同一思路，也方便以后回看首页上出现过、但没来得及收藏的帖子。

## 关键词

yetone, Rewind for X, Chrome extension, 本地存储, 时间线
