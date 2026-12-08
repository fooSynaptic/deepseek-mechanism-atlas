#!/usr/bin/env bash
# Doc series CI gate: SVG validation + book build smoke.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "==> scripts/svg/check_svgs.py"
python3 scripts/svg/check_svgs.py

echo "==> scripts/validate_backlinks.py"
python3 scripts/validate_backlinks.py

echo "==> scripts/validate_refs.py"
python3 scripts/validate_refs.py

echo "==> build_book.py"
python3 book/build_book.py

echo "==> spot-check: FP8 chapter in reading order chain"
grep -q "06-v3-fp8-dynamic-quantization" "book/SUMMARY.md"
if grep -q "## Chapter navigation" "book/02-architecture/06-v3-fp8-dynamic-quantization.md"; then
  echo "FAIL: chapter nav footer still present"
  exit 1
fi

echo "OK doc_series_gate"
