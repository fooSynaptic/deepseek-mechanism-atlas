# Mechanism questions

> [← Atlas](../../README.md) · [Release history](../../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Use these short notes to check a single step in a derivation or implementation. The surrounding model chapter supplies the assumptions. A count of expert combinations, a bound on cache capacity and a measured speedup each answer a different question.

![MTP draft chain depth](../figures/mtp-draft-chain-depth.svg)

## Related notes

- [Compressed sparse attention and heavily compressed attention](../csa-hca-mixed-attention.md)
- [DeepSeek LLM (V1)](../v1.md)
- [DeepSeekMoE](../deepseek-moe.md)
- [Expert parallelism and token dispatch](moe-expert-parallel-ep.md)
- [Fine-grained expert segmentation](moe-fine-grained-segmentation.md)
- [FP8 scaling and accumulation in V3](../v3-fp8-dynamic-quantization.md)
- [Hash routing and FP4 experts](../hash-moe-fp4.md)
- [Host-to-device and device-to-host transfers](h2d-d2h-pcie-transfer.md)
- [How multi-token prediction fuses intermediate tokens](mtp-fusion-scheme.md)
- [How sliding-window attention fits beside compressed KV](v4-swa-sliding-window.md)
- [Is speculative decoding limited by memory or arithmetic?](spec-decode-compute-vs-memory-bound.md)
- [Is the expert centroid a gate weight?](moe-centroid-vs-gate-weight.md)
- [Lightning Indexer](../../dsa/lightning-indexer.md)
- [Manifold-constrained hyper-connections](../mhc-manifold-hyper-connections.md)
- [Model and mechanism index](../README.md)
- [Reading Jiangzijun on DSpark](../../reports/zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Reading the ESS experiments](../ess-paper-highlights.md)
- [Speculative decoding and DSpark](../dspark-speculative-decoding.md)
- [The Birkhoff polytope](mhc-birkhoff-polytope.md)
- [V4 KV layout](../v4-kv-layout.md)
- [What does MMA mean in FP8 training?](fp8-mma-term.md)
- [What does the V4 indexer cache hold?](v4-indexer-kv.md)
- [What is a tail buffer?](v4-tail-buffer.md)
- [Where does an SM fit in a GPU?](gpu-sm-term.md)
- [Why hash routing is concentrated in early layers](hash-moe-shallow-vs-deep.md)
- [Why KV blocks align at 128 tokens](v4-kv-dual-pool-alignment.md)
- [Why partial sums drift](fp8-partial-sum-drift.md)
- [Why speculative sampling preserves the target distribution](spec-decode-rejection-sampling.md)
- [Why the scaling plots use FLOPs per token](v1-scaling-law-c-vs-md.md)
