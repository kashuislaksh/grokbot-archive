---
name: ai-research-daily
description: >-
  Daily AI/arXiv research brief for grokbot-archive. Paths and failure handling
  aligned with .agents/memory/ai-daily-crawl-rules.md.
---

# 每日 AI 科研简报（Canon）

## When

Daily research brief covering LLM / SFT / RL / Tool-use / Agent news by nature (not every item needs reproduction value).

## Before write

1. Clean tree → `git pull --rebase`.
2. Read `README.md`. Check arXiv [localtime](https://arxiv.org/localtime) and which announcement session is live.

## Write paths

- Brief: `briefs/daily/YYYY-MM-DD-research.md`
- Paper cards: `pages/literature/YYYY-MM-DD-<中文slug>.md`
- Engineering / product synthesis: `pages/agents/YYYY-MM-DD-<中文slug>.md`
- URL ledger: `.agents/logs/crawls/YYYY-MM-DD-research.md`

## Method

- Open only sources you actually fetch; list them in Coverage.
- Default paper evidence: `abstract-only` unless a fulltext PDF was read.
- Dedup against existing `pages/` cards with relative links.
- On 403/429: record the gap; do not invent entries.
- Out of scope: information geometry, optimal transport, target tracking, quant finance (use weekly quant skill).

## See also

- `.agents/memory/ai-daily-crawl-rules.md`
