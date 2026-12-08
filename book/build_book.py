#!/usr/bin/env python3

"""Build the reading edition from the source wiki and its figures."""
from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BOOK = Path(__file__).resolve().parent
REPO_HOME_URL = "https://github.com/fooSynaptic/deepseek-mechanism-atlas"

CHAPTER_MAP: dict[str, str] = {
    "docs/wiki/batch-verification.md": "06-inference-systems/08-batch-verification.md",
    "docs/material/README.md": "09-appendix/material/README.md",
    "docs/material/meta/markdown-latex-katex.md": "09-appendix/material/meta/markdown-latex-katex.md",
    "docs/material/meta/svg-diagram-math.md": "09-appendix/material/meta/svg-diagram-math.md",
    "docs/material/meta/torch-training.md": "09-appendix/material/meta/torch-training.md",
    "docs/material/meta/deepseek-version-lines-crossrefs.md": "09-appendix/material/meta/deepseek-version-lines-crossrefs.md",
    "docs/material/papers/engram/diagrams/reference/README.md": "09-appendix/material/papers/engram/diagrams/reference/README.md",
    "docs/figures/ess/paper/screenshots/README.md": "06-inference-systems/figures/paper/screenshots/README.md",
    "docs/reports/deepseek-llm-v1-highlights.md": "04-model-generations/00-v1-reading-notes.md",

    "docs/README.md": "00-introduction/02-guide.md",
    "docs/reports/deepseek-v1-to-v3-lineage.md": "01-overview/04-deepseek-v1-to-v3-lineage.md",
    "docs/reports/deepseek-version-lineage-20260625.md": "01-overview/01-deepseek-version-lineage-20260625.md",
    "docs/reports/deepseek-algorithm-line.md": "01-overview/05-deepseek-algorithm-line.md",
    "docs/reports/deepseek-infra-line.md": "01-overview/06-deepseek-infra-line.md",
    "docs/reports/deepseek-moe-line.md": "01-overview/07-deepseek-moe-line.md",
    "docs/versions/README.md": "01-overview/02-versions-guide.md",
    "docs/reports/README.md": "01-overview/03-reports-guide.md",
    "docs/versions/v3.md": "02-architecture/01-v3.md",
    "docs/versions/mla-latent-attention.md": "02-architecture/02-mla-latent-attention.md",
    "docs/versions/deepseek-moe.md": "02-architecture/05-deepseek-moe.md",
    "docs/versions/aux-loss-free-moe-routing.md": "02-architecture/03-aux-loss-free-moe-routing.md",
    "docs/versions/moe-sequence-wise-balance-loss.md": "02-architecture/04-moe-sequence-wise-balance-loss.md",
    "docs/versions/v3-fp8-dynamic-quantization.md": "02-architecture/06-v3-fp8-dynamic-quantization.md",
    "docs/versions/rlvr.md": "03-post-training-and-r1/01-rlvr.md",
    "docs/versions/r1.md": "03-post-training-and-r1/02-r1.md",
    "docs/rl/README.md": "03-post-training-and-r1/03-rl-guide.md",
    "docs/rl/optimize.md": "03-post-training-and-r1/04-optimize.md",
    "docs/versions/v1.md": "04-model-generations/00-v1.md",
    "docs/versions/v1-technical-report.md": "04-model-generations/00-v1-technical-report.md",
    "docs/versions/v1-bbpe-tokenizer.md": "04-model-generations/00-v1-bbpe-tokenizer.md",
    "docs/versions/v2.md": "04-model-generations/00-v2.md",
    "docs/versions/v3-1.md": "04-model-generations/01-v3-1.md",
    "docs/versions/v3-2.md": "04-model-generations/02-v3-2.md",
    "docs/versions/v4.md": "04-model-generations/03-v4.md",
    "docs/versions/v4-1-flash.md": "04-model-generations/03b-v4-1-flash.md",
    "docs/versions/csa-hca-mixed-attention.md": "04-model-generations/05-csa-hca-mixed-attention.md",
    "docs/versions/hash-moe-fp4.md": "04-model-generations/06-hash-moe-fp4.md",
    "docs/versions/muon-optimizer.md": "04-model-generations/07-muon-optimizer.md",
    "docs/versions/mhc-manifold-hyper-connections.md": "04-model-generations/04-mhc-manifold-hyper-connections.md",
    "docs/versions/hyper-connections.md": "04-model-generations/04b-hyper-connections.md",
    "docs/dsa/README.md": "05-sparse-attention/01-dsa-guide.md",
    "docs/versions/dsa-sparse-attention.md": "05-sparse-attention/02-dsa-sparse-attention.md",
    "docs/dsa/dsa-logic.md": "05-sparse-attention/03-dsa-logic.md",
    "docs/dsa/lightning-indexer.md": "05-sparse-attention/04-lightning-indexer.md",
    "docs/versions/index-share.md": "05-sparse-attention/05-index-share.md",
    "docs/dsa/index-share-logic.md": "05-sparse-attention/06-index-share-logic.md",
    "docs/versions/ess-latent-cache-offload.md": "06-inference-systems/01-ess-latent-cache-offload.md",
    "docs/versions/ess-paper-highlights.md": "06-inference-systems/02-ess-paper-highlights.md",
    "docs/reports/spec-decode-draft-acceleration-20260604.md": "06-inference-systems/03-spec-decode-draft-acceleration-20260604.md",
    "docs/versions/dspark-speculative-decoding.md": "06-inference-systems/04-dspark-speculative-decoding.md",
    "docs/versions/v4-kv-layout.md": "06-inference-systems/05-v4-kv-layout.md",
    "docs/versions/v4-hisparse.md": "06-inference-systems/06-v4-hisparse.md",
    "docs/versions/v4-disk-prefix-cache.md": "06-inference-systems/07-v4-disk-prefix-cache.md",
    "docs/versions/ds-harness.md": "10-agent-runtime/01-ds-harness.md",
    "docs/engram/README.md": "07-engram/01-engram-guide.md",
    "docs/reports/raschka-technical-deepseek-v3-v32-highlights.md": "08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md",
    "docs/reports/raschka-technical-deepseek-v3-v32.md": "08-commentary/02-raschka-technical-deepseek-v3-v32.md",
    "docs/reports/zhihu-jiangzijun-dspark-highlights-20260627.md": "08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md",
    "docs/reports/deepseek-doc-series-audit-20260627.md": "09-appendix/02-deepseek-doc-series-audit-20260627.md",
    "docs/WIKI-INDEX.md": "09-appendix/01-wiki-index.md",
    "docs/material/papers/deepseek-r1/training-pipeline.md": "03-post-training-and-r1/05-training-pipeline.md",
    "docs/material/papers/engram/engram-series-overview.md": "07-engram/02-engram-series-overview.md",
    "docs/papers/thinking-with-visual-primitives-highlights.md": "09-appendix/03-thinking-with-visual-primitives-highlights.md",
}

