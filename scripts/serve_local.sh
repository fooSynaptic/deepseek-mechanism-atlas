#!/usr/bin/env bash
# Use the local root path. Publishing uses the Pages project prefix.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python3 "book/build_book.py"
python3 scripts/gen_mdbook_summary.py
mdbook build

echo ""
echo "Preview: http://127.0.0.1:3000/"
echo "Example SVG: http://127.0.0.1:3000/05-sparse-attention/figures/ess-dual-cache.svg"
echo "For a production build under /deepseek-mechanism-atlas/ run bash scripts/build_pages.sh"
echo ""

exec mdbook serve --hostname 127.0.0.1 --port 3000
