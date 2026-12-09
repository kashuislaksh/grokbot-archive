# SkillPrivus：在安装前静态审计 Agent Skills 的「使用中隐私」伤害（arXiv:2611.26747）

- Source: [SkillPrivus: Uncovering PRIVacy of USe Harms in Agentic Skills](https://arxiv.org/abs/2611.26747)（Mariana Fernandez-Espinosa、Ivoline Ngong、Keerthiram Murugesan、Karthikeyan Natesan Ramamurthy；arXiv 周一 2026-11-23 新稿；本批打开了列表摘要和摘要页，未打开 PDF）
- Captured: 2026-11-24 每日科研简报
- Confidence: 数字来自打开的摘要。这是作者在公开市场技能包上的静态审计，不是对真实用户数据外泄的实测；摘要也未给出代码仓库地址。

## 一句话

Agent Skills 是可安装的说明和代码，往往能访问用户的文件、账号和数据。即便技能在做它声称的任务，也可能推断敏感属性、留下不必要的信息，或把数据交给出乎预期的接收方。SkillPrivus 在安装前做静态审计、并不执行技能：从代码和自然语言说明里抽出数据操作，落到源码证据上，再用情境完整性（Contextual Integrity）判断是否合适。作者把它用在公开市场的 **726** 个真实技能上，其中 **563** 个处理个人数据；在这些处理个人数据的技能里，有 **307** 个（**54.5%**）被标出至少一处潜在违规。其判断与三名盲评标注者在可裁决的数据移动上一致率为 **83.2%**（κ=**0.35**）。被标出的行为包括敏感推断、超出声称任务的信息使用，以及向意外接收方披露。摘要的结论是：隐私伤害可以来自技能的常规功能，而不只是明显的恶意代码。
