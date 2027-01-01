# ARD 1.0 与 Banyan：将 Agent 连接到全球开放数据的发现协议

- Source: Hugging Face Blog [Agentic Resource Discovery 1.0 and Banyan: Connecting Agents to the World's Open Data](https://huggingface.co/blog/agentic-resource-discovery)（2026-12-30 发布）
- Captured: 2027-01-01 08:40（北京时间）
- Evidence: official-blog

## 一句话结论

Hugging Face 正式发布 **Agentic Resource Discovery (ARD) 1.0** 与基于 **Open Knowledge Format (OKF)** 的开放数据目录 **Banyan**（免 API Key MCP 端点），让 Agent 在运行时像发现 MCP 工具与 Skill 一样动态检索 125,000+ 开放统计变量并直连原始发布方 API；在 18 道多步公开数据题评测中，平均耗时降 **65%**、Token 降 **56%**、成本降 **50%**，且所有被测模型准确率持平或提升。

## 核心设计（据官方博文）

1. **ARD 1.0 三大稳定能力**：
   - **统一条目模型（AI Catalog）**：所有条目与搜索结果统一为 `/.well-known/ai-catalog.json`，使用发布者绑定的 `urn:air` 标识符、语义多版本解析以及 `trustManifests`（贡献者身份、溯源与合规证明）。
   - **JSON-LD 开放词表（`@context`）**：保持轻量默认信封，同时允许各领域挂载类型化元数据（如统计表与金融概念的 `okf:*` 字段），供注册中心索引过滤。
   - **带溯源的联邦检索**：注册中心暴露 HTTP `POST /search` 基线接口，可向上游服务联邦查询并保留 `source` 归属，凭据隔离在各自边界内（企业私有仓可内网部署 ARD 1.0 并向外联邦公开目录）。
2. **OKF（Open Knowledge Format）**：MCP 描述工具、Skills 描述指令，OKF 则以纯 Markdown 描述数据本身（变量含义、单位、URL 模板、申报口径注意事项），Agent 查到卡片后直连 SEC EDGAR、World Bank 等原始发布方获取实时数据，无需硬编码。
3. **Banyan 开源目录与部署**：
   - 免密钥 MCP 端点：`https://huggingface-banyan-search.hf.space/mcp`。
   - 首发收录 **125,000+** 个变量级条目：US Census（48,299）、多国国家统计局（20,623）、Census 商业统计（15,668）、Data Commons（15,097）、SEC EDGAR（8,000+）、Eurostat（7,559）、NOAA ERDDAP（3,438）、World Bank（1,498）等。
   - `huggingface/banyan-search` 将全部 12.5 万+ 文档索引以 `BAAI/bge-small-en-v1.5` 的预计算 float16 向量常驻内存，直接跑在标准 Hugging Face CPU Space 上，同时提供 MCP 工具与 ARD `POST /search`。

## 实测效果（据官方博文）

- 在 **18 道多步公开数据问题**（每模型 5 次运行、每种设定 720 次尝试）上，开启实时发现后：
  - 平均墙钟耗时下降 **65%**（130.8s → 45.9s）；
  - Agent 上下文与输出 Token 下降 **56%**（未缓存输入 + 输出从 41.2k → 18.3k；跨轮累计输入 Token 减少 **83%**）；
  - 平均推理成本下降 **50%**（4.30¢ → 2.15¢，含发现阶段开销）；
  - 所有被测模型准确率持平或提升，小尺寸开源权重模型受益尤甚（无需在权重中死记各国统计表代码与 API 约定）。
