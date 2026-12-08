# DeepSeek Mechanism Atlas

This reading edition is generated from [the source notes](../docs/README.md).


## Introduction

- [DeepSeek Mechanism Atlas](00-introduction/02-guide.md)

## Overview

- [How DeepSeek models evolved](01-overview/01-deepseek-version-lineage-20260625.md)
- [The algorithm path](01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](01-overview/06-deepseek-infra-line.md)
- [The expert routing path](01-overview/07-deepseek-moe-line.md)
- [From dense V1 to sparse V3](01-overview/04-deepseek-v1-to-v3-lineage.md)
- [Model and mechanism index](01-overview/02-versions-guide.md)
- [Technical reports and reading paths](01-overview/03-reports-guide.md)

## Architecture

- [DeepSeek-V3](02-architecture/01-v3.md)
- [Multi-head latent attention](02-architecture/02-mla-latent-attention.md)
- [DeepSeekMoE](02-architecture/05-deepseek-moe.md)
- [Balancing expert load with a routing bias](02-architecture/03-aux-loss-free-moe-routing.md)
- [The sequence-level balance loss](02-architecture/04-moe-sequence-wise-balance-loss.md)
- [FP8 scaling and accumulation in V3](02-architecture/06-v3-fp8-dynamic-quantization.md)

## Post training and r1

- [Reinforcement learning with verifiable rewards](03-post-training-and-r1/01-rlvr.md)
- [DeepSeek-R1](03-post-training-and-r1/02-r1.md)
- [Reinforcement learning notes](03-post-training-and-r1/03-rl-guide.md)
- [When group-relative rewards lose information](03-post-training-and-r1/04-optimize.md)
- [How DeepSeek-R1 was trained](03-post-training-and-r1/05-training-pipeline.md)

## Model generations

- [DeepSeek LLM (V1)](04-model-generations/00-v1.md)
- [Byte-level BPE and the V1 vocabulary](04-model-generations/00-v1-bbpe-tokenizer.md)
- [DeepSeek-V2](04-model-generations/00-v2.md)
- [DeepSeek-V3.1 and Terminus](04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](04-model-generations/02-v3-2.md)
- [DeepSeek-V4](04-model-generations/03-v4.md)
- [DeepSeek-V4.1-Flash](04-model-generations/03b-v4-1-flash.md)
- [Compressed sparse attention and heavily compressed attention](04-model-generations/05-csa-hca-mixed-attention.md)
- [Hyper-connections](04-model-generations/04b-hyper-connections.md)
- [Manifold-constrained hyper-connections](04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Hash routing and FP4 experts](04-model-generations/06-hash-moe-fp4.md)
- [Muon and matrix updates](04-model-generations/07-muon-optimizer.md)
- [DeepSeek LLM reading notes](04-model-generations/00-v1-reading-notes.md)
- [DeepSeek LLM technical report](04-model-generations/00-v1-technical-report.md)

## Sparse attention

- [Sparse attention reading guide](05-sparse-attention/01-dsa-guide.md)
- [DeepSeek Sparse Attention](05-sparse-attention/02-dsa-sparse-attention.md)
- [The three stages of a DSA layer](05-sparse-attention/03-dsa-logic.md)
- [Lightning Indexer](05-sparse-attention/04-lightning-indexer.md)
- [IndexCache and cross-layer reuse](05-sparse-attention/05-index-share.md)
- [Counting indexer calls](05-sparse-attention/06-index-share-logic.md)

## Inference systems

- [ESS and latent-cache offload](06-inference-systems/01-ess-latent-cache-offload.md)
- [Reading the ESS experiments](06-inference-systems/02-ess-paper-highlights.md)
- [Speculative decoding measurements](06-inference-systems/03-spec-decode-draft-acceleration-20260604.md)
- [Speculative decoding and DSpark](06-inference-systems/04-dspark-speculative-decoding.md)
- [V4 KV layout](06-inference-systems/05-v4-kv-layout.md)
- [HiSparse and the active KV set](06-inference-systems/06-v4-hisparse.md)
- [Disk prefix caching in V4](06-inference-systems/07-v4-disk-prefix-cache.md)
- [Verifying a draft in one batch](06-inference-systems/08-batch-verification.md)
- [ESS paper figures](06-inference-systems/figures/paper/screenshots/README.md)

## Engram

- [Engram reference implementation](07-engram/01-engram-guide.md)
- [Engram and conditional memory](07-engram/02-engram-series-overview.md)

## Commentary

- [Reading Raschka on V3 through V3.2](08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Reading Jiangzijun on DSpark](08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)

## Appendix

- [Thinking with Visual Primitives](09-appendix/03-thinking-with-visual-primitives-highlights.md)
- [Contributor guide](09-appendix/01-wiki-index.md)
- [Editorial audit of the series](09-appendix/02-deepseek-doc-series-audit-20260627.md)
- [Research materials](09-appendix/material/README.md)
- [Writing equations for Markdown and KaTeX](09-appendix/material/meta/markdown-latex-katex.md)
- [Mathematical labels in SVG diagrams](09-appendix/material/meta/svg-diagram-math.md)
- [PyTorch training conventions](09-appendix/material/meta/torch-training.md)
- [Cross-references between reading paths](09-appendix/material/meta/deepseek-version-lines-crossrefs.md)
- [Engram diagram sources](09-appendix/material/papers/engram/diagrams/reference/README.md)

## Agent runtime

- [DeepSeek Harness](10-agent-runtime/01-ds-harness.md)
