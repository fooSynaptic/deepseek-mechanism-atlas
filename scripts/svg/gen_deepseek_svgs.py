#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate SVG diagrams for deepseek-ai docs."""
from __future__ import annotations

from pathlib import Path

import sys

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import DIAGRAMS, FIGURES, REPO  # noqa: E402

import html
import os
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = str(DIAGRAMS)


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def svg_header(w: int, h: int, prefix: str = "ds") -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<style><![CDATA[
  .t {{ font: 700 15px sans-serif; fill: #1a1a2e; text-anchor: middle; }}
  .st {{ font: 11px sans-serif; fill: #666; text-anchor: middle; }}
  .ph {{ font: 600 12px sans-serif; fill: #4a5a7a; }}
  .lb {{ font: 600 11px sans-serif; fill: #222; text-anchor: middle; }}
  .dt {{ font: 10px sans-serif; fill: #555; text-anchor: middle; }}
  .an {{ font: 9px sans-serif; fill: #2563eb; text-anchor: middle; }}
  .arr {{ stroke: #666; stroke-width: 1.5; fill: none; marker-end: url(#{prefix}a); }}
  .arr-d {{ stroke: #888; stroke-width: 1.2; fill: none; stroke-dasharray: 5 4; marker-end: url(#{prefix}ad); }}
  .arr-b {{ stroke: #4A90D9; stroke-width: 1.5; fill: none; marker-end: url(#{prefix}ab); }}
  .arr-g {{ stroke: #27AE60; stroke-width: 1.5; fill: none; marker-end: url(#{prefix}ag); }}
]]></style>
<defs>
  <marker id="{prefix}a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#666"/></marker>
  <marker id="{prefix}ad" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#888"/></marker>
  <marker id="{prefix}ab" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#4A90D9"/></marker>
  <marker id="{prefix}ag" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#27AE60"/></marker>
</defs>
'''


def box(x, y, w, h, fill="#f8f9fc", stroke="#c5cee0", rx=6):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    )


def phase(x, y, w, h, label, stroke="#b0bdd4"):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#eef1f8" '
        f'stroke="{stroke}" stroke-width="1.5" stroke-dasharray="6 3"/>'
        f'<text x="{x + 12}" y="{y + 18}" class="ph">{esc(label)}</text>'
    )


def txt(x, y, s, cls="lb"):
    return f'<text x="{x}" y="{y}" class="{cls}">{esc(s)}</text>'


def line(x1, y1, x2, y2, cls="arr"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>'


def node(cx, cy, w, h, title, lines, fill="#f8f9fc", stroke="#c5cee0"):
    """Centered box; title + detail lines with fixed vertical rhythm."""
    x, y = cx - w // 2, cy - h // 2
    s = box(x, y, w, h, fill, stroke)
    s += txt(cx, y + 18, title)
    for i, ln in enumerate(lines):
        s += txt(cx, y + 34 + i * 14, ln, "dt")
    return s, x, y, x + w, y + h


def node_auto(cx, cy, w, title, lines, fill="#f8f9fc", stroke="#c5cee0"):
    """Box height from line count (avoids overlapping dt rows)."""
    h = max(56, 36 + len(lines) * 14)
    return node(cx, cy, w, h, title, lines, fill, stroke)


def write(name: str, body: str, w: int, h: int, prefix: str = "ds", out_dir: str | None = None) -> None:
    content = svg_header(w, h, prefix) + body + "</svg>"
    base = out_dir or OUT
    p = os.path.join(base, name)
    os.makedirs(base, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    ET.parse(p)
    import sys

    sys.path.insert(0, OUT)
    from svg_validate import validate_svg  # noqa: E402

    layout_errs = validate_svg(Path(p))
    if layout_errs:
        raise SystemExit(f"FAIL {name}: {', '.join(layout_errs)}")
    print("OK", p)


from overview_figures import token_flow as gen_version_quick, map_of_costs as gen_version_lineage


from tokenizer_figures import gen_bbpe_process_example


def main() -> None:
  gen_version_quick()
  gen_version_lineage()
  gen_bbpe_process_example()
  from gen_opt_direction_ternary_svg import gen_opt_direction_ternary  # noqa: E402

  gen_opt_direction_ternary()
  from gen_v3_moe_vs_v2_svg import gen_v3_moe_vs_v2  # noqa: E402
  from gen_grpo_vs_ppo_svg import gen_grpo_vs_ppo  # noqa: E402
  from gen_mtp_speculative_svg import gen_mtp_speculative  # noqa: E402
  from gen_mla_mode_switch_svg import gen_mla_mode_switch  # noqa: E402
  from gen_v3_fp8_quant_svg import gen_v3_fp8_quant  # noqa: E402
  from gen_mla_forward_flow_svg import gen_mla_forward_flow  # noqa: E402
  from gen_v4_hetero_kv_svg import gen_v4_hetero_kv  # noqa: E402
  from gen_dspark_speculative_svg import gen_dspark_speculative  # noqa: E402

  gen_v3_moe_vs_v2()
  gen_grpo_vs_ppo()
  gen_mtp_speculative()
  gen_mla_mode_switch()
  gen_v3_fp8_quant()
  gen_mla_forward_flow()
  gen_v4_hetero_kv()
  gen_dspark_speculative()


if __name__ == "__main__":
  main()
