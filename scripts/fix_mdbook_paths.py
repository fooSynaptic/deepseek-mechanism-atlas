#!/usr/bin/env python3
"""Post-process mdBook HTML for GitHub Pages project sites.

GitHub Pages serves this book at ``/deepseek-mechanism-atlas/``.  mdBook emits
relative ``../`` links that escape the project prefix on root/index pages, and
unencoded CJK path segments return 400.  Rewrite internal links to absolute,
percent-encoded URLs under site-url and fix search index paths to match.
"""
from __future__ import annotations

import json
import re
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "mdbook-out"
BOOK_TOML = REPO / "book.toml"

SKIP_PREFIXES = ("http://", "https://", "//", "mailto:", "javascript:", "data:")
ATTR_RE = re.compile(r'(href|src)="([^"]+)"')
PATH_TO_ROOT_RE = re.compile(r'var path_to_root = "[^"]*";')
# Keep static resources relative to their chapter for local previews.
STATIC_ASSET_SUFFIXES = {
    ".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico",
    ".css", ".js", ".woff", ".woff2", ".ttf", ".json",
}


def is_static_asset(href: str) -> bool:
    path = href.split("#", 1)[0].split("?", 1)[0]
    return PurePosixPath(unquote(path)).suffix.lower() in STATIC_ASSET_SUFFIXES
MATHJAX_RE = re.compile(
    r"<!-- MathJax[^>]* -->[\s\S]*?"
    r"<script async src=\"[^\"]*(?:MathJax|mathjax)[^\"]*\"></script>\s*",
    re.IGNORECASE,
)
KATEX_HEAD = """<!-- KaTeX: $...$ / $$...$$ (IDE / VS Code Preview delimiters) -->
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
        <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
        <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
"""


def read_site_url() -> str:
    text = BOOK_TOML.read_text(encoding="utf-8")
    m = re.search(r'^site-url\s*=\s*"([^"]+)"', text, re.MULTILINE)
    if not m:
        raise SystemExit("book.toml missing output.html site-url")
    url = m.group(1)
    return url if url.endswith("/") else url + "/"


SITE_URL = read_site_url()


def encode_segment(part: str) -> str:
    if part in (".", "..", ""):
        return part
    return quote(unquote(part), safe="")


def encode_book_rel(rel: str) -> str:
    frag = ""
    if "#" in rel:
        rel, frag = rel.split("#", 1)
        frag = "#" + frag
    encoded = "/".join(encode_segment(p) for p in rel.split("/") if p)
    return encoded + frag


def site_href(rel: str) -> str:
    return SITE_URL + encode_book_rel(rel)


def resolve_relative(href: str, page_dir: PurePosixPath) -> str | None:
    if not href or href.startswith(SKIP_PREFIXES):
        return None
    if href.startswith(SITE_URL):
        return href
    frag = ""
    if "#" in href:
        href, frag = href.split("#", 1)
        frag = "#" + frag
    if href.startswith("/"):
        rel = href.lstrip("/")
    else:
        rel = PurePosixPath(page_dir, href).as_posix()
    parts: list[str] = []
    for part in rel.split("/"):
        if part == "..":
            if parts:
                parts.pop()
        elif part not in (".", ""):
            parts.append(part)
    if not parts:
        return None
    return site_href("/".join(parts)) + frag


# Old bookmarks still point to headings that used abbreviated model names.
MODEL_HEADING_ALIASES = {
    "a-technical-reading-of-v3-r1-and-v32": "a-technical-reading-of-deepseek-v3-deepseek-r1-and-deepseek-v32",
    "from-v3-to-v31": "from-deepseek-v3-to-deepseek-v31",
    "what-v32-exp-isolates": "what-deepseek-v32-exp-isolates",
    "v32-and-its-variants": "deepseek-v32-and-its-variants",
    "reading-raschka-on-v3-through-v32": "reading-raschka-on-deepseek-v3-through-deepseek-v32",
    "where-r1-uses-verification": "where-deepseek-r1-uses-verification",
    "r1-zero": "deepseek-r1-zero",
    "four-stages-of-r1": "four-stages-of-deepseek-r1",
    "v4-kv-layout": "deepseek-v4-kv-layout",
    "disk-prefix-caching-in-v4": "disk-prefix-caching-in-deepseek-v4",
    "byte-level-bpe-and-the-v1-vocabulary": "byte-level-bpe-and-the-deepseek-llm-vocabulary",
    "deepseek-v31-and-terminus": "deepseek-v31-and-deepseek-v31-terminus",
    "what-does-the-v4-indexer-cache-hold": "what-does-the-deepseek-v4-indexer-cache-hold",
    "fp8-scaling-and-accumulation-in-v3": "fp8-scaling-and-accumulation-in-deepseek-v3",
    "from-dense-v1-to-sparse-v3": "from-deepseek-llm-to-deepseek-v3",
    "testing-the-deepseek-v1-scaling-law": "testing-the-deepseek-llm-v1-scaling-law"
}


