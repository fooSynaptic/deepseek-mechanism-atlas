# DeepSeek Mechanism Atlas

[Contents](00-introduction/02-guide.md)

## Start here

- [How a token moves through DeepSeek](01-overview/01-deepseek-version-lineage-20260625.md)
- [Component index](01-overview/02-versions-guide.md)
  - [DeepSeek LLM (V1)](04-model-generations/00-v1.md)
  - [DeepSeek-V2](04-model-generations/00-v2.md)
  - [DeepSeek-V3](02-architecture/01-v3.md)
  - [DeepSeek-R1](03-post-training-and-r1/02-r1.md)
  - [DeepSeek-V3.1](04-model-generations/01-v3-1.md)
  - [DeepSeek-V3.2](04-model-generations/02-v3-2.md)
  - [DeepSeek-V4](04-model-generations/03-v4.md)
  - [DeepSeek-V4.1-Flash](04-model-generations/03b-v4-1-flash.md)

## Architecture

- [From dense to sparse](01-overview/04-deepseek-v1-to-v3-lineage.md)
  - [Byte-level tokenization](04-model-generations/00-v1-bbpe-tokenizer.md)
  - [Reading an IsoFLOP curve](01-overview/qa/v1-scaling-law-c-vs-md.md)
- [Multi-head latent attention](02-architecture/02-mla-latent-attention.md)
- [Mixture of experts](02-architecture/05-deepseek-moe.md)
  - [Splitting an expert](02-architecture/qa/moe-fine-grained-segmentation.md)
  - [Centroids and gates](02-architecture/qa/moe-centroid-vs-gate-weight.md)
  - [Routing bias](02-architecture/03-aux-loss-free-moe-routing.md)
  - [Sequence balance loss](02-architecture/04-moe-sequence-wise-balance-loss.md)
  - [GPU communication primitives](02-architecture/qa/gpu-communication-primitives.md)
  - [Dispatch across devices](02-architecture/qa/moe-expert-parallel-ep.md)
  - [Hash routing and FP4](04-model-generations/06-hash-moe-fp4.md)
  - [Why hash early layers?](02-architecture/qa/hash-moe-shallow-vs-deep.md)
- [Residual streams](04-model-generations/04b-hyper-connections.md)
  - [Manifold constraints](04-model-generations/04-mhc-manifold-hyper-connections.md)
  - [The Birkhoff polytope](04-model-generations/qa/mhc-birkhoff-polytope.md)

## Training and reasoning

- [FP8 training](02-architecture/06-v3-fp8-dynamic-quantization.md)
  - [Matrix multiply-accumulate](02-architecture/qa/fp8-mma-term.md)
  - [Partial-sum drift](02-architecture/qa/fp8-partial-sum-drift.md)
  - [Muon updates](04-model-generations/07-muon-optimizer.md)
  - [Training conventions](09-appendix/material/meta/torch-training.md)
- [Verifiable rewards](03-post-training-and-r1/01-rlvr.md)
  - [Training DeepSeek-R1](03-post-training-and-r1/05-training-pipeline.md)
  - [Long-horizon rewards](03-post-training-and-r1/04-optimize.md)

## Long contexts

- [Sparse attention](05-sparse-attention/02-dsa-sparse-attention.md)
  - [Three stages of DSA](05-sparse-attention/03-dsa-logic.md)
  - [Lightning Indexer](05-sparse-attention/04-lightning-indexer.md)
  - [IndexCache](05-sparse-attention/05-index-share.md)
  - [Counting indexer calls](05-sparse-attention/06-index-share-logic.md)
- [Compressed attention](04-model-generations/05-csa-hca-mixed-attention.md)
  - [DeepSeek-V4 cache layout](06-inference-systems/05-v4-kv-layout.md)
  - [Indexer keys](04-model-generations/qa/v4-indexer-kv.md)
  - [Block alignment](04-model-generations/qa/v4-kv-dual-pool-alignment.md)
  - [Local attention](04-model-generations/qa/v4-swa-sliding-window.md)
  - [Incomplete blocks](04-model-generations/qa/v4-tail-buffer.md)
- [Moving KV off the GPU](06-inference-systems/01-ess-latent-cache-offload.md)
  - [ESS experiments](06-inference-systems/02-ess-paper-highlights.md)
  - [HiSparse](06-inference-systems/06-v4-hisparse.md)
  - [Disk prefix caching](06-inference-systems/07-v4-disk-prefix-cache.md)
  - [GPU multiprocessors](06-inference-systems/qa/gpu-sm-term.md)
  - [PCIe transfers](01-overview/qa/h2d-d2h-pcie-transfer.md)

## Generation and agents

- [Speculative decoding](06-inference-systems/04-dspark-speculative-decoding.md)
  - [Multi-token prediction](06-inference-systems/qa/mtp-fusion-scheme.md)
  - [Batch verification](06-inference-systems/08-batch-verification.md)
  - [Rejection sampling](06-inference-systems/qa/spec-decode-rejection-sampling.md)
  - [Memory and computation](06-inference-systems/qa/spec-decode-compute-vs-memory-bound.md)
- [DeepSeek Harness](10-agent-runtime/01-ds-harness.md)
- [Visual primitives](09-appendix/03-thinking-with-visual-primitives-highlights.md)

## Conditional memory

- [Engram lookups](07-engram/02-engram-series-overview.md)
  - [Context gating](09-appendix/material/papers/engram/qa/step6-context-gating-rationale.md)
  - [Convolution taps](09-appendix/material/papers/engram/qa/step7-short-conv-receptive-field.md)
  - [Training and decoding](09-appendix/material/papers/engram/qa/step7-rf10-train-infer-impact.md)
  - [Reference implementation](07-engram/01-engram-guide.md)
- [Memory tiers](09-appendix/material/papers/engram/qa/cxl-l1-l2-l3-memory-tiers.md)
  - [Prefetch timing](09-appendix/material/papers/engram/qa/cxl-prefetch-window-cpu-gpu.md)
  - [CXL and RDMA](09-appendix/material/papers/engram/qa/cxl-vs-rdma-communication-pattern.md)
  - [Meeting a read deadline](09-appendix/material/papers/engram/qa/cxl-why-cxl-not-rdma.md)

## Further reading

- [Reading paths](01-overview/03-reports-guide.md)
  - [Model computation](01-overview/05-deepseek-algorithm-line.md)
  - [Expert routing](01-overview/07-deepseek-moe-line.md)
  - [Serving costs](01-overview/06-deepseek-infra-line.md)
- [Raschka on DeepSeek-V3 to DeepSeek-V3.2](08-commentary/02-raschka-technical-deepseek-v3-v32.md)
  - [Key arguments](08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Jiangzijun on DSpark](08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)
