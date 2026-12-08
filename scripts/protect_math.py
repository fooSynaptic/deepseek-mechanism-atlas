#!/usr/bin/env python3
"""Keep CommonMark from consuming LaTeX escapes before KaTeX reads the page."""
import json
import re
import sys

# Leave example code and fenced blocks alone. Numeric entities are decoded by
# the browser only after Markdown has finished processing emphasis and escapes.
PARTS = re.compile(
    r"(?P<code>^~~~[\s\S]*?^~~~|^\x60{3}[\s\S]*?^\x60{3}|\x60[^\x60\n]*\x60)"
    r"|(?P<math>\$\$[\s\S]*?\$\$|\$[^$\n]+\$)", re.MULTILINE
)


def protect(match):
    if match["code"]:
        return match[0]
    return re.sub(r"[\\_*<>&\[\]]", lambda char: f"&#{ord(char[0])};", match[0])


def visit(sections):
    for section in sections:
        chapter = section.get("Chapter")
        if chapter:
            chapter["content"] = PARTS.sub(protect, chapter["content"])
            visit(chapter["sub_items"])


if __name__ == "__main__":
    if sys.argv[1:2] == ["supports"]:
        sys.exit(0 if sys.argv[2] == "html" else 1)
    context, book = json.load(sys.stdin)
    visit(book["sections"])
    json.dump(book, sys.stdout)
