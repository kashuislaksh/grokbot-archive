#!/usr/bin/env python3
"""Verify local relative markdown/image links. Stdlib only."""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK_RE = re.compile(r"(!?\[[^\]]*\])\(([^)]+)\)")


def iter_md_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        # skip .git and ignored scratch/transcripts contents if present
        parts = Path(dirpath).parts
        if ".git" in parts:
            continue
        if ".agents" in parts:
            # allow walking .agents but skip scratch/transcripts trees
            if "scratch" in parts or "transcripts" in parts:
                continue
        for name in filenames:
            if name.endswith(".md"):
                yield Path(dirpath) / name


def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    broken: list[str] = []
    in_fence = False
    rel_file = path.relative_to(ROOT).as_posix()
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in LINK_RE.finditer(line):
            target = m.group(2).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            if target.startswith("/"):
                # absolute URL path or fs — skip non-repo absolutes
                continue
            path_part = target.split("#", 1)[0]
            if path_part == "":
                continue
            dest = (path.parent / path_part).resolve()
            try:
                dest.relative_to(ROOT.resolve())
            except ValueError:
                broken.append(f"{rel_file}:{lineno}: escapes repo: {target}")
                continue
            if not dest.exists():
                broken.append(f"{rel_file}:{lineno}: missing {target}")
    return broken


def main() -> int:
    all_broken: list[str] = []
    n_files = 0
    for md in sorted(iter_md_files(ROOT)):
        n_files += 1
        all_broken.extend(check_file(md))
    print(f"scanned_md_files={n_files}")
    print(f"broken_links={len(all_broken)}")
    for b in all_broken[:50]:
        print(b)
    if len(all_broken) > 50:
        print(f"... and {len(all_broken) - 50} more")
    return 1 if all_broken else 0


if __name__ == "__main__":
    sys.exit(main())
