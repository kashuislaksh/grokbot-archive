---
name: quant-weekly-scan
description: >-
  Weekly quant finance literature sweep (volatility / risk models) into Canon
  paths. Execution detail in .agents/memory/quant-weekly-scan-rules.md.
---

# 每周量化研究扫描（Canon）

## When

Weekly Beijing-time Monday-oriented batch for directions A–D (realized vol, HAR-style forecasting, fundamental risk models, retransformation / auction-related prediction).

## Before write

1. Clean tree → `git pull --rebase`.
2. Read `README.md` and `pages/quant-research-overview.md`.

## Write paths

- Weekly: `briefs/weekly/YYYY-MM-DD-quant.md`
- Cards: `pages/literature/YYYY-MM-DD-<中文slug>.md`
- PDFs: `assets/literature/<id>-<slug>.pdf`（PDF 文件名保持 id-slug，不改中文日期名）
- Card local PDF link: `../../assets/literature/<id>-<slug>.pdf`
- Ledger: `.agents/logs/crawls/YYYY-MM-DD-quant.md`

## Method

- Whale-swallow related papers; keep a short「建议优先看」list.
- Sources: arXiv q-fin (+ listed stats/econ complements), Crossref, OpenAlex; note 429/403 limits honestly.
- Verify arXiv ET session via localtime before claiming coverage.

## See also

- `.agents/memory/quant-weekly-scan-rules.md`
