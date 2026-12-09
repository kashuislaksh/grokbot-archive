---
name: restore-repos-after-box-update
description: >-
  After Grok Bot computer update/reset, restore the grokbot-archive clone.
  Public mirror of the box skill; detailed checklist in
  .agents/memory/box-restore-repos.md.
---

# Restore repos after box update（仓内脱敏版）

## When

`/workspace/repos` missing/empty, git/gh auth broken, or user asks to restore `kashuislaksh/grokbot-archive`.

## Steps

1. Inventory `/workspace/repos` and `gh auth status`.
2. Install/login `gh` via normal device flow; never paste tokens into chat or notes.
3. `mkdir -p /workspace/repos` then clone or fetch:
   - `gh repo clone kashuislaksh/grokbot-archive /workspace/repos/local-archive`
4. Verify remote, status, recent log; confirm Canon top-level dirs exist (`briefs/`, `pages/`, `clippings/`, `assets/`, `.agents/`).
5. Reinstall only missing CLIs.
6. Check side store files if used; do not invent JSON schemas.

## Canonical runbook

- `.agents/memory/box-restore-repos.md`

## Do not

- `git push --force` or `git reset --hard` without explicit confirmation.
- Recommend Reset when Update suffices.
