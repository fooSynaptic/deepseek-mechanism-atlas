#!/usr/bin/env python3
"""Validate local Markdown links and flag paths outside the repository."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BOOK = REPO / "book"
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#]+)\)|src=[\"']([^\"']+)[\"']")
# Absolute paths and hrefs that resolve outside the repo root.
SKIP = {"embeddings", "key", "query", "note", "link"}
REPO_ROOT = REPO.resolve()


def _escapes_repo(md: Path, href: str) -> bool:
    """True if href is absolute or resolves outside REPO."""
    norm = href.replace("\\", "/").split("#", 1)[0]
    if not norm:
        return False
    if norm.startswith("/"):
        return True
    try:
        target = (md.parent / norm).resolve()
    except OSError:
        return False
    try:
        target.relative_to(REPO_ROOT)
    except ValueError:
        return True
    return False

SKIP = {"embeddings", "key", "query", "note", "link"}


def should_skip_md(md: Path, root: Path) -> bool:
    rel = str(md.relative_to(root)).replace("\\", "/")
    if root == REPO and rel.startswith("book/"):
        return True
    if root == BOOK and rel.startswith("09-appendix/material/"):
        return True
    prefixes = (
        "docs/material/meta/",
        "scripts/",
        "09-appendix/material/meta/",
    )
    return any(rel.startswith(p) for p in prefixes)


def is_outside(href: str, md: Path) -> bool:
    norm = href.replace("\\", "/")
    if norm.startswith(("http://", "https://", "mailto:", "#")):
        return False
    if str(md).startswith(str(REPO / "docs/material")):
        if norm.startswith(("./papers/", "../papers/", "papers/")):
            return False
    if "docs/material/" in norm or norm.startswith("../material/"):
        return False
    return _escapes_repo(md, norm)


def scan(root: Path, label: str) -> tuple[int, int, list, list]:
    broken, outside = [], []
    for md in root.rglob("*.md"):
        if should_skip_md(md, root):
            continue
        for m in LINK_RE.finditer(md.read_text(encoding="utf-8", errors="replace")):
            h = (m.group(1) or m.group(2) or "").split("#")[0]
            if not h or h in SKIP or "..." in h:
                continue
            if h.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if is_outside(h, md):
                outside.append((md.relative_to(REPO), h))
                continue
            base = md.parent
            if md.is_relative_to(REPO / "i18n/zh") and not h.endswith(".md"):
                # Both editions serve media and paper sources from the same directory.
                base = BOOK / base.relative_to(REPO / "i18n/zh")
            if not (base / h).resolve().exists():
                broken.append((md.relative_to(REPO), h))
    print(f"{label}: broken={len(broken)} outside={len(outside)}")
    return len(broken), len(outside), broken, outside


def main() -> int:
    import subprocess

    subprocess.run([sys.executable, str(REPO / "book/build_book.py")], check=True)

    b1, o1, br1, ou1 = scan(REPO, "SOURCE")
    b2, o2, br2, ou2 = scan(BOOK, "BOOK")
    for x in br1[:15]:
        print("  B", x[0], "->", x[1])
    for x in ou1[:10]:
        print("  O", x[0], "->", x[1])
    for x in br2[:15]:
        print("  B", x[0], "->", x[1])
    total = b1 + o1 + b2 + o2
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