def patch_html(path: Path) -> None:
    page_dir = PurePosixPath(path.relative_to(OUT).parent.as_posix())
    if page_dir.parts == (".",):
        page_dir = PurePosixPath()

    def repl(m: re.Match[str]) -> str:
        attr, val = m.group(1), m.group(2)
        if val.startswith("#"):
            return m[0]
        if not val.startswith(SKIP_PREFIXES):
            val = re.sub(r"(^|/)README\.html(?=#|$)", r"\1index.html", val)
        if attr == "src" and val.endswith(".svg") and not val.startswith(SKIP_PREFIXES):
            detail = "details/" + PurePosixPath(val).name
            if (OUT / detail).is_file():
                return f'{m[0]} data-detail="{site_href(detail)}"'
        if is_static_asset(val):
            return m.group(0)
        new = resolve_relative(val, page_dir)
        return m.group(0) if new is None else f'{attr}="{new}"'

    text = path.read_text(encoding="utf-8")
    text = ATTR_RE.sub(repl, text)
    if path.name != "print.html":
        for old, new in MODEL_HEADING_ALIASES.items():
            if f'id="{new}"' in text and f'id="{old}"' not in text:
                text = re.sub(rf'(<h[1-6] id="{new}">)', rf'\1<span id="{old}" aria-hidden="true"></span>', text, count=1)
    if path.name == "02-guide.html":
        text = text.replace('<h2 id="deepseek-model-family">', '<h2 id="deepseek-model-family"><span id="find-a-model"></span>')
    text = PATH_TO_ROOT_RE.sub(f'var path_to_root = "{SITE_URL}";', text)
    text = patch_mathjax(text)
    path.write_text(text, encoding="utf-8")


def patch_mathjax(text: str) -> str:
    if "<!-- KaTeX:" in text or "katex.min.js" in text:
        return text
    if MATHJAX_RE.search(text):
        return MATHJAX_RE.sub(KATEX_HEAD, text, count=1)
    return text.replace("</head>", KATEX_HEAD + "    </head>", 1)


def preserve_overview_anchors() -> None:
    """Keep links to the previous overview working without changing the new TOC."""
    path = OUT / "01-overview/01-deepseek-version-lineage-20260625.html"
    text = path.read_text(encoding="utf-8")
    anchors = {
        "how-deepseek-models-evolved": "how-a-token-moves-through-deepseek",
        "v1-and-the-training-budget": "what-fits-in-a-context-window",
        "v2-and-the-cost-of-remembering-a-prefix": "what-does-attention-keep",
        "v3-and-the-cost-of-moving-tokens": "which-weights-process-the-result",
        "r1-and-verifiable-feedback": "what-changed-during-training",
        "v31-terminus-and-v32": "which-positions-matter",
        "36-deepseek-v32--v32-exp": "which-positions-matter",
        "v4-and-heterogeneous-state": "which-positions-matter",
        "a-visual-branch": "where-does-the-time-go",
        "two-independent-ways-to-reduce-serving-work": "where-does-the-time-go",
        "related-notes": "where-does-the-time-go",
    }
    for old, new in anchors.items():
        if f'id="{old}"' in text:
            continue
        heading = re.search(rf'<h[12] id="{new}">', text)
        if not heading:
            raise ValueError(f"Missing overview anchor {new}")
        i = heading.end()
        text = text[:i] + f'<span id="{old}" aria-hidden="true"></span>' + text[i:]
    path.write_text(text, encoding="utf-8")


def write_redirect_index() -> None:
    # Keep the complete first chapter at the root for search engines and readers.
    guide = OUT / "00-introduction/02-guide.html"
    first = guide.read_text(encoding="utf-8")
    first = first.replace('src="../', 'src="').replace('href="../', 'href="')
    first = first.replace('src="figures/', 'src="00-introduction/figures/')
    (OUT / "index.html").write_text(first, encoding="utf-8")


def write_removed_page_redirects() -> None:
    """Keep the previous edition's chapter URLs working for readers with bookmarks."""
    redirects = json.loads((REPO / "scripts/legacy-urls.json").read_text(encoding="utf-8"))
    for old, new in redirects.items():
        dst = OUT / unquote(old)
        if not dst.resolve().is_relative_to(OUT.resolve()) or not (OUT / new).is_file():
            raise ValueError(f"Invalid chapter redirect {old} -> {new}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        target = site_href(new)
        dst.write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>DeepSeek Mechanism Atlas</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}"+location.search+location.hash)</script>
</head><body><a href="{target}">Continue to the English edition</a></body></html>
""", encoding="utf-8")


def patch_searchindex() -> None:
    path = OUT / "searchindex.json"
    if not path.is_file():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    data["doc_urls"] = [encode_book_rel(u.replace("/README.html", "/index.html")) for u in data["doc_urls"]]
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    js = OUT / "searchindex.js"
    if js.is_file():
        js.write_text(
            "Object.assign(window.search, " + json.dumps(data, ensure_ascii=False) + ");",
            encoding="utf-8",
        )


def main() -> None:
    if not OUT.is_dir():
        raise SystemExit(f"missing {OUT.relative_to(REPO)} — run mdbook build first")
    from svg.reader_figures import render
    from svg.isoflop import reader_views
    render(OUT)
    reader_views(OUT)
    n = 0
    for html in OUT.rglob("*.html"):
        if html.parent == OUT and html.name == "index.html":
            continue
        patch_html(html)
        n += 1
    preserve_overview_anchors()
    write_redirect_index()
    write_removed_page_redirects()
    patch_searchindex()
    print(f"OK fix_mdbook_paths: absolute URLs under {SITE_URL} ({n} chapter html files)")


if __name__ == "__main__":
    main()
