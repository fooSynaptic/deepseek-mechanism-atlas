# Model and mechanism index

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

## Model releases

[V1](v1.md) · [V2](v2.md) · [V3](v3.md) · [R1](r1.md) · [V3.1 and Terminus](v3-1.md) · [V3.2](v3-2.md) · [V4](v4.md) · [V4.1-Flash](v4-1-flash.md)

## Reading by operation

- **Training** · [FP8](v3-fp8-dynamic-quantization.md) · [Muon](muon-optimizer.md) · [Verifiable rewards](rlvr.md)
- **Routing** · [DeepSeekMoE](deepseek-moe.md) · [Load balancing](aux-loss-free-moe-routing.md) · [Hash routing](hash-moe-fp4.md)
- **Attention** · [MLA](mla-latent-attention.md) · [DSA](dsa-sparse-attention.md) · [CSA and HCA](csa-hca-mixed-attention.md)
- **Serving** · [KV layout](v4-kv-layout.md) · [Offload](ess-latent-cache-offload.md) · [DSpark](dspark-speculative-decoding.md) · [Harness](ds-harness.md)

The question index below covers individual tensor shapes, memory transfers and derivations.

## Related notes

- [Byte-level BPE and the V1 vocabulary](v1-bbpe-tokenizer.md)
- [Disk prefix caching in V4](v4-disk-prefix-cache.md)
- [From dense V1 to sparse V3](../reports/deepseek-v1-to-v3-lineage.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [Host-to-device and device-to-host transfers](qa/h2d-d2h-pcie-transfer.md)
- [Hyper-connections](hyper-connections.md)
- [IndexCache and cross-layer reuse](index-share.md)
- [Manifold-constrained hyper-connections](mhc-manifold-hyper-connections.md)
- [Mechanism questions](qa/README.md)
- [Reading the ESS experiments](ess-paper-highlights.md)
- [Sparse attention reading guide](../dsa/README.md)
- [The algorithm path](../reports/deepseek-algorithm-line.md)
- [The expert routing path](../reports/deepseek-moe-line.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [The sequence-level balance loss](moe-sequence-wise-balance-loss.md)
- [The three stages of a DSA layer](../dsa/dsa-logic.md)
