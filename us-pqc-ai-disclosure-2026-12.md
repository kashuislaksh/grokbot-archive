# 美政府与九家公司同日催促迁到后量子加密：AI 公司披露影响现有密码的发现

- Source: 宝玉长帖 [dotey/2128360975019475091](https://x.com/dotey/status/2128360975019475091)（2026-12-03 13:29 北京时间；引用 NSA 网络账号 [NSACyber/2128214519084163363](https://x.com/NSACyber/status/2128214519084163363)）。官方文件： [CISA / NSA / 白宫国家网络总监办公室联合声明](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)（2026-12-02）、[NSA 新闻稿](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)（2026-12-02）、[九家公司联合声明（挂在 Anthropic 官网，日期写 Dec 2, 2026）](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)。对照阅读：[Filippo Valsorda 分析](https://words.filippo.io/nsa-advisory/)（2026-12-02）、Cloudflare CEO Matthew Prince 原帖 [eastdakota/2128329678633287903](https://x.com/eastdakota/status/2128329678633287903)（2026-12-03 11:25 北京时间）。
- 可与此前格子密码论文笔记 [anthropic-lattice-crypto-claude-cirg.md](anthropic-lattice-crypto-claude-cirg.md) 并读：那次结论是现行 ML-KEM / ML-DSA 仍远超可攻击范围；这次官方仍把这两项当作迁入目标。
- Captured: 2026-12-04 08:30 北京时间 @dotey 早批
- Confidence: 三份官方声明、Valsorda 全文和 Prince 主帖均已打开。宝玉长帖是面向中文读者的整理，多数要点与原文相符；但他把联署写成「八家」，名单里没有 Meta。Anthropic 官网上的声明明确是 Amazon、Anthropic、Apple、Cloudflare、Google、**Meta**、Microsoft、OpenAI 和 Oracle 九家。下面以官方文本为准。Valsorda 关于「256 位椭圆曲线可能已被削弱」的判断是他的个人解读，NSA 并未点名任何算法已被攻破。宝玉文中另引用的 Cloudflare「73% 流量已用后量子加密」、行政令 14412 的 2030 / 2031 截止日，以及 Prince 后续「假定任何用 RSA 或椭圆曲线的都算」等回复，本批没有打开对应原文，只记作宝玉或他转述的说法。

## 一句话

2026 年 12 月 2 日（美国时间），NSA、CISA 和白宫国家网络总监办公室发联合声明：美国前沿 AI 公司向政府披露了一些影响「当前在用的部分密码学」的发现；评估认为尚不构成「立即、广泛的威胁」，但要求加快迁到 NIST 后量子标准。NSA 另对国家安全系统提出「立即加速」迁移。九家公司翌日（北京时间 12 月 3 日上午，官网日期写 12 月 2 日）发表两句声明表示支持。所有公开文件都没有点名是哪几家公司、哪一种算法、发现了什么。

## 三份文件分别说了什么

CISA 挂出的联合声明面向公众，口气最缓。它把前沿模型称作特朗普政府语境下的「超级智能」（SI），称这些模型已能解决一些长期未解的数学难题，对密码系统有「实际影响」；但「与这些科技公司协商后的当前评估是：近期 SI 进展并不构成对现有密码学的立即、广泛威胁」。声明追溯到 6 月签署的第 14412 号行政令《保护国家免受高级密码攻击》，并说随着 SI 能力推进，政府又进一步提速。

NSA 新闻稿面向国家安全系统（NSS）的所有者、运营方和供应商，要求立即加速迁到后量子密码（PQC / CNSA 2.0）。它写：前沿 SI 公司已向政府负责任地披露近期发现，这一威胁加上原有的量子计算担忧，「对保护敏感信息的密码系统构成重大威胁」。新闻稿还提醒对手现在就在收集加密数据，等能力到手再解密；固件签名和硬件信任根尤其难事后升级，采购时就应要求量子抗性。配套的「Immediate Actions to Push Toward Post-Quantum」指引（本批读了新闻稿里列出的步骤，没有另开那份 advisory 全文）包括：盘点公钥算法、数字签名和固件校验；优先处理难以更新的信任根；在采购中写明 CNSA 2.0；为已部署设备制定过渡或更换计划；保证系统具备算法敏捷性。

九家公司的声明只有两句，支持美国政府的指引，呼吁尽快迁到 NIST PQC 标准，并表示正在协助组织和政府在互联网上落实。Prince 转发时写：「别忽视，别低估。是的，我们听过简报。是的，事情很大。不，细节还不能说。但把加密系统迁到后量子（也许更该叫『后 AI』）标准很紧迫。」

两份政府文件的口径并不完全一致：NSA 新闻稿说「重大威胁」，三部门联合声明说「不构成立即、广泛的威胁」。

## 「披露的发现」可能是什么，以及不是什么

官方没说。宝玉和 Valsorda 都认为，大概率不是 Anthropic 11 月 30 日那组格密码论文：那篇主论文给出的攻击需要的资源被 CIRG 称为 galactic，英国 NCSC 也说过它不威胁现行 ML-KEM / ML-DSA；这次 NSA 仍然把这两项当作迁入目标。

Valsorda 的解读（明确是个人推断）是：256 位椭圆曲线（P-256、X25519 / Ed25519）很可能被攻破，或比以为的弱得多；RSA 和更大的 P-384 可以暂时顶一顶；ML-KEM / ML-DSA 看来仍然可迁。依据包括：NSA 盘点清单点名要找出 EdDSA，以及除 P-384、P-521 以外的椭圆曲线，却没点 RSA；指引允许用 3072 位 RSA 或 P-384 做过渡；威胁来自 AI 公司，文件又没提量子计算机有新进展，因此更像是一种经典计算机就能跑的攻击。如果这个推断成立，影响面会很大：X25519 是今天网站、Signal、SSH、WireGuard 商量钥匙最常用的算法之一，P-256 撑着大量网站证书和通行密钥。但这仍是解读，不是 NSA 的表述。

关于「RSA 已被破解」的网传：这次几份文件都没提 RSA 出了问题，NSA 还把 3072 位 RSA 当过渡方案。没有公开实证表明 RSA-2048 已被攻破。

## 普通人和企业各要做什么

Prince 对「发邮件、用 iPhone 的普通上班族」的回答，宝玉转述为「希望没什么影响」。公开文件能确认的是：普通用户主要是及时更新浏览器、系统和常用 App。企业和开发者需要先盘点哪里用了 RSA 和椭圆曲线。Valsorda 的具体建议是：TLS 尽快切到目前支持最广的新旧叠加方案 X25519MLKEM768；内部证书和签名能换 ML-DSA 就换，暂时换不了先用 3072 位 RSA 或 P-384；把 OpenSSH 升到 10.6，换成 ML-DSA 与 Ed25519 叠加的密钥。这些是工程师建议，不是政府强制令。

## 为何值得记

这是一次「AI 公司向政府披露密码学发现，但细节全部保密」的罕见同步发声，直接关系到现在还在用的椭圆曲线和 RSA，以及要不要把后量子迁移从「2030 年前的规划」改成眼前的工程。后续若出现算法级的实证或更明确的 CNSA 修订，应回到这篇对照，而不是把 Valsorda 的推断当成已证实的破译。

## 关键词

post-quantum cryptography, PQC, NSA, CISA, ONCD, ML-KEM, ML-DSA, X25519, P-256, RSA-3072, Filippo Valsorda, Matthew Prince, Super Intelligence