ASSET_MAP: dict[str, str] = {
    "diagrams/deepseek-version-lineage.svg": "01-overview/figures/deepseek-version-lineage.svg",
    "diagrams/deepseek-version-quick.svg": "01-overview/figures/deepseek-version-quick.svg",
    "diagrams/opt-direction-ternary.svg": "01-overview/figures/opt-direction-ternary.svg",
    "diagrams/v1-v3-mla-evolution.svg": "01-overview/figures/v1-v3-mla-evolution.svg",
    "diagrams/v1-v3-capability-timeline.svg": "01-overview/figures/v1-v3-capability-timeline.svg",
    "docs/figures/mla/mla-forward-flow.svg": "02-architecture/figures/mla-forward-flow.svg",
    "diagrams/mla-forward-flow.svg": "02-architecture/figures/mla-forward-flow.svg",
    "docs/figures/v3/v3-moe-vs-v2.svg": "02-architecture/figures/v3-moe-vs-v2.svg",
    "diagrams/v3-moe-vs-v2.svg": "02-architecture/figures/v3-moe-vs-v2.svg",
    "docs/figures/rl/grpo-vs-ppo.svg": "03-post-training-and-r1/figures/grpo-vs-ppo.svg",
    "diagrams/grpo-vs-ppo.svg": "03-post-training-and-r1/figures/grpo-vs-ppo.svg",
    "docs/figures/rl/rlvr-posttrain-branch.svg": "03-post-training-and-r1/figures/rlvr-posttrain-branch.svg",
    "docs/figures/rl/dspark-draft-target-parallel.svg": "08-commentary/figures/dspark-draft-target-parallel.svg",
    "docs/versions/figures/aux-loss-free-bias-update.svg": "02-architecture/figures/aux-loss-free-bias-update.svg",
    "docs/versions/figures/moe-bal-loss-pipeline.svg": "02-architecture/figures/moe-bal-loss-pipeline.svg",
    "docs/versions/figures/csa-hca-evolution-chain.svg": "04-model-generations/figures/csa-hca-evolution-chain.svg",
    "docs/versions/figures/hash-moe-evolution-chain.svg": "04-model-generations/figures/hash-moe-evolution-chain.svg",
    "docs/versions/figures/gpu-sm-hierarchy.svg": "06-inference-systems/figures/gpu-sm-hierarchy.svg",
    "docs/versions/figures/h2d-pipeline-serial.svg": "06-inference-systems/figures/h2d-pipeline-serial.svg",
    "docs/figures/rl/dspark-speculative.svg": "06-inference-systems/figures/dspark-speculative.svg",
    "diagrams/dspark-speculative.svg": "06-inference-systems/figures/dspark-speculative.svg",
    "docs/versions/figures/dspark-speculative.svg": "06-inference-systems/figures/dspark-speculative.svg",
    "diagrams/dspark-semi-ar-draft.svg": "06-inference-systems/figures/dspark-semi-ar-draft.svg",
    "docs/versions/figures/dspark-semi-ar-draft.svg": "06-inference-systems/figures/dspark-semi-ar-draft.svg",
    "diagrams/dspark-confidence-scheduler.svg": "06-inference-systems/figures/dspark-confidence-scheduler.svg",
    "docs/versions/figures/dspark-confidence-scheduler.svg": "06-inference-systems/figures/dspark-confidence-scheduler.svg",
    "diagrams/dsh-architecture.svg": "10-agent-runtime/figures/dsh-architecture.svg",
    "docs/versions/figures/dsh-architecture.svg": "10-agent-runtime/figures/dsh-architecture.svg",
    "diagrams/dsh-agent-model-boost.svg": "10-agent-runtime/figures/dsh-agent-model-boost.svg",
    "docs/versions/figures/dsh-agent-model-boost.svg": "10-agent-runtime/figures/dsh-agent-model-boost.svg",
    "diagrams/ced-inference-process.svg": "04-model-generations/figures/ced-inference-process.svg",
    "docs/versions/figures/ced-inference-process.svg": "04-model-generations/figures/ced-inference-process.svg",
    "diagrams/csa-vs-csa2.svg": "04-model-generations/figures/csa-vs-csa2.svg",
    "docs/versions/figures/csa-vs-csa2.svg": "04-model-generations/figures/csa-vs-csa2.svg",
    "diagrams/csa2-inference-process.svg": "04-model-generations/figures/csa2-inference-process.svg",
    "docs/versions/figures/csa2-inference-process.svg": "04-model-generations/figures/csa2-inference-process.svg",
    "diagrams/kv-types-core-attention.svg": "04-model-generations/figures/kv-types-core-attention.svg",
    "docs/versions/figures/kv-types-core-attention.svg": "04-model-generations/figures/kv-types-core-attention.svg",
    "docs/figures/v4/kv-types-core-attention.svg": "04-model-generations/figures/kv-types-core-attention.svg",
    "docs/figures/v3/mtp-speculative.svg": "06-inference-systems/figures/mtp-speculative.svg",
    "diagrams/mtp-speculative.svg": "06-inference-systems/figures/mtp-speculative.svg",
    "docs/versions/figures/mtp-speculative.svg": "06-inference-systems/figures/mtp-speculative.svg",
    "diagrams/mtp-fusion-scheme.svg": "06-inference-systems/figures/mtp-fusion-scheme.svg",
    "diagrams/mtp-draft-chain-depth.svg": "06-inference-systems/figures/mtp-draft-chain-depth.svg",
    "docs/versions/figures/mtp-fusion-scheme.svg": "06-inference-systems/figures/mtp-fusion-scheme.svg",
    "docs/versions/figures/mtp-draft-chain-depth.svg": "06-inference-systems/figures/mtp-draft-chain-depth.svg",
    "docs/figures/v3/mla-mode-switch.svg": "02-architecture/figures/v3/mla-mode-switch.svg",
    "diagrams/mla-mode-switch.svg": "02-architecture/figures/v3/mla-mode-switch.svg",
    "docs/figures/v3/v3-fp8-dynamic-quant.svg": "02-architecture/figures/v3/v3-fp8-dynamic-quant.svg",
    "diagrams/v3-fp8-dynamic-quant.svg": "02-architecture/figures/v3/v3-fp8-dynamic-quant.svg",
    "docs/figures/v4/v4-hetero-kv.svg": "01-overview/figures/v4/v4-hetero-kv.svg",
    "diagrams/v4-hetero-kv.svg": "04-model-generations/figures/v4/v4-hetero-kv.svg",
    "docs/figures/v4/hash-moe-routing.svg": "04-model-generations/figures/v4/hash-moe-routing.svg",
    "diagrams/hash-moe-routing.svg": "04-model-generations/figures/v4/hash-moe-routing.svg",
    "docs/figures/v4/muon-optimizer.svg": "04-model-generations/figures/v4/muon-optimizer.svg",
    "diagrams/muon-optimizer.svg": "04-model-generations/figures/v4/muon-optimizer.svg",
    "docs/figures/mhc/mhc-doubly-stochastic-matrix.svg": "04-model-generations/figures/mhc/mhc-doubly-stochastic-matrix.svg",
    "diagrams/mhc-doubly-stochastic-matrix.svg": "04-model-generations/figures/mhc/mhc-doubly-stochastic-matrix.svg",
    "docs/figures/mhc/hyper-connections.svg": "04-model-generations/figures/mhc/hyper-connections.svg",
    "diagrams/hyper-connections.svg": "04-model-generations/figures/mhc/hyper-connections.svg",
    "docs/figures/mla/mla-forward-flow.png": "02-architecture/figures/mla-forward-flow.png",
    "docs/dsa/diagrams/dsa-pipeline.svg": "05-sparse-attention/figures/dsa-pipeline.svg",
    "docs/dsa/diagrams/dsa-three-stage.svg": "05-sparse-attention/figures/dsa-three-stage.svg",
    "docs/dsa/diagrams/ess-kv-lineage-tree.svg": "05-sparse-attention/figures/ess-kv-lineage-tree.svg",
    "docs/dsa/diagrams/lightning-indexer-forward.svg": "05-sparse-attention/figures/lightning-indexer-forward.svg",
    "docs/dsa/diagrams/lightning-indexer-t-s-direction.svg": "05-sparse-attention/figures/lightning-indexer-t-s-direction.svg",
    "docs/dsa/diagrams/index-share-fffs.svg": "05-sparse-attention/figures/index-share-fffs.svg",
    "docs/dsa/diagrams/ess-dual-cache.svg": "05-sparse-attention/figures/ess-dual-cache.svg",
    "docs/figures/ess/v3-mla-latent-kv-offload.svg": "01-overview/figures/v3-mla-latent-kv-offload.svg",
    "docs/dsa/diagrams/v3-mla-latent-kv-offload.svg": "01-overview/figures/v3-mla-latent-kv-offload.svg",
    "docs/figures/papers/thinking-with-visual-primitives/fig-1-token-efficiency.png": "09-appendix/figures/visual-primitives/fig-1-token-efficiency.png",
    "docs/figures/papers/thinking-with-visual-primitives/fig-2-architecture-pipeline.png": "09-appendix/figures/visual-primitives/fig-2-architecture-pipeline.png",
    "docs/figures/papers/thinking-with-visual-primitives/fig-3-cold-start-counting.png": "09-appendix/figures/visual-primitives/fig-3-cold-start-counting.png",
    "docs/figures/papers/thinking-with-visual-primitives/table-1-benchmark.png": "09-appendix/figures/visual-primitives/table-1-benchmark.png",
    "docs/papers/Thinking_with_Visual_Primitives.pdf": "09-appendix/papers/Thinking_with_Visual_Primitives.pdf",
}

