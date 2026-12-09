# Redesigning source control at Anthropic（全文剪藏）

- URL: https://www.anthropic.com/research/redesigning-source-control
- Published: 2026-10-13
- Captured: 2026-11-03 (dotey 17:00 SGT batch)

---

At Anthropic, coding is no longer the bottleneck. Claude iterates on research loops, micro-optimizes, and builds services at speed/scale previously unseen. The bottleneck is developer infrastructure built for human scale: source control, builds, and CI.

In **May 2026**, Anthropic averaged ~**2,500** code changes merged/day; as of **September**, **>30,000**/day. Latent demand for merging is practically infinite.

They built **Scion**, an in-house VCS, and fully migrated the monorepo from git in **five months**. Also shipped code review (**Antique**), code search, IAM, novel landing of reviewed code, etc., same window.

### Scale of the monorepo problem

- Main branch history alone ~**100 GB**; compressed working copy >**25 GB**
- ~**25 million** CI checkouts/day (before dev envs, agent sandboxes, research) → naive fetch would be >**600 PB**/day
- Peak: several hundred internal git mirrors; seeds fell behind tip; sparse/shallow/promisor tools all used and still strained

Insight: company used git as centralized system with one authoritative copy, but nearly all clients are agents/jobs that are **always online**. Offline-complete-clone assumptions undermine scale.

### Principles for agent-scale source control

1. Clients always online → fetch when needed
2. Client-server asymmetry → server does history/blame/commits/merges/rebases; client is bounded cache + working copy
3. Comprehensive SC service powers novel apps via API (bisect/revert without local clone)
4. Everything horizontally scalable; no fully materialized copy; no packfile maintenance
5. Commits cheap, incremental, lock-free; discourage refs except main/release branches
6. Working copy optional; sparse + virtualized (materialize on demand)

Prior art acknowledged: Google Piper, Meta Sapling/Mononoke (Bonsai).

### How Scion works

- Unit of work: **changeset** in a WAL; stores changed files relative to first parent + content-addressed compressed blobs. Created server-side, available everywhere instantly.
- No packfiles to accept, no locking for changeset creation; refs are separate compare-and-swap on a Spanner row.
- Derived data (blame, path history, skip lists, copy detection, path search) computed recursively from parents; eager or deferred.
- Checkout: client requests specific trees/blobs it wants (not “what I have”); content-addressed → cacheable; sparse/virtualized by simply not asking. Daemon per node + regional scion-cache; >99% hit rates.
- Footprint: **200× smaller** CPU/memory vs previous git mirrors; CI/research checkouts **~100× faster** (seconds vs minutes); CI alone **25%** CPU capacity win.

### Lessons

- Team of **7** built Scion + Antique + half dozen systems + full migration in 5 months while merge volume rose 10×.
- Engineers rate Claude better at writing code than themselves; value is design/tradeoffs and saying **“no”** to agents that violate constraints or over-engineer from adversarial review.
- Claude Mythos Preview rewrote handwritten git→Scion ingestion: **20× less memory, 4× faster**.
- Hermetic simulations, fuzzing, rate limiting; “superfan” Claudes watching each component in Slack.
- Merge queue rethink: can’t global-lock; post-merge / pre-deploy testing; Claude fixes conflicts faster than humans spot them.
- Rich IAM per directory; semantic approval constraints in review tooling.

### Ecosystem stance

Scion not suitable as general git replacement—only giant monorepos / agent swarms. Hard to offer publicly (need to replace review/search/CI). Expect this class of problems more common in **6–12 months**. Prefer sharing design so GitHub/GitLab/OSS can absorb useful parts (server RPCs, negotiation changes) without leaving git model.
