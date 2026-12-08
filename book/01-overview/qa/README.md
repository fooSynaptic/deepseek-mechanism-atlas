# Mechanism questions

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Use these short notes to check a single step in a derivation or implementation. The surrounding model chapter supplies the assumptions. A count of expert combinations, a bound on cache capacity and a measured speedup each answer a different question.

![MTP draft chain depth](../../06-inference-systems/figures/mtp-draft-chain-depth.svg)

## Related notes

- [Compressed sparse attention and heavily compressed attention](../../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek LLM (V1)](../../04-model-generations/00-v1.md)
- [DeepSeekMoE](../../02-architecture/05-deepseek-moe.md)
- [Expert parallelism and token dispatch](../../02-architecture/qa/moe-expert-parallel-ep.md)
- [Fine-grained expert segmentation](../../02-architecture/qa/moe-fine-grained-segmentation.md)
- [FP8 scaling and accumulation in V3](../../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [Hash routing and FP4 experts](../../04-model-generations/06-hash-moe-fp4.md)
- [Host-to-device and device-to-host transfers](h2d-d2h-pcie-transfer.md)
- [How multi-token prediction fuses intermediate tokens](../../06-inference-systems/qa/mtp-fusion-scheme.md)
- [How sliding-window attention fits beside compressed KV](../../04-model-generations/qa/v4-swa-sliding-window.md)
- [Is speculative decoding limited by memory or arithmetic?](../../06-inference-systems/qa/spec-decode-compute-vs-memory-bound.md)
- [Is the expert centroid a gate weight?](../../02-architecture/qa/moe-centroid-vs-gate-weight.md)
- [Lightning Indexer](../../05-sparse-attention/04-lightning-indexer.md)
- [Manifold-constrained hyper-connections](../../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Model and mechanism index](../02-versions-guide.md)
- [Reading Jiangzijun on DSpark](../../08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Reading the ESS experiments](../../06-inference-systems/02-ess-paper-highlights.md)
- [Speculative decoding and DSpark](../../06-inference-systems/04-dspark-speculative-decoding.md)
- [The Birkhoff polytope](../../04-model-generations/qa/mhc-birkhoff-polytope.md)
- [V4 KV layout](../../06-inference-systems/05-v4-kv-layout.md)
- [What does MMA mean in FP8 training?](../../02-architecture/qa/fp8-mma-term.md)
- [What does the V4 indexer cache hold?](../../04-model-generations/qa/v4-indexer-kv.md)
- [What is a tail buffer?](../../04-model-generations/qa/v4-tail-buffer.md)
- [Where does an SM fit in a GPU?](../../06-inference-systems/qa/gpu-sm-term.md)
- [Why hash routing is concentrated in early layers](../../02-architecture/qa/hash-moe-shallow-vs-deep.md)
- [Why KV blocks align at 128 tokens](../../06-inference-systems/qa/v4-kv-dual-pool-alignment.md)
- [Why partial sums drift](../../02-architecture/qa/fp8-partial-sum-drift.md)
- [Why speculative sampling preserves the target distribution](../../06-inference-systems/qa/spec-decode-rejection-sampling.md)
- [Why the scaling plots use FLOPs per token](v1-scaling-law-c-vs-md.md)
