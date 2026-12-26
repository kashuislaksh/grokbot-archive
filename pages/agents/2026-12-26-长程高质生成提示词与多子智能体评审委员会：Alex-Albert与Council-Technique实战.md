# 长程高质生成提示词与多子智能体评审委员会：Alex Albert 与 Council Technique 实战

- Source: https://x.com/alexalbert__/status/2135109365401309225 （解释帖 https://x.com/alexalbert__/status/2135109377476681749 ，@threeaus 推荐 https://x.com/threeaus/status/2136472850131481007 ，@dotey 转发 https://x.com/dotey/status/2136538332100464836 ）、https://x.com/jankrom123/status/2135977772715532605 （@threeaus 转述 https://x.com/threeaus/status/2136273307788087304 ，@dotey 转发 https://x.com/dotey/status/2136302868927762772 ）
- Captured: 2026-12-26 08:40 +08:00
- Evidence: x-thread

## 一、Alex Albert 的 Opus 5.6 长程高质生成提示词

Anthropic 的 **Alex Albert**（`@alexalbert__`）公开了一段用于 Opus 5.6 一次性生成高质量 3D 游戏/视频（也可迁移至前端、可视化、交互产物）的提示词片段，`@threeaus` 实测称在每个产物上使用均明显提升模型认真度：

> I want this to be at the level of quality where someone who does this for a living would be impressed. You have as many hours as you need and I'd like you to take your time. I won't be around to answer questions so make the creative calls yourself.
>
> Start by studying references of the real thing and get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and compare it to your references. Check back-to-back frames for flicker and strange motion. If it's interactive, play with it like I would. Fix whatever looks worst and then look again.
>
> I'll notice small details like if one tree or the water in the background looks fake. If something still looks off after a few tweaks, it's fine to throw it out and rebuild it.
>
> When you think you're done, treat that as your first draft. Have a fresh subagent critique the frames like a picky expert would and then take another full pass.
>
> Use quick previews while you work and leave enough time for a really sharp final render. Look over that final version too and tell me what's still weak or what you couldn't check.

### 生效原因（作者自述三要点）
1. **锚定真实参考**：要求先研究真实参考（或允许模型自行查找参考图），把审美标准锚定在“业内从业者都会惊叹”的水准。
2. **解除时间焦虑，防止过早收尾**：明确告知拥有“不限小时数”且用户不在场、自主做创意决策，抑制模型默认急于交差的倾向。
3. **强制“初稿 → 独立子智能体挑刺 → 重做整轮”闭环**：要求用快速预览迭代、放大对比参考、检查相邻帧闪烁与交互手感，允许局部推倒重做，并派全新子智能体以挑剔专家视角审稿后再做一整轮精修，最后如实汇报残余短板。
- **成本提示**：耗时与 Token 消耗极高，作者通常在 `xhigh / max effort` 下开过夜任务。

## 二、Jan Krom 的 AI 游戏打磨三原则与 Council Technique

开发者 **Jan Krom**（`@jankrom123`）分享了用 Codex / AI 做出高拟真、高音效品质游戏的三大方法：
1. **有品味（Have taste）**：模型无法替代人类定义什么是“好玩”，必须由人把控脚步声、光照反射、重力、移动手感与核心循环等上千个微小决策。
2. **高频纠偏（Steer a lot）**：不要幻想 one-shot 出好游戏；作者常用语音转文字连续讲数分钟描述视听与手感愿景，发现跑偏立刻中途打断纠偏。
3. **评审委员会技巧（Council Technique）**：
   - 指令模型组建 **3 个子智能体组成的委员会**，持续迭代，直到委员会在 **视觉特效（VFX）、音频、画面、动画、光照、玩法、性能、外观、照片级真实感** 这 9 个维度上全部给出 **10/10** 才停手。
   - **关键进阶动作（防满分通胀）**：当委员会首次全员打出 10/10 时，告诉它**重新校准——把现在的 10/10 当作新的 1/10**，如此循环往复继续拔高上限。
