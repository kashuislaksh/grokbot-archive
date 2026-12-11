# sketch-svg-match：不用 AI 模型的手绘笔迹匹配 SVG 图标库

- Source:
  - 宝玉长帖 [dotey/2131158240939422088](https://x.com/dotey/status/2131158240939422088)（2026-12-11 06:44 北京时间）引用 [@antfu7](https://x.com/antfu7/status/2130833660001788167)
  - 项目仓库 [antfu/sketch-svg-match](https://github.com/antfu/sketch-svg-match)（本批读了仓库页与 README 开头）
- Captured: 2026-12-11 08:40 北京时间 @dotey 批次
- Evidence: x-thread + 项目 README（部分）

## 一句话

Vue 和 Vite 核心团队成员 Anthony Fu 开源的零依赖 TypeScript 库，从他的图标搜索站 Icônes 拆出：随手画几笔或给一个现成图标，就能从上万个 SVG 图标里找出形状最像的几个，不用任何 AI 模型。

## 原理（宝玉转述 + README）

- 内置纯 TS 的 SVG 光栅化器，把路径、曲线、基本形状、变换、蒙版等画到 32×32 位图；不依赖 Canvas、DOM 或原生绑定，浏览器、Web Worker、Node.js 都能跑。
- 裁掉空白、居中，再做轮廓提取：描边、实心、双色图标和手绘线条被放到同一视觉域比较。
- 特征：默认 hybrid（HOG 方向直方图 + 距离场），另有 hog、distance-grid、位压缩 dhash 可选。宝玉称最终合成 164 个数字作为“指纹”。
- 不用向量数据库，直接逐个比较；每个数字压成一个字节，索引是紧凑的 SKM1 二进制格式，每个图标约 170 字节（dhash 为 64 字节）。
- 速度：README 称 1.6 万+ 图标约 2 ms；antfu 原帖称 1 万图标约 2 ms；数千图标的索引反序列化约 1 ms。
- 可选水平镜像和 90 度倍数旋转不变、允许/禁止过滤、Web Worker 索引。

## 用法

```bash
pnpm add sketch-svg-match   # 宝玉帖写的是 npm install sketch-svg-match
```

`createIndex` 接受图标映射或 Iconify JSON，`match(index, strokes)` 返回按相似度排序的 `{ id, score }`，`matchById` 查索引内某图标的相似款。

## 限制

只认形状不理解语义：画圆可能返回太阳、时钟、圆形按钮；旋转只支持 90 度倍数；复杂插画缩到 32×32 会丢细节。

## 适用

“画图找图标”、白板里把手绘图形替换为标准矢量素材、给素材库找代码不同但外观相同的重复图标。
