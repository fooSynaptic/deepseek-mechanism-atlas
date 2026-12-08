#!/usr/bin/env python3
"""DSpark confidence-scheduled verify flow (§6.2)."""
from __future__ import annotations

from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import DIAGRAMS, FIGURES, REPO  # noqa: E402

import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "reference"))
from gen_deepseek_svgs import (  # noqa: E402
    line,
    node_auto,
    phase,
    txt,
    write,
)

OUT = str(DIAGRAMS)
FIG_RL = str(FIGURES / "rl")
FIG_VERSIONS = str(REPO / "docs" / "versions" / "figures")

TARGET_FILL, TARGET_STROKE = "#eef4fc", "#4A90D9"
DRAFT_FILL, DRAFT_STROKE = "#f0faf0", "#27AE60"
SCHED_FILL, SCHED_STROKE = "#fff8ee", "#E67E22"


def gen_dspark_confidence_scheduler() -> None:
    w, h = 920, 588
    pf = "dcs"
    s = ""
    s += txt(460, 22, "DSpark · scheduling verification", "t")
    s += txt(
        460,
        40,
        "Combine calibrated acceptance estimates with measured throughput",
        "st",
    )

    p1_y, p1_h = 56, 124
    s += phase(24, p1_y, 872, p1_h, "1–2. Calibrate the confidence scores")

    cy1 = p1_y + 70
    s += node_auto(150, cy1, 148, "K proposals", ["semi-AR draft block"], DRAFT_FILL, DRAFT_STROKE)[0]
    s += line(224, cy1, 278, cy1, "arr-g")
    s += node_auto(360, cy1, 168, "Confidence", [
        "Conditional on",
        "prior accepts",
    ], DRAFT_FILL, DRAFT_STROKE)[0]
    s += line(444, cy1, 490, cy1, "arr-g")
    s += node_auto(580, cy1, 180, "Temperature", [
        "Fit on held-out data",
        "Match observed acceptance",
    ], DRAFT_FILL, DRAFT_STROKE)[0]
    s += txt(460, p1_y + p1_h - 14, "Estimate the chance of accepting each draft position", "an")

    p2_y = p1_y + p1_h + 14
    p2_h = 158
    s += phase(24, p2_y, 872, p2_h, "3. Adapt the prefix to hardware load")

    in_y = p2_y + 58
    s += node_auto(210, in_y, 168, "Active requests", ["Per request", "Prefix scores"], DRAFT_FILL, DRAFT_STROKE)[0]
    s += node_auto(710, in_y, 168, "Throughput", ["GPU batch vs", "By length"], TARGET_FILL, TARGET_STROKE)[0]

    sched_y = p2_y + 118
    sched_top = sched_y - 32
    s += line(210, in_y + 28, 210, sched_top, "arr-g")
    s += line(210, sched_top, 336, sched_top, "arr-g")
    s += line(710, in_y + 28, 710, sched_top, "arr-b")
    s += line(710, sched_top, 584, sched_top, "arr-b")
    s += node_auto(460, sched_y, 248, "Prefix scheduler", [
        "Score candidate lengths",
        "Maximize throughput",
    ], SCHED_FILL, SCHED_STROKE)[0]
    s += txt(
        460,
        p2_y + p2_h - 14,
        "Verify 4–6 tokens at low load, fewer when busy.",
        "an",
    )

    p3_y = p2_y + p2_h + 14
    p3_h = 108
    s += phase(24, p3_y, 872, p3_h, "Choose a length per request")

    cy3 = p3_y + 62
    s += line(460, p2_y + p2_h, 460, cy3 - 34, "arr")
    s += node_auto(290, cy3, 156, "Low load", ["verify 4-6 token"], DRAFT_FILL, DRAFT_STROKE)[0]
    s += node_auto(630, cy3, 156, "High load", ["Shorter blocks"], SCHED_FILL, SCHED_STROKE)[0]

    vcy = p3_y + p3_h + 56
    s += line(460, p3_y + p3_h, 460, vcy - 36, "arr-b")
    s += node_auto(460, vcy, 480, "Verify the chosen prefix", [
        "Skip low-confidence tails",
        "Faster decoding at fixed throughput",
    ], TARGET_FILL, TARGET_STROKE)[0]

    for out_dir in (OUT, FIG_RL, FIG_VERSIONS):
        write("dspark-confidence-scheduler.svg", s, w, h, pf, out_dir=out_dir)


if __name__ == "__main__":
    gen_dspark_confidence_scheduler()
