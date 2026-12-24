# LMSYS / 蚂蚁国际 AI Infra：用 SGLang PD 分离优化 DeepSeek-V4.1-Flash 在 H200 上的端到端延迟（Part II）

- Source: [Optimizing DeepSeek-V4.1-Flash on H200 with SGLang PD Disaggregation — Part II](https://www.lmsys.org/blog/2026-12-23-deepseek-v41-flash-h200-1p1d/)（LMSYS Org，Bofeng Jiang / Bingjia Wang 等，蚂蚁国际 AI Infra 团队，2026-12-23）
- Captured: 2026-12-24 每日科研简报
- Evidence: official-blog（已读官方技术博客正文、TL;DR 与性能汇总表）

## 一句话

蚂蚁国际 AI Infra 团队在单机 8×H200（4 Prefill + 4 Decode，1P1D）上用六项内核与调度优化改造 SGLang 推理链路，将 DeepSeek-V4.1-Flash 在长共享前缀高并发负载下的平均端到端延迟降低 **21.05–24.12%**，同时保持 GSM8K 精度不掉点。

## 优化拆解与实测数据（作者自报）

基准环境：单机 8×H200（4P4D），缓存状态受控（目标前缀命中率 0.93），典型负载为并发 32、61,440-token 共享前缀：

| 配置阶段 | TTFT (ms) | TPOT (ms/token) | Mean E2E (ms) | GSM8K | 相对基线降幅 |
| --- | ---: | ---: | ---: | ---: | ---: |
| §1 Baseline | 1,392.72 | 4.873 | 3,882.58 | 96.82% | 0.00% |
| §2 + Prefill 尾部可拆断 CUDA Graph | 904.55 | 5.146 | 3,534.18 | 96.97% | 8.97% |
| §3 + Decode FP8 Indexer 与验证键复用 | 896.26 | 5.028 | 3,465.39 | 96.82% | 10.75% |
| §4 + MegaMoE（专家算通融合） | 905.23 | 4.294 | 3,099.52 | 96.82% | 20.17% |
| §5 + MegaMHC（超连接算子融合） | 858.06 | 4.157 | 2,982.46 | 96.51% | 23.18% |
| §6B + 更新 DSpark 与 MegaGate（路由融合） | 894.99 | 4.072 | 2,976.02 | 96.89% | **23.35%** |

- **Prefill 尾部减发射开销**：通过 Tail Breakable CUDA Graphs 重放 Prefill 尾部，减少 CPU kernel launch，单独即可在 8 组负载上降低平均 E2E 8.60–21.56%。
- **Decode 侧逐项压榨**：FP8 Indexer 打分 + 投机验证跨查询复用 Key；MegaMoE 融合专家计算与通信；MegaMHC 融合超连接（Hyper-Connection）残差混合；MegaGate 融合路由与分发准备。最终单请求节省 **906.56 ms**（首字前省 497.73 ms、生成期省 408.83 ms）。
- **跨机与均衡**：补充 HiCache Linker 重叠 Prefill 与跨机 KV 传输（两机 AgentX 回放）及面向 MXFP4 模型的专家并行负载均衡（EPLB）。

## 为何值得记

给出超大规模 MoE + 投机解码在 PD 分离架构下逐项消融的完整工程账本，对 Agent 长前缀高并发服务的延迟瓶颈拆解（Prefill 尾图、MoE 算通融合、跨机 KV 流水线）具有直接参考价值。
