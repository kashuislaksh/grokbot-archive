# Scaling Git at OpenAI（全文剪藏）

- URL: https://openai.com/index/scaling-git-at-openai/
- Published: 2026-11-02
- Authors: Aaron Friel, Taylor Blau, Ted Nyman
- Captured: 2026-11-03 (dotey 17:00 SGT batch)

---

Building agentic-scale scale source control while investing in the Git ecosystem.

Over the past year, the size and demands on our monorepo have increased at a staggering pace. It was clear that we needed to revamp our source control system to scale to the level of concurrent work that Codex makes possible.

We built **Pando**, a new backend for Git repositories, without interrupting any engineering work or changing how our team uses Git. Pando now powers all development in OpenAI’s monorepo. Pando is designed to meet two ambitious goals: first, horizontally scalable writes, optimized for concurrent pushes to many branches. And second, maximize read throughput, so clients can download data fast enough to fully saturate their available network bandwidth.

We met these goals while retaining compatibility with the Git protocol and client. In production, Pando cut median push latency by nearly 5x (elsewhere ~80%). It now delivers nearly a petabyte of Git data per day.

## Why we needed a new source control system

Codex has changed the scale and pace of development at OpenAI, enabling engineers to do far more work in parallel. That means more branches and pushes, more merges, and more fetches and clones from development environments, research jobs, and CI.

These demands compound. One engineer now has several changes ready for CI at once, and each push can set several jobs fetching the same commit.

Starting around the end of last year, the systems supporting our monorepo were struggling: slow fetches and pushes, failed merges, reliability at times below 90%.

Git grew out of exchanging patches via email. OpenAI wanted to keep building on that work while rebuilding the backend for parallel branch pushes and concurrent readers.

### Engineering for Git at scale

Two dimensions: many writers pushing different branches; many readers fetching the same history.

1. Pando coordinates updates to each branch independently. Unrelated branches proceed in parallel. Tradeoff: a reader looking at several branches can see them at different points in time.
2. Pando reuses packfiles across fetches instead of generating an individual packfile per client.

## Existing patterns evaluated

**Three-phase commit (3PC):** complete repo on several replicas; majority must accept ref update; refs updated one at a time; disk/latency on push path.

**Write-ahead log (WAL):** shared manifest in blob storage; packfiles upload in parallel but unrelated branches still contend on one manifest; replicas can fall behind indexing.

## Architecting Pando

Compromises vs typical Git assumptions:
- No repository-wide consistency (causal consistency / per-ref serializability instead)
- Reuse packfiles rather than unique packs per client

### Causal consistency

Push stores packfile as immutable blob; each branch move records a ref version (new tip, pack, dependencies) in a metadata store. Fetching replays ref versions. Clients only conflict when pushing the same ref. No point-in-time snapshot of all refs.

Default: when pushing a feature branch, advertise only designated trunk as base → median packfile under 20 KiB, p99 under 3 MiB.

### Reads / packfile-uri

Uses Git `packfile-uri` to return empty inline pack + links to stored packs; Express caches packs regionally; >99% cache hit; 10 Gbps saturating clones on commodity VMs. OpenAI contributed packfile-uri improvements upstream.

### Compaction

LSM-like covers L0→L4; packs kept at every level; logarithmic fetch planning.

## Building & deploying

- Built with Codex: kick-off to production in **10 weeks**. Core design by one engineer; implemented by agent teams; deployed by a handful of engineers. Production traffic from April 2026.
- Rust greenfield; conformance suite; deterministic simulation testing.
- GPT-6 Astra agents wrote Lean/TLA+ formalization; multi-hundred-hour sessions; Daybreak red-team agents.
- Deployed first as read/write-through proxy; wrapper CLI migration; Codex skills for migrating checkouts.

### Results (production)

- Median push latency down nearly **80%**
- Nearly **1 PB/day** Git data with few CPU cores
- Peak **57 TB** in a single hour; >99% from local disk cache

## Contributing upstream

Fixes for concurrent downloads, interrupted transfers, packfile-uri tracing, parallel pack download/index in OpenAI’s Git build, “explicit haves” for force-with-lease against trunk-only packs. Several improvements already in upstream Git.

## What’s next

Exploring sharing Pando technology with users; other agent-collaboration workloads on shared Git repos. Expect other teams to hit similar limits as agents produce more software.