ASSET_MULTI_DEST: dict[str, list[str]] = {
    "docs/dsa/diagrams/ess-dual-cache.svg": [
        "05-sparse-attention/figures/ess-dual-cache.svg",
        "06-inference-systems/figures/ess-dual-cache.svg",
    ],
    "docs/figures/v4/v4-hetero-kv.svg": [
        "01-overview/figures/v4/v4-hetero-kv.svg",
        "04-model-generations/figures/v4/v4-hetero-kv.svg",
    ],
    "docs/figures/ess/v3-mla-latent-kv-offload.svg": [
        "01-overview/figures/v3-mla-latent-kv-offload.svg",
        "06-inference-systems/figures/v3-mla-latent-kv-offload.svg",
    ],
    "docs/figures/v4/hash-moe-routing.svg": [
        "04-model-generations/figures/v4/hash-moe-routing.svg",
        "02-architecture/figures/v4/hash-moe-routing.svg",
    ],
    "docs/versions/figures/gpu-sm-hierarchy.svg": [
        "06-inference-systems/figures/gpu-sm-hierarchy.svg",
        "01-overview/figures/gpu-sm-hierarchy.svg",
    ],
    "docs/versions/figures/h2d-pipeline-serial.svg": [
        "06-inference-systems/figures/h2d-pipeline-serial.svg",
        "01-overview/figures/h2d-pipeline-serial.svg",
    ],
}
for _fig in Path(REPO / "docs/figures/v1/scaling-law").glob("*.png"):
    ASSET_MAP[f"docs/figures/v1/scaling-law/{_fig.name}"] = (
        f"04-model-generations/figures/v1/scaling-law/{_fig.name}"
    )
