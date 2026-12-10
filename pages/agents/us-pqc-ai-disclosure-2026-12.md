# 美政府与九家公司同日催促迁到后量子加密：AI 公司披露影响现有密码的发现

- Source: 宝玉长帖 [dotey/2128360975019475091](https://x.com/dotey/status/2128360975019475091)（2026-12-03 13:29 北京时间；引用 NSA 网络账号 [NSACyber/2128214519084163363](https://x.com/NSACyber/status/2128214519084163363)）。官方文件： [CISA / NSA / 白宫国家网络总监办公室联合声明](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)（2026-12-02）、[NSA 新闻稿](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)（2026-12-02）、[九家公司联合声明（挂在 Anthropic 官网，日期写 Dec 2, 2026）](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)。对照阅读：[Filippo Valsorda 分析](https://words.filippo.io/nsa-advisory/)（2026-12-02）、Cloudflare CEO Matthew Prince 原帖 [eastdakota/2128329678633287903](https://x.com/eastdakota/status/2128329678633287903)（2026-12-03 11:25 北京时间）。
- 2026-12-06 补充：宝玉长帖 [dotey/2129365734069329958](https://x.com/dotey/status/2129365734069329958)（2026-12-06 08:02 北京时间；引用的是 Anthropic 12-04 的 Kaplan 预训练 loss 帖，正文则是对 12-05 联合声明的整理）。文中列出的官网链接与既有笔记相同，本批未再通读声明原文；The Information、纽约时报、金融时报和白宫转发等媒体细节是宝玉转述，本批未打开这些报道。
- 2026-12-05 补充（已打开正文）：[OpenAI 与 Anthropic 联合声明](https://openai.com/index/joint-statement-recent-advances-cryptography/)、[Anthropic 同文](https://www.anthropic.com/news/joint-statement-cryptography)。声明中引用的 Shafi Goldwasser 文章：[In the age of AI and quantum computing, we need more cryptography, not less](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)（Fortune，2026-12-04 10:30 ET，已打开全文）。OpenAI 页还链到 [Anthropic 格子密码仓库](https://github.com/anthropics/formal-math/tree/main/lattices) 与 12-02 的政府声明，本批未再通读仓库。
- 可与此前格子密码论文笔记 [anthropic-lattice-crypto-claude-cirg.md](anthropic-lattice-crypto-claude-cirg.md) 并读：那次结论是现行 ML-KEM / ML-DSA 仍远超可攻击范围；这次官方仍把这两项当作迁入目标。两家 12-05 声明也明确写，此次弱点与 Anthropic 近期格子密码论文无关。
- Captured: 2026-12-04 08:30 北京时间 @dotey 早批；2026-12-06 每日科研简报补记 12-05 联合声明；2026-12-06 @dotey 早批再补其长帖整理
- Confidence: 三份官方声明、Valsorda 全文和 Prince 主帖均已打开。12-05 两家官网声明和 Goldwasser 全文亦已打开。宝玉长帖是面向中文读者的整理，多数要点与原文相符；但他把联署写成「八家」，名单里没有 Meta。Anthropic 官网上的 12-02 声明明确是 Amazon、Anthropic、Apple、Cloudflare、Google、**Meta**、Microsoft、OpenAI 和 Oracle 九家。下面以官方文本为准。Valsorda 关于「256 位椭圆曲线可能已被削弱」的判断是他的个人解读，NSA 并未点名任何算法已被攻破；12-05 声明仍然没有点名算法。宝玉文中另引用的 Cloudflare「73% 流量已用后量子加密」、行政令 14412 的 2030 / 2031 截止日，以及 Prince 后续「假定任何用 RSA 或椭圆曲线的都算」等回复，12-04 那批没有打开对应原文，只记作宝玉或他转述的说法。

## 一句话

2026 年 12 月 2 日（美国时间），NSA、CISA 和白宫国家网络总监办公室发联合声明：美国前沿 AI 公司向政府披露了一些影响「当前在用的部分密码学」的发现；评估认为尚不构成「立即、广泛的威胁」，但要求加快迁到 NIST 后量子标准。当时所有公开文件都没有点名是哪几家公司、哪一种算法、发现了什么。12 月 5 日，OpenAI 与 Anthropic 发表联合声明，确认是两家在测试**未发布模型**时，各自发现了部分现网密码学底层数学中「一直存在」的弱点；声明称不影响 NIST 后量子标准，也不构成对公众的立即威胁，并说这正是政府 12-02 声明提到的发现。两家把自身系统的迁移从「数年之后」提前到 2027 年上半年，关键系统更早完成；不公布方法与确切发现时间。

## 2026-12-05 补充：OpenAI 与 Anthropic 联合点名

OpenAI 与 Anthropic 12-05 的声明几乎逐字相同，分别挂在 [OpenAI News](https://openai.com/index/joint-statement-recent-advances-cryptography/) 和 [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-cryptography)。可以确认的新信息是：

- 发现来自两家各自测试未发布模型的过程，是分开做出的，不是联合实验的结果。
- 弱点被写成「在底层数学里，而且一直存在」；「不影响 NIST 的后量子标准」，「也不是对公众的立即威胁」。
- 两家称已及时向美国政府报告，并就披露内容与时间保持密切磋商；政府在 12-02 的公告里提到了这些发现。OpenAI 页把「政府公告」链到 CISA 联合声明，把「政府呼吁加速迁移」链到 NSA 新闻稿。
- 声明明确把这次弱点与 Anthropic 近期的格子密码论文分开。这与 12-04 笔记里的判断一致，也与 Goldwasser 12-04 文中「私下披露的发现不同于 Anthropic 已公开的格子密码研究」一致。
- 迁移时间表第一次被两家自己写出来：把原计划数年之后的迁移，提前到 **2027 年上半年**，关键系统更早完成。
- 两家写：已限制对这些发现的访问，加强了最强模型周围的安全，并且不公布方法或确切发现时间；同时加强对商业模型和内部模型的防护，以免它们被用来开发针对现网常用密码的新攻击。
- 它们引用 Goldwasser「本周」的文章，作为「减慢正当研究并不会阻止对手做出类似发现」的依据。

Goldwasser 在 Fortune 的文章日期是 2026-12-04 10:30 ET，署名写明她是 Duality Technologies 联合创始人、MIT 数学教授，2012 年图灵奖得主；Fortune 也注明 Duality 销售同态加密产品，文中被点名。她根据「今天能看到的证据」认为，密码学的数学基础并没有崩塌，并把 AI 工具看成发现「攻破密码系统究竟需要什么」的机会。她复述了 12-02 政府口径（不构成立即、广泛的威胁），并区分私下披露与 Anthropic 11-30 公开的格子密码研究：文中写，对某些结构化格子提出的新量子攻击，要以天文尺度的量子能力和计算资源才能威胁今天已部署的系统；该研究没有改进对主流格子密码的已知经典攻击，也不削弱基于无结构格子的系统。在披露政策上，她欢迎实验室、国家安全机构和密码学界更紧密的协调，但把「谨慎披露」和「减慢科学发现本身」分开，并写：「我们也不能假定数学发现可以被限制在国界之内，或少数几家 AI 实验室之内。减慢正当研究，并不会阻止潜在对手独立做出类似发现。」她同时主张加快迁到后量子密码，并认为 AI 辅助的数学发现也可能在量子计算进步之外挑战现有假设，因此需要算法多样性、纵深防御和密码敏捷性。后半部分有对同态加密、机密计算和 Duality / OpenFHE 产品的论述，那是作者立场和公司背景，不是对 12-05 声明的新事实。

12-05 声明仍然没有点名算法、具体弱点或发现日期。Valsorda 关于 256 位椭圆曲线可能被削弱的推断，并未被这两家证实或否认。


## 2026-12-06 补充：宝玉长帖里多出来的时间线与媒体转述

宝玉 08:02 的长帖把声明要点写成三条：弱点在底层数学公式里、不是新造漏洞，不影响后量子标准，对公众没有现实威胁；算法、方法和发现日期均未公布；两家把自身系统换成后量子加密的期限从「几年后」提前到 2027 年上半年。这些与已打开的官网声明一致。

他按日期排列的经过是：12 月 2 日 NSA 发通知、称收到「前沿 AI 公司」的非公开通报但未点名；12 月 3 日市场陷入恐慌，他写比特币单日跌幅超 10%、跌至两年多低点（本批未核验行情）；12 月 5 日两家出面认领，并称已向美国政府报告、与官方商讨公开范围与时机；其后白宫账号转发国家情报总监 Jay Clayton 的表态，称双方做了「前所未有的协调」。白宫转发和 Clayton 原话本批未打开。

关于发现过程，他转述：11 月 30 日 The Information 报道，OpenAI 首席研究官要求研究员停止用公司模型攻克密码学难题；12 月 3 日《纽约时报》援引知情人称，NSA 前几周要求两家暂停密码学研究，后续工作交给一个与 NSA 配合的小团队。这些是对匿名来源报道的转述，官方声明里没有写到这一层。

关于「哪把锁」，他再次强调声明没有点名，并转述《金融时报》称 RSA-2048 没有被攻破；Valsorda 用排除法推断问题出在 256 位椭圆曲线，涉及多数网站加密、Signal、SSH，比特币钱包签名算法是其近亲。这与既有笔记里「Valsorda 的个人推断尚未被官方证实或否认」一致，仍不能当成已证实的破译。

迁移时间表方面，他对比：美国政府今年 6 月给联邦核心系统定的期限是 2030 到 2031 年底；12 月 3 日 Cloudflare 把整体迁移从 2029 年提前到 2027 年；OpenAI 与 Anthropic 定在 2027 年上半年。他还区分「防偷听」的密钥交换（可被 harvest-now-decrypt-later）和「盖公章」的证书与签名：过去业内认为换公章不用急，但若短期内有人能伪造身份，全网换证书需要好几年，时间更紧。Cloudflare「73% 真人连接已用后量子加密」仍是他的转述，12-04 那批没有打开对应原文，本批也没有补开。

普通人仍是保持系统自动更新；企业按 NSA 六步盘点 RSA 与椭圆曲线、升级 TLS 1.3 并开启新旧叠加的后量子密钥交换。这些建议与既有笔记中的公开口径相符。

## 2026-12-10 补充：Anthropic 使用政策禁止用 Claude 研究破解常用密码（12-08 起）

- Source: 宝玉长帖 [dotey/2130516947401953601](https://x.com/dotey/status/2130516947401953601)（2026-12-09 12:16 北京时间）引用 [Sam McCandlish](https://x.com/Sam_McCandlish/status/2130348692603597277)
- 官方更新（本批已读）：[Updates to our Usage Policy and cyber safeguards for cryptanalysis](https://claude.com/changelog/cyber-safeguards-cryptanalysis)（Dec 8, 2026）
- 帖内链接（本批未打开）：[Anthropic 使用政策](https://www.anthropic.com/legal/aup)、[12-05 联合声明](https://www.anthropic.com/news/joint-statement-cryptography)、[网络安全验证计划](https://support.claude.com/en/articles/14604842)

这是 12-05 联合声明里"会给模型加防护"那句承诺的落地。官方原文：从 12 月 8 日起，使用政策禁止用 Claude **开发新的或改进的方法去破解现实中广泛使用的密码**，或去解决这些密码赖以安全的数学问题。扩展后的防护已在 **Opus 5.5、Fable 5.2、Mythos 5.2** 上线，预计影响 Opus 上**不到 0.006%** 的会话。

- **被覆盖的研究**：攻击今天的标准算法、攻击替代它们的后量子算法、攻击安全通信协议的设计。宝玉补充：使用政策原文还写明已淘汰的老算法也算在内，并指出按这个范围，像 Anthropic 自己 11-30 公布的那类后量子格密码攻击研究，外部用户再拿 Claude 做就在禁止之列（这是宝玉的推断）。
- **不受限的防御性工作**：给 App 加加密、在密码代码里找 bug、替换老旧加密组合、修弱随机种子、按当前最佳实践更新代码；与密码无关的量子算法也不受限。
- **可能被误拦**：官方承认，防护可能拦截并不违规的工作，包括设计新密码，以及与之重叠的数学研究（如数论、计算复杂性理论）。误拦可在 Claude Code 里用 `/feedback` 反馈。
- **适用范围**：对所有客户生效，包括"网络安全验证计划"（Cyber Verification Program）里的客户；受影响的请求很快会单独显示在"cryptanalysis"类别下。
- 宝玉补充的时间线：11-30 Anthropic 公布四篇格密码论文；同日 The Information 报道 OpenAI 首席研究官 Mark Chen 让研究员别再用公司模型攻密码学难题；12-02 NSA 等三部门称收到前沿 AI 公司的私下披露；12-05 两家联合声明；12-08 Anthropic 改政策、上线拦截。Sonnet 5.5 和 Haiku 是否上了这套拦截官方没说；OpenAI 使用政策页（11-20 生效版）目前没有类似条款（宝玉核对，本批未复核）。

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

12-02 是一次「AI 公司向政府披露密码学发现，但细节全部保密」的罕见同步发声；12-05 补上了主体（OpenAI 与 Anthropic）、设定（未发布模型、各自发现、底层数学中已有弱点）和两家自己的迁移截止期（2027 年上半年），但仍然没有点名算法。这件事直接关系到现在还在用的椭圆曲线和 RSA，以及要不要把后量子迁移从「2030 年前的规划」改成眼前的工程。后续若出现算法级的实证或更明确的 CNSA 修订，应回到这篇对照，而不是把 Valsorda 的推断当成已证实的破译。

## 关键词

post-quantum cryptography, PQC, NSA, CISA, ONCD, ML-KEM, ML-DSA, X25519, P-256, RSA-3072, Filippo Valsorda, Matthew Prince, Super Intelligence
