#!/usr/bin/env python3
"""Generate engram-01h-rf-change-impact.svg (Chinese labels)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent / "reference"))
from _paths import ENGRAM_DIAGRAMS  # noqa: E402

import xml.etree.ElementTree as ET
from pathlib import Path

OUT = ENGRAM_DIAGRAMS / "engram-01h-rf-change-impact.svg"
W, H = 920, 448

M, CW, GAP = 28, 420, 24
CL, CR = M, M + CW + GAP
CXL, CXR = CL + CW // 2, CR + CW // 2
PAD = 18


def main() -> None:
    s = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Noto Sans CJK SC, sans-serif">
  <defs>
    <style>
      .t{{font-size:15px;font-weight:700;fill:#0f172a;text-anchor:middle;font-family:"Noto Sans CJK SC",sans-serif}}
      .s{{font-size:9px;fill:#64748b;text-anchor:middle}}
      .rh{{font-size:10px;font-weight:700;fill:#334155;text-anchor:middle}}
      .tag{{font-size:8px;font-weight:600;text-anchor:middle}}
      .bl{{font-size:8.5px;fill:#334155;text-anchor:start}}
    </style>
  </defs>

  <text x="{W//2}" y="26" class="t">From one position to ten</text>
  <text x="{W//2}" y="44" class="s">Gated memory after step 6 · width 4, dilation 3, span 10</text>

  <rect x="{CL}" y="54" width="{CW}" height="22" rx="5" fill="#f1f5f9" stroke="#cbd5e1"/>
  <rect x="{CR}" y="54" width="{CW}" height="22" rx="5" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="{CXL}" y="69" class="tag" fill="#475569">Before step 7</text>
  <text x="{CXR}" y="69" class="tag" fill="#475569">After short convolution</text>
  <text x="{W//2}" y="69" class="tag" fill="#7c3aed">RF_seq: 1 -&gt; 10</text>

  <text x="{CXL}" y="96" class="rh">1. Representation</text>
  <rect x="{CL}" y="104" width="{CW}" height="76" rx="8" fill="#faf5ff" stroke="#d8b4fe"/>
  <rect x="{CR}" y="104" width="{CW}" height="76" rx="8" fill="#faf5ff" stroke="#d8b4fe"/>
  <text x="{CL+PAD}" y="124" class="bl">Only v~_t</text>
  <text x="{CL+PAD}" y="140" class="bl">Independent values</text>
  <text x="{CL+PAD}" y="156" class="bl">No mixing</text>
  <text x="{CL+PAD}" y="172" class="bl" fill="#b45309">Weak phrase prior</text>
  <text x="{CR+PAD}" y="124" class="bl">v~ at t, t−3, t−6, t−9</text>
  <text x="{CR+PAD}" y="140" class="bl">Local phrases</text>
  <text x="{CR+PAD}" y="156" class="bl">SiLU(Conv)</text>
  <text x="{CR+PAD}" y="172" class="bl" fill="#15803d">Attention handles distance</text>

  <text x="{CXL}" y="196" class="rh">2. Training</text>
  <rect x="{CL}" y="204" width="{CW}" height="56" rx="8" fill="#eff6ff" stroke="#bfdbfe"/>
  <rect x="{CR}" y="204" width="{CW}" height="56" rx="8" fill="#eff6ff" stroke="#bfdbfe"/>
  <text x="{CL+PAD}" y="224" class="bl">Gradient at t only</text>
  <text x="{CL+PAD}" y="240" class="bl">Separate paths</text>
  <text x="{CL+PAD}" y="256" class="bl">No learned mixing</text>
  <text x="{CR+PAD}" y="224" class="bl">Gradients at four taps</text>
  <text x="{CR+PAD}" y="240" class="bl">Learned W_conv</text>
  <text x="{CR+PAD}" y="256" class="bl">O(w) depthwise work</text>

  <text x="{CXL}" y="276" class="rh">3. Inference</text>
  <rect x="{CL}" y="284" width="{CW}" height="56" rx="8" fill="#ecfdf5" stroke="#86efac"/>
  <rect x="{CR}" y="284" width="{CW}" height="56" rx="8" fill="#ecfdf5" stroke="#86efac"/>
  <text x="{CL+PAD}" y="304" class="bl">No convolution</text>
  <text x="{CL+PAD}" y="320" class="bl">No value history</text>
  <text x="{CL+PAD}" y="336" class="bl" fill="#64748b">Skip step 7</text>
  <text x="{CR+PAD}" y="304" class="bl">O(1) lookup</text>
  <text x="{CR+PAD}" y="320" class="bl">Four taps, one lookup</text>
  <text x="{CR+PAD}" y="336" class="bl">Keep nine past values</text>

  <text x="{W//2}" y="360" class="rh">4. Unchanged</text>
  <rect x="{M}" y="368" width="{W-2*M}" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="{M+PAD}" y="388" class="bl">Input IDs determine O(1) lookup</text>
  <text x="{M+PAD}" y="404" class="bl">Step 6 gates first</text>
  <text x="480" y="388" class="bl">Attention and MoE handle global context</text>
  <text x="480" y="404" class="bl" fill="#15803d">A ten-position span uses four taps</text>
</svg>
'''
    OUT.write_text(s, encoding="utf-8")
    ET.parse(OUT)
    print("OK", OUT)


if __name__ == "__main__":
    main()