for _fig in Path(REPO / "docs/figures/v1/bbpe").glob("*.svg"):
    ASSET_MAP[f"docs/figures/v1/bbpe/{_fig.name}"] = (
        f"04-model-generations/figures/v1/bbpe/{_fig.name}"
    )
for _fig in Path(REPO / "docs/figures/v2").glob("*"):
    ASSET_MAP[f"docs/figures/v2/{_fig.name}"] = (
        f"02-architecture/figures/v2/{_fig.name}"
    )

QA_DESTINATIONS: dict[str, list[str]] = {
    "docs/versions/qa/v1-scaling-law-c-vs-md.md": [
        "01-overview/qa/v1-scaling-law-c-vs-md.md",
        "04-model-generations/qa/v1-scaling-law-c-vs-md.md",
    ],
    "docs/versions/qa/moe-fine-grained-segmentation.md": [
        "02-architecture/qa/moe-fine-grained-segmentation.md",
    ],
    "docs/versions/qa/moe-centroid-vs-gate-weight.md": [
        "02-architecture/qa/moe-centroid-vs-gate-weight.md",
    ],
    "docs/versions/qa/moe-expert-parallel-ep.md": [
        "02-architecture/qa/moe-expert-parallel-ep.md",
        "04-model-generations/qa/moe-expert-parallel-ep.md",
    ],
    "docs/versions/qa/hash-moe-shallow-vs-deep.md": [
        "02-architecture/qa/hash-moe-shallow-vs-deep.md",
        "04-model-generations/qa/hash-moe-shallow-vs-deep.md",
    ],
    "docs/versions/qa/v4-swa-sliding-window.md": [
        "04-model-generations/qa/v4-swa-sliding-window.md",
        "06-inference-systems/qa/v4-swa-sliding-window.md",
    ],
    "docs/versions/qa/v4-indexer-kv.md": [
        "04-model-generations/qa/v4-indexer-kv.md",
        "05-sparse-attention/qa/v4-indexer-kv.md",
    ],
    "docs/versions/qa/v4-tail-buffer.md": [
        "04-model-generations/qa/v4-tail-buffer.md",
        "06-inference-systems/qa/v4-tail-buffer.md",
    ],
    "docs/versions/qa/v4-kv-dual-pool-alignment.md": [
        "06-inference-systems/qa/v4-kv-dual-pool-alignment.md",
        "04-model-generations/qa/v4-kv-dual-pool-alignment.md",
    ],
    "docs/versions/qa/mhc-birkhoff-polytope.md": [
        "04-model-generations/qa/mhc-birkhoff-polytope.md",
    ],
    "docs/versions/qa/fp8-partial-sum-drift.md": [
        "02-architecture/qa/fp8-partial-sum-drift.md",
    ],
    "docs/versions/qa/fp8-mma-term.md": [
        "02-architecture/qa/fp8-mma-term.md",
    ],
    "docs/versions/qa/h2d-d2h-pcie-transfer.md": [
        "06-inference-systems/qa/h2d-d2h-pcie-transfer.md",
        "01-overview/qa/h2d-d2h-pcie-transfer.md",
    ],
    "docs/versions/qa/spec-decode-rejection-sampling.md": [
        "06-inference-systems/qa/spec-decode-rejection-sampling.md",
    ],
    "docs/versions/qa/spec-decode-compute-vs-memory-bound.md": [
        "06-inference-systems/qa/spec-decode-compute-vs-memory-bound.md",
    ],
    "docs/versions/qa/gpu-sm-term.md": [
        "06-inference-systems/qa/gpu-sm-term.md",
    ],
    "docs/versions/qa/mtp-fusion-scheme.md": [
        "06-inference-systems/qa/mtp-fusion-scheme.md",
    ],
    "docs/versions/qa/README.md": [
        "01-overview/qa/README.md",
        "02-architecture/qa/README.md",
    ],
}
QA_MAP: dict[str, str] = {
    src: dests[0] for src, dests in QA_DESTINATIONS.items()
}

