# OpenAI 数学仓库发布强 BSD 猜想 8 篇手稿与 Lean 4 形式化，滑铁卢独立机检全量编译通过

- Source: [openai/math history.md](https://github.com/openai/math/blob/main/history.md)（已读）、[Michael Rubinstein UWaterloo 汇总页](https://math.uwaterloo.ca/~mrubinst/openai_bsd/)（已读）、[实时独立验证页](https://mrubinst.github.io/openai-bsd-lean-check/)（已读）
- Captured: 2026-12-29 08:48（北京时间）
- Evidence: primary-repo-and-independent-verification-page（未读 8 篇 PDF 全文与 Lean 源码）
- Related: [2026-12-13 OpenAI 数学仓库 ERH/abc 猜想与独立核验](2026-12-13-OpenAI数学仓库声称证明扩展黎曼猜想与abc猜想，两份独立核验称ERH的Lean形式化通过.md)

## 一句话结论

OpenAI 于 2026-12-27 07:10 UTC（北京时间 15:10）在 `openai/math` 仓库发布 `family 387`（8 篇落款 12-25 的手稿 + Lean 4 形式化），声称证明数域上阿贝尔簇的强 Birch and Swinnerton-Dyer（BSD）猜想等多项核心数论命题；滑铁卢大学 Michael Rubinstein 的独立机检截至 12-29 00:36–00:37 UTC 已完成全部 18,108 个模块零错误编译与 11/11 挑战对的第三方 `--compare` 检查，但**数学定义是否与目标猜想忠实对齐仍待人工审阅**。

## 关键事实

1. **发布内容（`family 387`）**：
   - 8 篇手稿涵盖 *Artin holomorphy and positive interpolation*、*Synthetic arithmetic cohomology I–IV*、*The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over Q*、*The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields* 等。
   - 声称结果包含：数域上阿贝尔簇及 $\mathbb{Q}$ 上椭圆曲线的强 BSD 猜想、椭圆曲线黎曼猜想、共轭权 2 特征形式解析秩相等、Artin 扭转的等变 BSD 秩公式、Sato–Tate 等分布、连通单值群的 $\ell$-独立性、给定 $p$-主 Tate–Shafarevich 群的实现与 Kato 环分长度公式等。
   - 对应 Lean 4 依赖范围达 **18,108 个文件、3,580,522 行**，仅依赖 Mathlib 与 Lean，包含 11 个 Comparator 挑战命题。
2. **独立机检进展（滑铁卢大学数学学院计算服务器，针对公开 commit `0364b3e0`，截至 2026-12-29 00:36–00:37 UTC）**：
   - **编译**：18,108/18,108 模块编译通过，0 错误。
   - **挑战对照**：11/11 挑战/解答导出对通过 `con-ron --verified --compare` 与 `con-leche --verified --compare`（Lean `v4.37.1`）；`nanoda`、`con-ron`、`con-leche` 均接受 11 GB 合并证明导出。
   - **进行中项**：`axioms=0`（仅依赖 Lean 三条标准公理）；`leanchecker` 逐模块重放已通过 18,085/18,108（剩 23 个重模块，0 内核拒绝）；官方 Comparator 已通过 2/11（`MonodromyIndependence` 与 `EllipticCurveRiemannHypothesis`），其余 9 个 6–11 GB 配置排队单跑；合并导出内核检查通过 3/6（`lean4lean` 等仍在队列）。

## 证据边界

- Rubinstein 明确提示：机检只验证 Lean 命题能否由三条标准公理推出；**挑战文件中的定义是否准确刻画原数学对象（避免隐性弱化或定义偏差）是独立的人工数学审查工作**。
