# Hash routing and FP4 experts

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

V4 changes two different parts of a routed layer. A deterministic lookup selects experts in early layers. Lower-precision storage reduces the cost of accessing routed expert weights. Either change can be examined independently.

![Hash MoE routing](figures/v4/hash-moe-routing.svg)

## Why use the token ID?

Near the embedding layer, the representation still reflects token identity strongly. A fixed mapping from token ID to expert indices avoids repeatedly learning or computing a context-dependent choice there. The same token can still produce different outputs because the selected experts receive its current hidden state. Deeper layers use learned routing as contextual differences become more informative.

## Why quantize the experts?

The expert pool contains many more parameters than a single token activates. Reducing the bytes per weight helps fit the pool in memory and reduces traffic for selected experts. Quantization-aware training exposes the model to errors from the intended low-precision representation. Scale metadata, packing and supported kernels determine the realized savings.

![Hash MoE evolution chain](figures/hash-moe-evolution-chain.svg)

The mechanism applies to both Pro and Flash. A token's expert assignment, the number of active parameters and the precision of the stored matrix are three distinct quantities. FP4 expert weights and the later FP4 main KV cache also belong to different tensors.

## Related notes

- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [Balancing expert load with a routing bias](../02-architecture/03-aux-loss-free-moe-routing.md)
- [Compressed sparse attention and heavily compressed attention](05-csa-hca-mixed-attention.md)
- [DeepSeekMoE](../02-architecture/05-deepseek-moe.md)
- [Manifold-constrained hyper-connections](04-mhc-manifold-hyper-connections.md)
- [The sequence-level balance loss](../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [Muon and matrix updates](07-muon-optimizer.md)
- [Why hash routing is concentrated in early layers](qa/hash-moe-shallow-vs-deep.md)
- [Is the expert centroid a gate weight?](../02-architecture/qa/moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](qa/moe-expert-parallel-ep.md)
- [FP8 scaling and accumulation in V3](../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [DeepSeek-V4](03-v4.md)

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [collections / deepseek-ai](https://huggingface.co/collections/deepseek-ai/deepseek-v4)