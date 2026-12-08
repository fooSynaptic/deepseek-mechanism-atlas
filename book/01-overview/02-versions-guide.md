# Model and mechanism index

> [← Atlas](../00-introduction/02-guide.md) · [Release history](01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

## Model releases

[V1](../04-model-generations/00-v1.md) · [V2](../04-model-generations/00-v2.md) · [V3](../02-architecture/01-v3.md) · [R1](../03-post-training-and-r1/02-r1.md) · [V3.1 and Terminus](../04-model-generations/01-v3-1.md) · [V3.2](../04-model-generations/02-v3-2.md) · [V4](../04-model-generations/03-v4.md) · [V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)

## Reading by operation

- **Training** · [FP8](../02-architecture/06-v3-fp8-dynamic-quantization.md) · [Muon](../04-model-generations/07-muon-optimizer.md) · [Verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- **Routing** · [DeepSeekMoE](../02-architecture/05-deepseek-moe.md) · [Load balancing](../02-architecture/03-aux-loss-free-moe-routing.md) · [Hash routing](../04-model-generations/06-hash-moe-fp4.md)
- **Attention** · [MLA](../02-architecture/02-mla-latent-attention.md) · [DSA](../05-sparse-attention/02-dsa-sparse-attention.md) · [CSA and HCA](../04-model-generations/05-csa-hca-mixed-attention.md)
- **Serving** · [KV layout](../06-inference-systems/05-v4-kv-layout.md) · [Offload](../06-inference-systems/01-ess-latent-cache-offload.md) · [DSpark](../06-inference-systems/04-dspark-speculative-decoding.md) · [Harness](../10-agent-runtime/01-ds-harness.md)

The question index below covers individual tensor shapes, memory transfers and derivations.

## Related notes

- [Byte-level BPE and the V1 vocabulary](../04-model-generations/00-v1-bbpe-tokenizer.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [From dense V1 to sparse V3](04-deepseek-v1-to-v3-lineage.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)
- [Host-to-device and device-to-host transfers](qa/h2d-d2h-pcie-transfer.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Mechanism questions](qa/README.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [Sparse attention reading guide](../05-sparse-attention/01-dsa-guide.md)
- [The algorithm path](05-deepseek-algorithm-line.md)
- [The expert routing path](07-deepseek-moe-line.md)
- [The infrastructure path](06-deepseek-infra-line.md)
- [The sequence-level balance loss](../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)