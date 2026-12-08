#!/usr/bin/env python3
"""Render the public table of contents from the shared reading plan."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    plan = json.loads((ROOT / "scripts/contents.json").read_text(encoding="utf-8"))
    lines = ["# Summary", "", f'[Contents]({plan["home"]})', ""]
    seen = {plan["home"]}
    for title, entries in plan["sections"]:
        lines.extend([f"# {title}", ""])
        for chapter, label, children in entries:
            for i, (path, text) in enumerate([(chapter, label), *children]):
                if path in seen or not (ROOT / "book" / path).is_file():
                    raise ValueError(f"Repeated or missing chapter: {path}")
                seen.add(path)
                lines.append(("  " if i else "") + f"- [{text}]({path})")
        lines.append("")
    (ROOT / "book/SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated contents for {len(seen)} chapters")


if __name__ == "__main__":
    main()