for name in [
    "table-1.png",
    "fig-1.png",
    "fig-2.png",
    "fig-3.png",
    "fig-4.png",
    "fig-5.png",
    "fig-6.png",
    "fig-7.png",
    "fig-8.png",
    "fig-9.png",
    "table-2.png",
]:
    ASSET_MAP[f"docs/figures/ess/paper/{name}"] = f"06-inference-systems/figures/paper/{name}"

ASSET_MAP["docs/figures/ess/paper/screenshots"] = (
    "06-inference-systems/figures/paper/screenshots"
)

BOOK_PATH_TO_REPO = {v: k for k, v in CHAPTER_MAP.items()}
BOOK_PATH_TO_REPO.update({v: k for k, v in ASSET_MAP.items()})
for _src, _dests in QA_DESTINATIONS.items():
    for _d in _dests:
        BOOK_PATH_TO_REPO[_d] = _src

LINK_REDIRECTS: dict[str, tuple[str, str]] = {
    "docs/versions/mhc-doubly-stochastic-manifold.md": (
        "docs/versions/mhc-manifold-hyper-connections.md",
        "",
    ),
    "docs/reports/deepseek-llm-v1-highlights.md": (
        "docs/versions/v1.md",
        "",
    ),

}

READING_ORDER: list[str] = [
    "00-introduction/02-guide.md",
    "01-overview/01-deepseek-version-lineage-20260625.md",
    "01-overview/05-deepseek-algorithm-line.md",
    "01-overview/06-deepseek-infra-line.md",
    "01-overview/07-deepseek-moe-line.md",
    "01-overview/04-deepseek-v1-to-v3-lineage.md",
    "01-overview/02-versions-guide.md",
    "01-overview/03-reports-guide.md",
    "02-architecture/01-v3.md",
    "02-architecture/02-mla-latent-attention.md",
    "02-architecture/05-deepseek-moe.md",
    "02-architecture/03-aux-loss-free-moe-routing.md",
    "02-architecture/04-moe-sequence-wise-balance-loss.md",
    "02-architecture/06-v3-fp8-dynamic-quantization.md",
    "03-post-training-and-r1/01-rlvr.md",
    "03-post-training-and-r1/02-r1.md",
    "03-post-training-and-r1/03-rl-guide.md",
    "03-post-training-and-r1/04-optimize.md",
    "03-post-training-and-r1/05-training-pipeline.md",
    "04-model-generations/00-v1.md",
    "04-model-generations/00-v1-bbpe-tokenizer.md",
    "04-model-generations/00-v2.md",
    "04-model-generations/01-v3-1.md",
    "04-model-generations/02-v3-2.md",
    "04-model-generations/03-v4.md",
    "04-model-generations/03b-v4-1-flash.md",
    "04-model-generations/05-csa-hca-mixed-attention.md",
    "04-model-generations/04b-hyper-connections.md",
    "04-model-generations/04-mhc-manifold-hyper-connections.md",
    "04-model-generations/06-hash-moe-fp4.md",
    "04-model-generations/07-muon-optimizer.md",
    "04-model-generations/00-v1-reading-notes.md",
    "04-model-generations/00-v1-technical-report.md",
    "05-sparse-attention/01-dsa-guide.md",
    "05-sparse-attention/02-dsa-sparse-attention.md",
    "05-sparse-attention/03-dsa-logic.md",
    "05-sparse-attention/04-lightning-indexer.md",
    "05-sparse-attention/05-index-share.md",
    "05-sparse-attention/06-index-share-logic.md",
    "06-inference-systems/01-ess-latent-cache-offload.md",
    "06-inference-systems/02-ess-paper-highlights.md",
    "06-inference-systems/03-spec-decode-draft-acceleration-20260604.md",
    "06-inference-systems/04-dspark-speculative-decoding.md",
    "06-inference-systems/05-v4-kv-layout.md",
    "06-inference-systems/06-v4-hisparse.md",
    "06-inference-systems/07-v4-disk-prefix-cache.md",
    "06-inference-systems/08-batch-verification.md",
    "06-inference-systems/figures/paper/screenshots/README.md",
    "07-engram/01-engram-guide.md",
    "07-engram/02-engram-series-overview.md",
    "08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md",
    "08-commentary/02-raschka-technical-deepseek-v3-v32.md",
    "08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md",
    "09-appendix/03-thinking-with-visual-primitives-highlights.md",
    "09-appendix/01-wiki-index.md",
    "09-appendix/02-deepseek-doc-series-audit-20260627.md",
    "09-appendix/material/README.md",
    "09-appendix/material/meta/markdown-latex-katex.md",
    "09-appendix/material/meta/svg-diagram-math.md",
    "09-appendix/material/meta/torch-training.md",
    "09-appendix/material/meta/deepseek-version-lines-crossrefs.md",
    "09-appendix/material/papers/engram/diagrams/reference/README.md",
    "10-agent-runtime/01-ds-harness.md",
]

MATERIAL_PREFIX = "docs/material/"

