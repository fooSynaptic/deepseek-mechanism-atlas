#!/usr/bin/env python3
"""Generate CED / CSA2 inference-process SVGs for V4.1-Flash notes (CJK as hex entities)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "diagrams"
FIG_DIR = ROOT / "docs" / "versions" / "figures"


def e(s: str) -> str:
    return "".join(f"&#x{ord(c):X};" if ord(c) > 127 else c for c in s)


def write_svg(name: str, lines: list[str], *, extra_dirs: list[Path] | None = None) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / name
    text = "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8")
    shutil.copy2(path, FIG_DIR / name)
    for d in extra_dirs or []:
        d.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, d / name)
    subprocess.run(["xmllint", "--noout", str(path)], check=True)
    return path


def defs(extra_markers: list[tuple[str, str]] | None = None) -> list[str]:
    markers = [
        ("arrow-blue", "#3b82f6"),
        ("arrow-orange", "#ea580c"),
        ("arrow-violet", "#7c3aed"),
        ("arrow-slate", "#64748b"),
        ("arrow-teal", "#0d9488"),
    ]
    if extra_markers:
        markers.extend(extra_markers)
    L = [
        "<defs>",
        "  <style>",
        "    .title { font-size: 18px; font-weight: 700; fill: #1a1a2e; }",
        "    .subtitle { font-size: 11.5px; fill: #64748b; }",
        "    .badge-text { font-size: 11px; font-weight: 600; fill: #fff; }",
        "    .node-title { font-size: 12.5px; font-weight: 600; fill: #1e293b; }",
        "    .node-text { font-size: 11px; fill: #475569; }",
        "    .mono { font-family: Consolas,Menlo,monospace; font-size: 11px; fill: #334155; }",
        "    .section-title { font-size: 13px; font-weight: 700; fill: #1e293b; }",
        "    .arrow-label { font-size: 11px; font-weight: 600; }",
        "    .step-num { font-size: 11px; font-weight: 700; fill: #fff; }",
        "  </style>",
    ]
    for mid, color in markers:
        L.append(
            f'  <marker id="{mid}" viewBox="0 0 10 8" refX="9" refY="4"'
            ' markerWidth="8" markerHeight="6" orient="auto-start-reverse">'
        )
        L.append(f'    <path d="M0,0 L10,4 L0,8 Z" fill="{color}"/>')
        L.append("  </marker>")
    L.append("</defs>")
    return L


def card(
    L: list[str],
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    body: str,
    *,
    stroke: str,
    band: str,
    title_fill: str,
) -> None:
    L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{stroke}"/>')
    L.append(f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="8" fill="{band}"/>')
    L.append(f'<rect x="{x}" y="{y + 14}" width="{w}" height="8" fill="{band}"/>')
    cx = x + w / 2
    L.append(
        f'<text x="{cx}" y="{y + 16}" text-anchor="middle" class="node-title" fill="{title_fill}">{e(title)}</text>'
    )
    L.append(f'<text x="{cx}" y="{y + 42}" text-anchor="middle" class="node-text">{e(body)}</text>')


def step_badge(L: list[str], x: float, y: float, n: str, fill: str) -> None:
    L.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{fill}"/>')
    L.append(f'<text x="{x}" y="{y + 4}" text-anchor="middle" class="step-num">{n}</text>')


def gen_ced() -> Path:
    W, H = 1120, 780
    L: list[str] = []
    L.append('<?xml version="1.0" encoding="UTF-8"?>')
    L.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"'
        ' font-family="PingFang SC,Microsoft YaHei,Helvetica Neue,Arial,sans-serif">'
    )
    L.extend(defs())
    L.append('<rect width="100%" height="100%" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')

    L.append(f'<text x="36" y="32" class="title">{e("CED inference: half-depth prefill and full-depth decoding")}</text>')
    L.append(
        f'<text x="36" y="52" class="subtitle">'
        f'{e("The causal encoder spans layers 1–20. Decoder layers 21–40 project global KV from the final encoder state.")}</text>'
    )

    # Architecture spine (top)
    L.append('<rect x="28" y="68" width="1064" height="118" rx="10" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>')
    L.append(f'<text x="48" y="92" class="section-title">{e("One forward pass")}</text>')

    # Encoder block
    L.append('<rect x="48" y="106" width="420" height="60" rx="8" fill="#fff" stroke="#60a5fa"/>')
    L.append('<rect x="48" y="106" width="420" height="22" rx="8" fill="#dbeafe"/>')
    L.append('<rect x="48" y="120" width="420" height="8" fill="#dbeafe"/>')
    L.append(f'<text x="258" y="122" text-anchor="middle" class="node-title" fill="#1d4ed8">{e("Causal Encoder · L1–L20")}</text>')
    L.append(f'<text x="258" y="148" text-anchor="middle" class="node-text">{e("Attention and SWA produce H20")}</text>')

    L.append('<line x1="468" y1="136" x2="508" y2="136" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-violet)"/>')
    L.append(f'<text x="488" y="124" text-anchor="middle" class="arrow-label" fill="#7c3aed">{e("H₂₀")}</text>')

    # Projection
    L.append('<rect x="508" y="106" width="200" height="60" rx="8" fill="#fff" stroke="#c4b5fd"/>')
    L.append('<rect x="508" y="106" width="200" height="22" rx="8" fill="#ede9fe"/>')
    L.append('<rect x="508" y="120" width="200" height="8" fill="#ede9fe"/>')
    L.append(f'<text x="608" y="122" text-anchor="middle" class="node-title" fill="#6d28d9">{e("Per-layer projection")}</text>')
    L.append(f'<text x="608" y="148" text-anchor="middle" class="mono">{e("Cₗ = H₂₀ Wₗ")}</text>')

    L.append('<line x1="708" y1="136" x2="748" y2="136" stroke="#ea580c" stroke-width="2" marker-end="url(#arrow-orange)"/>')

    # Decoder block
    L.append('<rect x="748" y="106" width="320" height="60" rx="8" fill="#fff" stroke="#fb923c"/>')
    L.append('<rect x="748" y="106" width="320" height="22" rx="8" fill="#ffedd5"/>')
    L.append('<rect x="748" y="120" width="320" height="8" fill="#ffedd5"/>')
    L.append(f'<text x="908" y="122" text-anchor="middle" class="node-title" fill="#9a3412">{e("Decoder · L21–L40")}</text>')
    L.append(f'<text x="908" y="148" text-anchor="middle" class="node-text">{e("Read global KV, write local SWA")}</text>')

    # Prefill panel
    L.append('<rect x="28" y="204" width="520" height="500" rx="10" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>')
    L.append('<rect x="44" y="218" width="88" height="26" rx="13" fill="#2563eb"/>')
    L.append(f'<text x="88" y="236" text-anchor="middle" class="badge-text">Prefill</text>')
    L.append(f'<text x="146" y="236" class="section-title">{e("8B active · Prepare global KV with the encoder")}</text>')

    py = 262
    steps_prefill = [
        ("1", "Full prompt", "Long tool output or a cache miss"),
        ("2", "Encoder layers 1–20", "Global attention and local SWA KV"),
        ("3", "Project H20", "Build decoder main KV and indexer keys"),
        ("4", "Decoder SWA Bounded Replay", "Replay the last n_win tokens to recover local KV"),
        ("5", "Global KV ready", "Skip full decoder prefill"),
    ]
    for i, (num, title, body) in enumerate(steps_prefill):
        y = py + i * 78
        step_badge(L, 58, y + 28, num, "#2563eb")
        L.append(f'<rect x="78" y="{y}" width="448" height="64" rx="8" fill="#fff" stroke="#60a5fa"/>')
        L.append(f'<rect x="78" y="{y}" width="448" height="22" rx="8" fill="#dbeafe"/>')
        L.append(f'<rect x="78" y="{y + 14}" width="448" height="8" fill="#dbeafe"/>')
        L.append(
            f'<text x="302" y="{y + 16}" text-anchor="middle" class="node-title" fill="#1d4ed8">{e(title)}</text>'
        )
        L.append(f'<text x="302" y="{y + 44}" text-anchor="middle" class="node-text">{e(body)}</text>')
        if i < len(steps_prefill) - 1:
            L.append(
                f'<line x1="58" y1="{y + 64}" x2="58" y2="{y + 78}" stroke="#3b82f6"'
                ' stroke-width="1.6" marker-end="url(#arrow-blue)"/>'
            )

    # Decode panel
    L.append('<rect x="568" y="204" width="524" height="500" rx="10" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5"/>')
    L.append('<rect x="584" y="218" width="88" height="26" rx="13" fill="#ea580c"/>')
    L.append(f'<text x="628" y="236" text-anchor="middle" class="badge-text">Decode</text>')
    L.append(f'<text x="686" y="236" class="section-title">{e("16B active · Each token runs all 40 layers")}</text>')

    steps_decode = [
        ("1", "New token", "Read the cached prefix"),
        ("2", "Update layers 1–20", "Append encoder KV and SWA"),
        ("3", "Project the new H20", "Update the global decoder cache"),
        ("4", "Read at layers 21–40", "Read global KV and compute local Q and SWA"),
        ("5", "Logits and next token", "Twice the depth for a single new token"),
    ]
    for i, (num, title, body) in enumerate(steps_decode):
        y = py + i * 78
        step_badge(L, 598, y + 28, num, "#ea580c")
        L.append(f'<rect x="618" y="{y}" width="452" height="64" rx="8" fill="#fff" stroke="#fb923c"/>')
        L.append(f'<rect x="618" y="{y}" width="452" height="22" rx="8" fill="#ffedd5"/>')
        L.append(f'<rect x="618" y="{y + 14}" width="452" height="8" fill="#ffedd5"/>')
        L.append(
            f'<text x="844" y="{y + 16}" text-anchor="middle" class="node-title" fill="#9a3412">{e(title)}</text>'
        )
        L.append(f'<text x="844" y="{y + 44}" text-anchor="middle" class="node-text">{e(body)}</text>')
        if i < len(steps_decode) - 1:
            L.append(
                f'<line x1="598" y1="{y + 64}" x2="598" y2="{y + 78}" stroke="#ea580c"'
                ' stroke-width="1.6" marker-end="url(#arrow-orange)"/>'
            )

    # Bottom note strip
    L.append('<rect x="28" y="720" width="1064" height="42" rx="8" fill="#f5f3ff" stroke="#c4b5fd"/>')
    L.append(
        f'<text x="560" y="746" text-anchor="middle" class="node-text">'
        f'{e("For prompts much longer than the local window, prefill approaches half the layer work. Input-heavy agents benefit most.")}</text>'
    )

    L.append("</svg>")
    return write_svg("ced-inference-process.svg", L)


def gen_csa2() -> Path:
    W, H = 1236, 860
    L: list[str] = []
    L.append('<?xml version="1.0" encoding="UTF-8"?>')
    L.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"'
        ' font-family="PingFang SC,Microsoft YaHei,Helvetica Neue,Arial,sans-serif">'
    )
    L.extend(defs())
    L.append('<rect width="100%" height="100%" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')

    L.append(f'<text x="36" y="32" class="title">{e("CSA2 inference: three modes and a decoder candidate pool")}</text>')
    L.append(
        f'<text x="36" y="52" class="subtitle">'
        f'{e("Every layer computes main Q and SWA KV. The modes differ in the source of main KV, indexer keys and the selection.")}</text>'
    )

    # Shared core assembly
    L.append('<rect x="28" y="68" width="1124" height="100" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>')
    L.append(f'<text x="48" y="92" class="section-title">{e("Inputs to core attention in all three modes")}</text>')

    boxes = [
        (48, "main Q", "Local projection"),
        (268, "Selected main KV", "Top-k entries"),
        (508, "Local SWA KV", "Exact recent history"),
        (748, "Attention Out", "Q × (KV ∪ SWA)"),
        (968, "FFN / MoE", "Residual update"),
    ]
    for i, (x, title, body) in enumerate(boxes):
        L.append(f'<rect x="{x}" y="108" width="200" height="44" rx="8" fill="#fff" stroke="#4ade80"/>')
        L.append(f'<text x="{x + 100}" y="126" text-anchor="middle" class="mono">{e(title)}</text>')
        L.append(f'<text x="{x + 100}" y="142" text-anchor="middle" class="node-text">{e(body)}</text>')
        if i < len(boxes) - 1:
            nx = boxes[i + 1][0]
            L.append(
                f'<line x1="{x + 200}" y1="130" x2="{nx}" y2="130" stroke="#0d9488"'
                ' stroke-width="1.6" marker-end="url(#arrow-teal)"/>'
            )

    # Three mode columns
    modes = [
        {
            "x": 28,
            "badge": "Full",
            "fill": "#2563eb",
            "panel": "#eff6ff",
            "stroke": "#93c5fd",
            "card_stroke": "#60a5fa",
            "band": "#dbeafe",
            "title_fill": "#1d4ed8",
            "arrow": "arrow-blue",
            "subtitle": "Build global state",
            "steps": [
                ("Compute main KV", "Compress and cache"),
                ("Compute indexer Q", "Layer scoring query"),
                ("indexer K ← main KV", "Project main KV"),
                ("Score history", "New top-k"),
                ("Run core attention", "Q + Top-K KV + SWA"),
            ],
        },
        {
            "x": 412,
            "badge": "Reindex",
            "fill": "#7c3aed",
            "panel": "#f5f3ff",
            "stroke": "#c4b5fd",
            "card_stroke": "#a78bfa",
            "band": "#ede9fe",
            "title_fill": "#6d28d9",
            "arrow": "arrow-violet",
            "subtitle": "Reuse KV, rescore",
            "steps": [
                ("Last Full layer KV", "Reuse indexer keys too"),
                ("New indexer Q", "Layer-specific selection"),
                ("Rescore shared keys", "Decoder pool below"),
                ("New local top-k", "Shared main KV"),
                ("Run core attention", "Q + new top-k + SWA"),
            ],
        },
        {
            "x": 796,
            "badge": "Reuse",
            "fill": "#ea580c",
            "panel": "#fff7ed",
            "stroke": "#fdba74",
            "card_stroke": "#fb923c",
            "band": "#ffedd5",
            "title_fill": "#9a3412",
            "arrow": "arrow-orange",
            "subtitle": "Reuse KV and top-k",
            "steps": [
                ("Read shared KV", "From Full or Reindex"),
                ("Read prior top-k", "Skip the indexer"),
                ("Compute main Q", "Layer-specific query"),
                ("Write SWA KV", "Layer-specific window"),
                ("Run core attention", "About 11 decode kernels"),
            ],
        },
    ]

    for m in modes:
        x = m["x"]
        L.append(
            f'<rect x="{x}" y="188" width="356" height="360" rx="10" fill="{m["panel"]}"'
            f' stroke="{m["stroke"]}" stroke-width="1.5"/>'
        )
        L.append(f'<rect x="{x + 16}" y="202" width="84" height="26" rx="13" fill="{m["fill"]}"/>')
        L.append(
            f'<text x="{x + 58}" y="220" text-anchor="middle" class="badge-text">{m["badge"]}</text>'
        )
        L.append(f'<text x="{x + 112}" y="220" class="section-title">{e(m["subtitle"])}</text>')

        for i, (title, body) in enumerate(m["steps"]):
            y = 242 + i * 56
            L.append(
                f'<rect x="{x + 16}" y="{y}" width="324" height="48" rx="8" fill="#fff"'
                f' stroke="{m["card_stroke"]}"/>'
            )
            L.append(f'<rect x="{x + 16}" y="{y}" width="324" height="20" rx="8" fill="{m["band"]}"/>')
            L.append(f'<rect x="{x + 16}" y="{y + 12}" width="324" height="8" fill="{m["band"]}"/>')
            L.append(
                f'<text x="{x + 178}" y="{y + 14}" text-anchor="middle" class="node-title"'
                f' fill="{m["title_fill"]}">{e(title)}</text>'
            )
            L.append(
                f'<text x="{x + 178}" y="{y + 36}" text-anchor="middle" class="node-text">{e(body)}</text>'
            )
            if i < len(m["steps"]) - 1:
                L.append(
                    f'<line x1="{x + 178}" y1="{y + 48}" x2="{x + 178}" y2="{y + 56}"'
                    f' stroke="{m["fill"]}" stroke-width="1.4" marker-end="url(#{m["arrow"]})"/>'
                )

    # Hierarchical indexer bottom
    L.append('<rect x="28" y="566" width="1124" height="226" rx="10" fill="#ecfeff" stroke="#67e8f9" stroke-width="1.5"/>')
    L.append('<rect x="44" y="580" width="210" height="26" rx="13" fill="#0891b2"/>')
    L.append(f'<text x="149" y="598" text-anchor="middle" class="badge-text">Hierarchical Sparse Indexer</text>')
    L.append(f'<text x="268" y="598" class="section-title">{e("CED decoder: a bounded search for later layers")}</text>')

    hier = [
        (48, "1. First Full layer", "Score visible context\nKeep top 512"),
        (280, "2. Form blocks", "8 tokens per block\nTake the max score"),
        (512, "3. Candidate pool", "Top 2,048 blocks\nAbout 16,384 positions"),
        (744, "4. Later Reindex", "Rescore the pool\nKeep top 512"),
        (976, "5. Reuse", "Read prior top-k\nNo wider search"),
    ]
    for i, (x, title, body) in enumerate(hier):
        lines = body.split("\n")
        L.append(f'<rect x="{x}" y="622" width="212" height="100" rx="8" fill="#fff" stroke="#22d3ee"/>')
        L.append(f'<rect x="{x}" y="622" width="212" height="24" rx="8" fill="#cffafe"/>')
        L.append(f'<rect x="{x}" y="638" width="212" height="8" fill="#cffafe"/>')
        L.append(
            f'<text x="{x + 106}" y="640" text-anchor="middle" class="node-title" fill="#0e7490">{e(title)}</text>'
        )
        L.append(f'<text x="{x + 106}" y="678" text-anchor="middle" class="node-text">{e(lines[0])}</text>')
        if len(lines) > 1:
            L.append(f'<text x="{x + 106}" y="696" text-anchor="middle" class="node-text">{e(lines[1])}</text>')
        if i < len(hier) - 1:
            L.append(
                f'<line x1="{x + 212}" y1="672" x2="{x + 230}" y2="672" stroke="#0891b2"'
                ' stroke-width="1.6" marker-end="url(#arrow-teal)"/>'
            )

    L.append('<rect x="48" y="740" width="1084" height="36" rx="8" fill="#fff" stroke="#a5f3fc"/>')
    L.append(
        f'<text x="590" y="762" text-anchor="middle" class="node-text">'
        f'{e("A fixed pool limits later indexer work per query. With FP4 main KV, global storage falls to about 890 bytes per token.")}</text>'
    )

    L.append("</svg>")
    return write_svg("csa2-inference-process.svg", L)


def gen_kv_types_core_attention() -> Path:
    """How main KV / indexer / Top-K / SWA relate in one layer Core Attention."""
    W, H = 1160, 880
    V4_FIG = ROOT / "docs" / "figures" / "v4"
    L: list[str] = []
    L.append('<?xml version="1.0" encoding="UTF-8"?>')
    L.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"'
        ' font-family="PingFang SC,Microsoft YaHei,Helvetica Neue,Arial,sans-serif">'
    )
    L.extend(defs())
    L.append('<rect width="100%" height="100%" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')

    L.append(f'<text x="36" y="32" class="title">{e("Heterogeneous KV: attention inputs and block selection")}</text>')
    L.append(
        f'<text x="36" y="52" class="subtitle">'
        f'{e("One main query reads sparse global memory and an exact local window. V4.1 uses CSA2 for the global branch.")}</text>'
    )

    # --- Sequence axis ---
    L.append('<rect x="28" y="68" width="1104" height="118" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>')
    L.append(f'<text x="48" y="90" class="section-title">{e("Two views of the same token history")}</text>')

    ax_y, ax_h = 102, 36
    L.append(f'<rect x="48" y="{ax_y}" width="620" height="{ax_h}" rx="6" fill="#dbeafe" stroke="#60a5fa"/>')
    L.append(
        f'<text x="358" y="{ax_y + 22}" text-anchor="middle" class="node-text">'
        f'{e("Older tokens become main KV entries. V4 uses CSA 4:1 or HCA 128:1. V4.1 uses CSA2 and FP4.")}</text>'
    )
    L.append(f'<rect x="680" y="{ax_y}" width="300" height="{ax_h}" rx="6" fill="#ffedd5" stroke="#fb923c"/>')
    L.append(
        f'<text x="830" y="{ax_y + 22}" text-anchor="middle" class="node-text">'
        f'{e("Last n_win tokens: one exact SWA entry per token")}</text>'
    )
    L.append(f'<rect x="992" y="{ax_y}" width="120" height="{ax_h}" rx="6" fill="#e2e8f0" stroke="#94a3b8"/>')
    L.append(
        f'<text x="1052" y="{ax_y + 22}" text-anchor="middle" class="node-text">{e("Query token")}</text>'
    )
    L.append(
        f'<text x="580" y="168" text-anchor="middle" class="node-text">'
        f'{e("The tail holds an incomplete group until the compressor can write a full main KV entry.")}</text>'
    )

    # --- Core attention flow (tall enough for merge box) ---
    L.append('<rect x="28" y="198" width="1104" height="390" rx="10" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>')
    L.append(f'<text x="48" y="222" class="section-title">{e("One layer: two reads, one attention output")}</text>')

    # main Q source
    L.append('<rect x="480" y="238" width="200" height="48" rx="8" fill="#f5f3ff" stroke="#a78bfa"/>')
    L.append('<rect x="480" y="238" width="200" height="20" rx="8" fill="#ede9fe"/>')
    L.append('<rect x="480" y="250" width="200" height="8" fill="#ede9fe"/>')
    L.append(
        f'<text x="580" y="252" text-anchor="middle" class="node-title" fill="#6d28d9">{e("Layer state")}</text>'
    )
    L.append(f'<text x="580" y="274" text-anchor="middle" class="mono">{e("→ main Q")}</text>')
    L.append(
        '<line x1="580" y1="286" x2="580" y2="304" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-violet)"/>'
    )
    L.append(
        '<line x1="580" y1="304" x2="320" y2="304" stroke="#3b82f6" stroke-width="1.8"/>'
    )
    L.append(
        '<line x1="580" y1="304" x2="840" y2="304" stroke="#ea580c" stroke-width="1.8"/>'
    )
    L.append(
        '<line x1="320" y1="304" x2="320" y2="318" stroke="#3b82f6" stroke-width="1.8" marker-end="url(#arrow-blue)"/>'
    )
    L.append(
        '<line x1="840" y1="304" x2="840" y2="318" stroke="#ea580c" stroke-width="1.8" marker-end="url(#arrow-orange)"/>'
    )

    # Global branch panel
    L.append('<rect x="48" y="318" width="520" height="180" rx="10" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>')
    L.append(f'<text x="68" y="340" class="section-title" fill="#1d4ed8">{e("Global sparse branch")}</text>')

    card = [
        (68, 352, 220, 52, "main KV", "Compressed global KV", "#dbeafe", "#1d4ed8"),
        (308, 352, 220, 52, "indexer K", "From main KV in CSA2", "#dbeafe", "#1d4ed8"),
        (68, 414, 220, 52, "indexer Q", "Layer scoring query", "#dbeafe", "#1d4ed8"),
        (308, 414, 220, 52, "Top-k indices", "Select main entries", "#dbeafe", "#1d4ed8"),
    ]
    for x, y, w, h, title, body, band, tf in card:
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#60a5fa"/>')
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="8" fill="{band}"/>')
        L.append(f'<rect x="{x}" y="{y + 12}" width="{w}" height="8" fill="{band}"/>')
        L.append(f'<text x="{x + w / 2}" y="{y + 14}" text-anchor="middle" class="node-title" fill="{tf}">{e(title)}</text>')
        L.append(f'<text x="{x + w / 2}" y="{y + 38}" text-anchor="middle" class="node-text">{e(body)}</text>')

    L.append(
        '<line x1="288" y1="466" x2="288" y2="482" stroke="#3b82f6" stroke-width="1.4" marker-end="url(#arrow-blue)"/>'
    )
    L.append('<rect x="188" y="482" width="200" height="28" rx="8" fill="#2563eb"/>')
    L.append(
        f'<text x="288" y="500" text-anchor="middle" class="badge-text">{e("Main Q × selected KV")}</text>'
    )

    # SWA branch panel
    L.append('<rect x="592" y="318" width="520" height="180" rx="10" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5"/>')
    L.append(f'<text x="612" y="340" class="section-title" fill="#9a3412">{e("Local SWA branch")}</text>')

    L.append('<rect x="632" y="356" width="440" height="70" rx="8" fill="#fff" stroke="#fb923c"/>')
    L.append('<rect x="632" y="356" width="440" height="22" rx="8" fill="#ffedd5"/>')
    L.append('<rect x="632" y="370" width="440" height="8" fill="#ffedd5"/>')
    L.append(
        f'<text x="852" y="372" text-anchor="middle" class="node-title" fill="#9a3412">{e("SWA KV")}</text>'
    )
    L.append(
        f'<text x="852" y="396" text-anchor="middle" class="node-text">'
        f'{e("Exact per-token KV in a separate local pool")}</text>'
    )
    L.append(
        f'<text x="852" y="414" text-anchor="middle" class="node-text">'
        f'{e("No top-k selection or block compression")}</text>'
    )
    L.append('<rect x="692" y="440" width="320" height="28" rx="8" fill="#ea580c"/>')
    L.append(
        f'<text x="852" y="458" text-anchor="middle" class="badge-text">{e("Main Q × all local KV")}</text>'
    )

    # Merge (inside middle panel)
    L.append(
        '<line x1="288" y1="510" x2="580" y2="530" stroke="#64748b" stroke-width="2" marker-end="url(#arrow-slate)"/>'
    )
    L.append(
        '<line x1="852" y1="468" x2="580" y2="530" stroke="#64748b" stroke-width="2" marker-end="url(#arrow-slate)"/>'
    )
    L.append('<rect x="460" y="530" width="240" height="44" rx="10" fill="#ecfdf5" stroke="#34d399" stroke-width="2"/>')
    L.append(
        f'<text x="580" y="550" text-anchor="middle" class="node-title" fill="#047857">{e("Core attention output")}</text>'
    )
    L.append(
        f'<text x="580" y="566" text-anchor="middle" class="node-text">{e("Weighted sum of both branches")}</text>'
    )

    # --- Role cards ---
    L.append('<rect x="28" y="604" width="1104" height="118" rx="10" fill="#f8fafc" stroke="#e2e8f0"/>')
    L.append(f'<text x="48" y="628" class="section-title">{e("Roles and lifetimes")}</text>')

    roles = [
        (48, "main KV", "Global memory", "Compressed, FP4, HBM or SSD"),
        (248, "indexer K", "Scoring keys", "CSA2 projects main KV"),
        (448, "Top-K", "Sparse indices", "Which main entries to read"),
        (648, "SWA KV", "Local memory", "Exact, short-lived, rarely on SSD"),
        (848, "indexer Q", "Layer scoring query", "Full and Reindex only"),
    ]
    for x, title, line1, line2 in roles:
        L.append(f'<rect x="{x}" y="640" width="188" height="68" rx="8" fill="#fff" stroke="#cbd5e1"/>')
        L.append(f'<text x="{x + 94}" y="660" text-anchor="middle" class="mono">{e(title)}</text>')
        L.append(f'<text x="{x + 94}" y="678" text-anchor="middle" class="node-text">{e(line1)}</text>')
        L.append(f'<text x="{x + 94}" y="694" text-anchor="middle" class="node-text">{e(line2)}</text>')

    # Why SWA strip
    L.append('<rect x="28" y="738" width="1104" height="118" rx="10" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5"/>')
    L.append(f'<text x="48" y="762" class="section-title" fill="#9a3412">{e("Why keep a local window?")}</text>')
    L.append(
        f'<text x="48" y="786" class="node-text">'
        f'{e("1. Compression loses detail. Nearby tokens carry syntax, references and tool-call formatting.")}</text>'
    )
    L.append(
        f'<text x="48" y="806" class="node-text">'
        f'{e("2. Sparse global reads reduce work and memory. Exact local reads preserve recent detail.")}</text>'
    )
    L.append(
        f'<text x="48" y="826" class="node-text">'
        f'{e("3. Global KV can be shared and saved. V4.1 uses bounded replay to restore the short-lived window.")}</text>'
    )

    L.append("</svg>")
    return write_svg(
        "kv-types-core-attention.svg",
        L,
        extra_dirs=[V4_FIG],
    )


def main() -> None:
    p1 = gen_ced()
    p2 = gen_csa2()
    p3 = gen_kv_types_core_attention()
    print(p1)
    print(p2)
    print(p3)


if __name__ == "__main__":
    main()
