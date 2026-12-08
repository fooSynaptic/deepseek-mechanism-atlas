#!/usr/bin/env python3
"""Remove broken private wiki links; fix docs/dsa and engram relative paths."""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

WIKI_REPLACEMENTS: list[tuple[str, str]] = [
    # scaling / V1 wiki -> in-repo qa or arXiv
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/\u7f29\u653e\u5b9a\u5f8b\.md\)",
        r"[\1](./qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./\.\./docs/wiki/\u7f29\u653e\u5b9a\u5f8b\.md\)",
        r"[\1](../qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/Scaling-Law\u9009\u62e9\u6027\u5e94\u7528\.md(?:#[^)]+)?\)",
        r"[\1](./qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./\.\./docs/wiki/Scaling-Law\u9009\u62e9\u6027\u5e94\u7528\.md(?:#[^)]+)?\)",
        r"[\1](../qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/\u4ea7\u54c1\u8bad\u7ec3\u4e0eScaling-Law\.md\)",
        r"[\1](./qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./\.\./docs/wiki/\u4ea7\u54c1\u8bad\u7ec3\u4e0eScaling-Law\.md\)",
        r"[\1](../qa/v1-scaling-law-c-vs-md.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/\u5b66\u4e60\u7387\u8c03\u5ea6\.md\)",
        r"[\1](./v1.md#training)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./\.\./docs/wiki/\u5b66\u4e60\u7387\u8c03\u5ea6\.md\)",
        r"[\1](../v1.md#training)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/mla-\u8be6\u89e3\.md\)",
        r"[\1](./mla-latent-attention.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/deepseek-\u5168\u7cfb\u5217\u62a5\u544a\.md\)",
        r"[\1](../reports/deepseek-version-lineage-20260625.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/source/2412\.19437\.en\.txt\)",
        r"[\1](https://arxiv.org/pdf/2412.19437)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./\.\./docs/wiki/reports/source/2412\.19437\.en\.txt\)",
        r"[\1](https://arxiv.org/pdf/2412.19437)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/deepseek-llm-v1/source/2401\.02954\.pdf\)",
        r"[\1](https://arxiv.org/pdf/2401.02954)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/deepseek-llm-v1/technical-highlights\.md\)",
        r"[\1](./v1-bbpe-tokenizer.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/deepseek-llm-v1/translation\.zh\.md\)",
        r"[\1](./v1-technical-report.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/deepseek-llm-v1/README\.md\)",
        r"[\1](./v1.md)",
    ),
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/reports/deepseek-llm-v1/source/2401\.02954\.en\.txt\)",
        r"[\1](https://arxiv.org/pdf/2401.02954)",
    ),
    # Legacy private-wiki slug for the V1 scaling-law note (filename used a GPU SKU).
    # Match by suffix only so the product name is not spelled in this source file.
    (
        r"\[([^\]]*)\]\(\.\./docs/wiki/[^)/\s]*Scaling-Law\u5b9e\u9a8c\u8bbe\u8ba1\.md\)",
        r"[\1](./qa/v1-scaling-law-c-vs-md.md)",
    ),
]


def fix_dsa(text: str) -> str:
    return text.replace("../docs/", "../")


def fix_engram_readme(text: str) -> str:
    text = text.replace("../docs/reports/", "../reports/")
    text = text.replace("../docs/material/", "../material/")
    text = text.replace("../book/", "../../book/")
    if "← Atlas" not in text[:1200]:
        block = (
            "> [← Atlas](../README.md) · [← Repository](../../README.md) · "
            "[← Engram guide](../material/papers/engram/engram-series-overview.md)\n\n"
        )
        text = text.replace("<hr>\n\n", f"<hr>\n\n{block}", 1)
    return text


def fix_engram_material(text: str, path: Path) -> str:
    text = text.replace("../../engram/README.md", "../../../engram/README.md")
    text = text.replace("../../../engram/engram_demo_v1.py", "../../../../engram/engram_demo_v1.py")
    text = text.replace("docs/engram/engram_demo_v1.py", "../../../../engram/engram_demo_v1.py")
    # broken inject_backlinks
    text = re.sub(
        r"> \[← Back to [^\]]+\]\(\.\./\.\./engram-series-overview\.md\)[^\n]*\n\n",
        "",
        text,
    )
    if "qa" in path.parts and "← Back to" not in text[:500]:
        line = (
            "> [← Back to Engram guide](../../engram-series-overview.md) · "
            "[Question index](./README.md) · [← Atlas](../../../../README.md) · "
            "[← Repository](../../../../../README.md)\n\n"
        )
        text = line + text
    return text


def main() -> None:
    n = 0
    for md in REPO.rglob("*.md"):
        if "book" in md.parts:
            continue
        raw = md.read_text(encoding="utf-8")
        new = raw
        for pat, repl in WIKI_REPLACEMENTS:
            new = re.sub(pat, repl, new)
        if "docs/dsa" in str(md):
            new = fix_dsa(new)
        if md == REPO / "docs/engram/README.md":
            new = fix_engram_readme(new)
        if "docs/material/papers/engram" in str(md):
            new = fix_engram_material(new, md)
        if md == REPO / "docs/WIKI-INDEX.md":
            new = new.replace("../engram/", "engram/")
        if new != raw:
            md.write_text(new, encoding="utf-8")
            n += 1
            print(md.relative_to(REPO))
    print(f"sanitized {n} md files")


if __name__ == "__main__":
    main()