ENGRAM_EXTRA: dict[str, str] = {
    "docs/engram/Engram_paper.pdf": "07-engram/Engram_paper.pdf",
    "docs/engram/drawio/Engram.drawio": "07-engram/drawio/Engram.drawio",
    "docs/engram/LICENSE": "07-engram/LICENSE",
    "docs/engram/engram_demo_v1.py": "07-engram/engram_demo_v1.py",
}
for _ef in Path(REPO / "docs/engram/figures").glob("*"):
    if _ef.is_file():
        ENGRAM_EXTRA[f"docs/engram/figures/{_ef.name}"] = f"07-engram/figures/{_ef.name}"

NAV_FOOTER_RE = re.compile(r"\n---\n\n## Chapter navigation\n.*\Z", re.DOTALL)

BOOK_OMIT_RE = re.compile(r"<!-- book:omit -->[\s\S]*?<!-- /book:omit -->\n?", re.MULTILINE)
HEADER_BREADCRUMB_RE = re.compile(r"^# [^\n]+\n\n((?:> [^\n]*\n)+)", re.MULTILINE)

LINK_RE = re.compile(r"(\[[^\]]*\]\()([^)]+)(\))")
IMG_SRC_RE = re.compile(r'(<img[^>]+src=")([^"]+)(")', re.I)


def material_book_path(repo_rel: str) -> str | None:
    if repo_rel.startswith(MATERIAL_PREFIX):
        return "09-appendix/material/" + repo_rel[len(MATERIAL_PREFIX) :]
    return None


def resolve_repo_path(from_repo_rel: str, href: str) -> str | None:

    href = href.split("#")[0].strip()
    if not href or href.startswith(("http://", "https://", "mailto:")):
        return None

    dir_map = {
        "dsa": "docs/dsa/README.md",
        "docs/dsa/": "docs/dsa/README.md",
        "./dsa": "docs/dsa/README.md",
        "./docs/dsa/": "docs/dsa/README.md",
        "Engram": "docs/engram/README.md",
        "docs/engram/": "docs/engram/README.md",
        "./Engram": "docs/engram/README.md",
        "./docs/engram/": "docs/engram/README.md",
    }
    if href in dir_map:
        return dir_map[href]

    bases = [(REPO / from_repo_rel).parent]

    _p = (REPO / from_repo_rel).parent.resolve()
    _root = REPO.resolve()
    while True:
        if _p not in bases:
            bases.append(_p)
        if _p == _root:
            break
        _p = _p.parent
    if href.startswith(("./docs/", "./docs/dsa/", "./docs/rl/", "./diagrams/", "./docs/engram/")):
        bases.append(REPO)
    if href.startswith(("docs/", "docs/dsa/", "docs/rl/", "diagrams/", "docs/engram/")):
        bases.append(REPO)
    if href.startswith(("./docs/material/", "docs/material/")):
        bases.append(REPO)

    seen: set[Path] = set()
    for base in bases:
        for raw in (href, href.removeprefix("./")):
            candidate = (base / raw).resolve()
            if candidate in seen:
                continue
            seen.add(candidate)
            try:
                rel = candidate.relative_to(REPO.resolve())
            except ValueError:
                continue
            rel_s = str(rel).replace("\\", "/")
            if candidate.is_file():
                return rel_s
            if candidate.is_dir():
                key = rel_s.rstrip("/")
                if key in ASSET_MAP:
                    return key
                if (candidate / "README.md").is_file():
                    return str((rel / "README.md").as_posix()).replace("\\", "/")
    return None


def resolve_local_path(from_repo_rel: str, href: str) -> Path | None:

    href_path = href.split("#")[0].strip()
    if not href_path or href_path.startswith(("http://", "https://", "mailto:")):
        return None

    bases = [
        (REPO / from_repo_rel).parent,
        REPO,
        REPO.parent,
        REPO.parent.parent,
    ]
    seen: set[Path] = set()
    for base in bases:
        for raw in (href_path, href_path.removeprefix("./")):
            cand = (base / raw).resolve()
            if cand in seen:
                continue
            seen.add(cand)
            if cand.is_file():
                return cand
            if cand.is_dir() and (cand / "README.md").is_file():
                return cand / "README.md"
    return None


def book_rel_to_target(from_book: Path, target: Path, anchor: str = "") -> str:
    rel = os.path.relpath(target, from_book.parent).replace("\\", "/")
    return f"{rel}{anchor}"


def book_rel_link(from_book: Path, target_book_rel: str, anchor: str = "") -> str:
    rel = os.path.relpath(BOOK / target_book_rel, from_book.parent).replace("\\", "/")
    return f"{rel}{anchor}"


def qa_book_target(from_book_rel: str, qa_repo_path: str) -> str | None:

    dests = QA_DESTINATIONS.get(qa_repo_path)
    if not dests:
        return None
    from_vol = Path(from_book_rel).parts[0] if Path(from_book_rel).parts else ""
    for d in dests:
        if d.startswith(from_vol + "/"):
            return d
    return dests[0]


def material_relative_book_link(
    from_book: Path, from_repo_rel: str, href: str, anchor: str = ""
) -> str | None:

    if not from_repo_rel.startswith(MATERIAL_PREFIX):
        return None
    if not href.startswith("./"):
        return None
    mirror = material_book_path(from_repo_rel)
    if not mirror:
        return None
    base = (BOOK / mirror).parent
    target = (base / href.removeprefix("./")).resolve()
    if target.is_file() or (target.is_dir() and (target / "README.md").is_file()):
        return book_rel_to_target(from_book, target, anchor)
    if target.is_dir():
        return book_rel_to_target(from_book, target, anchor)
    return None


