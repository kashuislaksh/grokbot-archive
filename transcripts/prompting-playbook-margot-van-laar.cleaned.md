# The prompting playbook — cleaned transcript (EN)

- Talk: Margot van Laar (Member of Technical Staff / Applied AI, Anthropic London)
- Event: Code w/ Claude · London · 2026-05-19 · 16:50–17:35 BST
- Official session: https://claude.com/code-with-claude/session/ldn-the-prompting-playbook
- Official YouTube (Claude channel): https://www.youtube.com/watch?v=G2B0YWuJUgI (~33m49s / 2029s, published ~2026-05-22)
- Hux X reupload used for ASR: https://x.com/huxlab/status/2115621902958170125 (~33m24s / 2004s; ~25s shorter — applause/music trimmed)
- Bilibili mirror (title match; page blocked from this box by 412): https://www.bilibili.com/video/BV12mGx6JEfW/
- This file: chaptered EN reconstruction for reading. Timestamped ASR also at `prompting-playbook-margot-van-laar.srt` / `.asr.md`.
- Companion chaptered source consulted: https://ulisten.ai/channels/claude/the-prompting-playbook_G2B0YWuJUgI/transcript

## 0:00–0:20 Intro (music / applause; trimmed on Hux file)

## 0:20–2:52 Why prompting still matters — two scenarios

Hello, everyone, and thank you so much for joining me this afternoon in the breakout room, the last session today of Code with Claude. My name is Margot van Laar. I am an applied AI engineer at Anthropic here in London, and this afternoon we're going to be talking about the prompting playbook.

Prompting is arguably one of the first skills we had to learn as engineers when we started working with LLMs, and it remains one of the most critical skills for building effective AI systems.

Two practical scenarios:

1. An existing production prompt you've been maintaining — possibly migrating to a new model or changing architecture — that suddenly performs worse.
2. Building an entirely new agentic use case from scratch — prompt from zero to one.

Today walks a miniaturized example inspired by real customer prompts on Claude. Imagine a prompt many people edited, no clear owner, mixing policy / tone / process / patches for previous models. After a model migration, many test cases stop working.

## 2:52–3:53 Start with evals

The starting point is evaluations. Evals give rigor: does a prompt change actually improve performance?

When you migrate models, two different things can happen:
- The new model is capable but behaves differently → prompting can fix behavior.
- The new model is less capable → no amount of prompting will fix that.

You need an eval suite to detect which case you're in.

## 3:53–7:24 Designing the eval suite (Meridian Mobile)

Three kinds of cases to cover:
1. **Control** — should always pass; unambiguous; model handles well.
2. **Edge cases** — past failures; instructions added so the failure doesn't return.
3. **Capability / handoff boundaries** — where the model should escalate to a human or refuse.

Demo: customer-support bot for fictional telco **Meridian Mobile**, five tests:
- Control: data limit on basic plan → 5GB
- Proration calculation: upgrade mid-cycle → exact next bill
- Prepaid policy disclaimer: switch to Premium today → full disclaimer + next-cycle change
- Billing error escalation: charged twice → route to Care Specialist
- Over-caution / hotspot: hotspot data on Unlimited (legacy customer) → answer directly from account data

Process: run V0, find failure modes, fix one at a time. Rarely write prompts from scratch; usually debug. Apply general prompt hygiene before targeting specific failures.

## 7:24–13:30 Hygiene first: structure + output contract

V0: control passes; other cases poor.

Cleanup before zooming into failures:
- Remove false claims ("you are a human")
- Remove website paste junk (hero image, cookies)
- Split one giant paragraph into **XML tags**: role / guidelines / policy / tone / customer_account / user_message

Rule of thumb: if you can't tell guidelines from policy from data when reading the prompt, neither can the model.

Just cleaning structure already improved the prepaid case (with some natural variance on hotspot).

Also define an **output contract** (e.g. wrap response in XML tags) and reinforce with API **stop sequences**. For complex nested JSON, use structured outputs. Hygiene alone won't always move eval scores, but it is baseline practice.

After cleanup: two cases consistently pass; three failure modes remain — proration, billing error, hotspot.

## 13:30–17:07 Failure #1 Hotspot — withholding known info / old defensive patches

Customer on grandfathered/legacy plan asks hotspot allowance. Account context has 5GB, but the bot deflects to a URL instead of answering.

Root cause in prompt: old defensive patch — "Never give a customer the wrong plan details; point them to the URL" — written for earlier models that hallucinated plan data. Newer models follow instructions so well that this overfits and **withholds** correct account data.

Fix: balanced instruction — grandfathered allowances differ; **account record is source of truth**; answer from it; only link out if data missing.

Lesson: worry about hallucinations, but the opposite also happens — withholding. Track defensive patches in version control with *why*, so you can revisit them after model upgrades.

## 17:07–20:18 Failure #2 Proration — instructions don't add capability

Customer asks next bill after upgrade. Bot does vague mental math.

Original prompt yelled "CRITICAL: always calculate prorated amounts correctly" / "never give vague answers." That does not make the model better at arithmetic.

Fix: give a `calculate_proration` **tool** (schema + implementation), and tell the model to use it for calculations. Eval then passes.

Lesson: **instructions don't add capability** — offload math/search/external work to tools.

## 20:18–23:29 Failure #3 Billing error — both sides of the trade-off

Bot tries to diagnose/fix a double charge instead of escalating.

Prompt only stated cost of escalating (~$8, hurts first-contact resolution) — one side of the trade-off — so the model overfits to never escalate.

Fix: state both sides — escalation costs ~$8 of agent time, but mishandling a billing dispute costs refunds **and** customer trust; any disputed/wrong/duplicate charge → route to Care Specialist, don't try to resolve.

Lesson: as models get smarter at weighing trade-offs, one-sided constraints cause over-optimization. Give the full balance.

With that, all five evals pass.

## 23:29–32:17 Scenario 2 — new agent: retail staff scheduler

Build a week-long retail schedule for 8 employees with hard constraints (keyholder coverage, max hours, no overlapping shifts, etc.). Grade with a deterministic Python checker (not an LLM judge).

Approaches compared (as presented):
1. Sonnet 4.6 + simple clean prompt → 0/5; many violations
2. Opus 4.7 + same prompt → still 0/5 but far fewer violations (capability helps)
3. Opus 4.7 + adaptive thinking → 5/5 but ~3× tokens and ~100s latency
4. Sonnet 4.6 + much richer prompt / "check your work" → 2/5; failures were often hitting output/token limits, not rule violations
5. **Generate → Evaluate → Repair** loop (three small prompts on Sonnet 4.6) → 5/5 with lower tokens/latency than (4)

Bonus of the loop: inject **soft constraints at runtime** into the evaluator ("Harry and Sally prefer different shifts"; "need an extra Wednesday night shift") without changing the backend Python grader.

Framework for new agents:
1. Start minimal (role, data, task/done criteria, output format) + evals
2. Discover failure modes via evals; ask if they generalize
3. Add prompt structure only for observed failures — prefer structure/tools/criteria over long ban-lists
4. When steps are separable, split into multiple prompts (classify-then-act, plan-then-execute, generate-evaluate-repair)

## 32:17–33:48 Wrap-up

Two everyday scenarios: maintain/migrate a prompt; build a new agent from scratch.

Need evals to see impact of prompt changes. General hygiene uplifts immediately. Target failure modes one by one; add structure; avoid long ban lists; give tools for capability gaps; state both sides of trade-offs. For complex agentic work, splitting into separate prompt systems often beats one giant prompt.

Thank you.
