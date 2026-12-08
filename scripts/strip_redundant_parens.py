#!/usr/bin/env python3
"""Strip non-essential parenthetical meta-comments from docs/*.md."""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"

# Meta-only parentheticals (full-width or half-width parens).
STRIP_RES = [
    re.compile(r"[（(]\u8bba\u6587[^）)]*[）)]"),
    re.compile(r"[（(]\u539f\u6587[^）)]*[）)]"),
    re.compile(r"[（(]\u793e\u533a[^）)]*[）)]"),
    re.compile(r"[（(]\u5df2\u5408\u5e76[）)]"),
    re.compile(r"[（(]\u975e\u9605\u8bfb\u5165\u53e3[）)]"),
    re.compile(r"[（(]\u5bf9\u5e94\u539f\u6587[^）)]*[）)]"),
    re.compile(r"[（(]Raschka \u6574\u7406[）)]"),
    re.compile(r"/ Raschka \u6574\u7406"),
    re.compile(r"[（(]DeepSeek \u63a8\u7406\u52a0\u901f · \u552f\u4e00\u5165\u53e3[）)]"),
    re.compile(r"[（(]arXiv:[^）)]*[）)]"),  # in titles when redundant
]

# Keep substantive parens: math, links, short disambiguation like （\u975exxx） with \u975e
KEEP_HINT = re.compile(
    r"[（(]"
    r"(?:\u975e(?!\u8bba\u6587)|\u7ea6 |\u4ec5 |\u53ef\u9009|Classical|State|inactive|PD |GPU|CPU|EN\)|"
    r"0\\s*\\le|k\{|\\$|§\d|\u89c1 |\u542b |\u76f8\u5bf9 |\u5bf9\u7167 |Figure \d+ —)"
)


def clean_line(line: str) -> str:
    if KEEP_HINT.search(line):
        # Still strip paper meta even if line has keep hints, unless only keep part
        pass
    out = line
    for pat in STRIP_RES:
        out = pat.sub("", out)
    # Collapse double spaces left in headings / prose
    out = re.sub(r"  +", " ", out)
    out = re.sub(r" +([，。；：、])", r"\1", out)
    out = re.sub(r"： +", "：", out)
    out = re.sub(r" +#", " #", out)
    return out.rstrip() + ("\n" if line.endswith("\n") else "")


def main() -> None:
    n_files = n_lines = 0
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines(keepends=True)
        new_lines = [clean_line(ln) if ln.strip() else ln for ln in lines]
        new_text = "".join(new_lines)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            n_files += 1
            n_lines += sum(1 for a, b in zip(lines, new_lines) if a != b)
    print(f"OK strip_redundant_parens: {n_files} files, {n_lines} lines touched")


if __name__ == "__main__":
    main()