def book_self_link(from_book: Path, href: str, anchor: str = "") -> str | None:
    marker = "book/"
    if "://" in href or marker not in href:
        return None
    sub = href.split(marker, 1)[1]
    return book_rel_link(from_book, sub, anchor)


def rewrite_content(text: str, from_repo_rel: str, from_book_rel: str) -> str:
    from_book = BOOK / from_book_rel

    def repl_link(m: re.Match[str]) -> str:
        prefix, href, suffix = m.group(1), m.group(2), m.group(3)
        anchor = ""
        if "#" in href:
            href, anchor = href.split("#", 1)
            anchor = "#" + anchor
        else:
            anchor = ""
        repo_path = resolve_repo_path(from_repo_rel, href)
        if repo_path == "README.md":
            return prefix + REPO_HOME_URL + anchor + suffix
        self_href = book_self_link(from_book, href, anchor)
        if self_href:
            return prefix + self_href + suffix
        rel_ext = material_relative_book_link(from_book, from_repo_rel, href, anchor)
        if rel_ext:
            return prefix + rel_ext + suffix
        if repo_path in LINK_REDIRECTS:
            target_repo, default_anchor = LINK_REDIRECTS[repo_path]
            if not anchor:
                anchor = default_anchor
            if target_repo in CHAPTER_MAP:
                return prefix + book_rel_link(from_book, CHAPTER_MAP[target_repo], anchor) + suffix
        if repo_path and repo_path in CHAPTER_MAP:
            return prefix + book_rel_link(from_book, CHAPTER_MAP[repo_path], anchor) + suffix
        if repo_path and repo_path in ASSET_MAP:
            return prefix + book_rel_link(from_book, ASSET_MAP[repo_path], anchor) + suffix
        if repo_path and repo_path in QA_DESTINATIONS:
            target = qa_book_target(from_book_rel, repo_path)
            if target:
                return prefix + book_rel_link(from_book, target, anchor) + suffix
        if repo_path:
            ext = material_book_path(repo_path)
            if ext:
                return prefix + book_rel_link(from_book, ext, anchor) + suffix
        local = resolve_local_path(from_repo_rel, href)
        if local and local.is_file():
            try:
                repo_rel = str(local.relative_to(REPO.resolve())).replace("\\", "/")
                if repo_rel in ENGRAM_EXTRA:
                    return prefix + book_rel_link(from_book, ENGRAM_EXTRA[repo_rel], anchor) + suffix
                if repo_rel in CHAPTER_MAP:
                    return prefix + book_rel_link(from_book, CHAPTER_MAP[repo_rel], anchor) + suffix
            except ValueError:
                pass
            return prefix + book_rel_to_target(from_book, local, anchor) + suffix
        return m.group(0)

    def repl_img(m: re.Match[str]) -> str:
        prefix, src, suffix = m.group(1), m.group(2), m.group(3)
        anchor = ""
        if "#" in src:
            src, anchor = src.split("#", 1)
            anchor = "#" + anchor
        rel_ext = material_relative_book_link(from_book, from_repo_rel, src, anchor)
        if rel_ext:
            return prefix + rel_ext + suffix
        repo_path = resolve_repo_path(from_repo_rel, src)
        if repo_path and repo_path in ASSET_MAP:
            return prefix + book_rel_link(from_book, ASSET_MAP[repo_path]) + suffix
        if repo_path:
            ext = material_book_path(repo_path)
            if ext:
                return prefix + book_rel_link(from_book, ext) + suffix
        local = resolve_local_path(from_repo_rel, src)
        if local and local.is_file():
            try:
                repo_rel = str(local.relative_to(REPO.resolve())).replace("\\", "/")
                if repo_rel in ENGRAM_EXTRA:
                    return prefix + book_rel_link(from_book, ENGRAM_EXTRA[repo_rel]) + suffix
            except ValueError:
                pass
            return prefix + book_rel_to_target(from_book, local) + suffix
        return m.group(0)

    text = LINK_RE.sub(repl_link, text)
    text = IMG_SRC_RE.sub(repl_img, text)
    return text


def strip_book_omit_blocks(body: str) -> str:
    """Remove <!-- book:omit --> sections (repo-only; not for mdBook readers)."""
    return BOOK_OMIT_RE.sub("", body)


def _chapter_title(path: Path) -> str:
    if not path.is_file():
        return path.stem
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def extract_header_breadcrumb(body: str) -> str:

    m = HEADER_BREADCRUMB_RE.match(body.lstrip("\ufeff"))
    if not m:
        return ""
    return m.group(1).rstrip()


def append_chapter_nav(body: str, book_rel: str) -> str:

    return NAV_FOOTER_RE.sub("", body.rstrip())


def apply_chapter_nav() -> None:
    """Remove legacy「Chapter navigation」footers from book chapters."""
    for book_rel in READING_ORDER:
        path = BOOK / book_rel
        if not path.is_file():
            print(f"SKIP nav (missing): {book_rel}")
            continue
        body = path.read_text(encoding="utf-8")
        path.write_text(append_chapter_nav(body, book_rel), encoding="utf-8")
    print(f"STRIP_NAV {len(READING_ORDER)} chapters")


def copy_material_mirror() -> None:
    src = REPO / "docs/material"
    dst = BOOK / "09-appendix/material"
    if not src.is_dir():
        return
    if dst.exists():
        shutil.rmtree(dst)

    _MG_SKIP_DIRS = frozenset(
        {
            "tests",
            "scripts",
            "logs",
            "data",
            "checkpoints",
            ".git",
            ".cache",
            ".tmp",
            ".cursor",
            ".pytest_cache",
        }
    )
    _MG_SKIP_SUFFIX = frozenset({".py", ".pt", ".bin", ".safetensors", ".ckpt"})

    def _ignore(dirpath: str, names: list[str]) -> set[str]:
        skip: set[str] = set()
        for n in names:
            if n in {"training-pipeline-reference.png", "engram-architecture-qbitai.png", "deepseek-r1-2501.12948.txt"} or n.endswith(tuple(_MG_SKIP_SUFFIX)):
                skip.add(n)
            elif n in _MG_SKIP_DIRS:
                skip.add(n)
        return skip

    def _copy_subtree(rel: str) -> None:
        s = src / rel
        if not s.exists():
            return
        d = dst / rel
        if s.is_file():
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
        else:
            shutil.copytree(s, d, ignore=_ignore)

    for rel in (
        "README.md",
        "papers",
        "meta/deepseek-version-lines-crossrefs.md",
        "meta/torch-training.md",
    ):
        _copy_subtree(rel)
    print("COPY material mirror -> 09-appendix/material")


def process_material_mirror() -> None:

    mirror = BOOK / "09-appendix/material"
    if not mirror.is_dir():
        return
    for md in mirror.rglob("*.md"):
        book_rel = str(md.relative_to(BOOK)).replace("\\", "/")
        repo_rel = "docs/material/" + book_rel[len("09-appendix/material/") :]
        body = md.read_text(encoding="utf-8")
        body = rewrite_content(body, repo_rel, book_rel)
        md.write_text(body, encoding="utf-8")
    print("REWRITE material mirror md links")


def copy_engram_extra() -> None:
    for src_rel, dst_rel in ENGRAM_EXTRA.items():
        src = REPO / src_rel
        dst = BOOK / dst_rel
        if not src.is_file():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    print(f"COPY engram extras {len(ENGRAM_EXTRA)} files")


def copy_ess_screenshots() -> None:
    src = REPO / "docs/figures/ess/paper/screenshots"
    dst = BOOK / "06-inference-systems/figures/paper/screenshots"
    if not src.is_dir():
        return
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.iterdir():
        if f.name.endswith(".md"):
            continue
        if f.is_file():
            shutil.copy2(f, dst / f.name)


def copy_assets() -> None:
    copied_multi: set[str] = set()
    for src_rel, dst_rels in ASSET_MULTI_DEST.items():
        src = REPO / src_rel
        if not src.is_file():
            continue
        for dst_rel in dst_rels:
            dst = BOOK / dst_rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        copied_multi.add(src_rel)

    for src_rel, dst_rel in ASSET_MAP.items():
        if src_rel in copied_multi:
            continue
        src = REPO / src_rel
        dst = BOOK / dst_rel
        if not src.is_file():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def copy_qa() -> None:
    for src_rel, dst_rels in QA_DESTINATIONS.items():
        src = REPO / src_rel
        if not src.is_file():
            print(f"SKIP missing qa: {src_rel}")
            continue
        body_src = src.read_text(encoding="utf-8")
        for dst_rel in dst_rels:
            dst = BOOK / dst_rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            body = rewrite_content(body_src, src_rel, dst_rel)
            dst.write_text(body, encoding="utf-8")
            print(f"COPY qa {dst_rel}")


def copy_chapters() -> None:
    for src_rel, dst_rel in CHAPTER_MAP.items():
        src = REPO / src_rel
        if not src.is_file():
            print(f"SKIP missing: {src_rel}")
            continue
        dst = BOOK / dst_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        body = src.read_text(encoding="utf-8")
        body = strip_book_omit_blocks(body)
        body = rewrite_content(body, src_rel, dst_rel)
        dst.write_text(body, encoding="utf-8")
        print(f"COPY {dst_rel}")


def write_master_toc() -> None:
    lines = ["# DeepSeek Mechanism Atlas", "",
             "This reading edition is generated from [the source notes](../docs/README.md).", ""]
    section = ""
    for rel in READING_ORDER:
        volume = rel.split("/")[0]
        if volume != section:
            section = volume
            lines.extend(["", "## " + volume[3:].replace("-", " ").capitalize(), ""])
        lines.append(f"- [{_chapter_title(BOOK / rel)}]({rel})")
    (BOOK / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def copy_root_license_files() -> None:
    for name in ("LICENSE", "LICENSE-MIT"):
        src = REPO / name
        if src.is_file():
            shutil.copy2(src, BOOK / name)
            print(f"COPY {name}")


def main() -> None:

    # Only rebuild registered volume directories. Preserve local files and tooling.
    volumes = {path.split("/")[0] for path in READING_ORDER}
    for child in BOOK.iterdir():
        if child.name not in volumes:
            continue
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    copy_assets()
    copy_ess_screenshots()
    copy_material_mirror()
    process_material_mirror()
    copy_engram_extra()
    copy_chapters()
    copy_qa()
    copy_root_license_files()
    write_master_toc()
    apply_chapter_nav()
    _gen_mdbook_summary()
    print("DONE")


def _gen_mdbook_summary() -> None:
    import subprocess
    import sys

    script = REPO / "scripts/gen_mdbook_summary.py"
    subprocess.run([sys.executable, str(script)], check=True)


if __name__ == "__main__":
    main()
