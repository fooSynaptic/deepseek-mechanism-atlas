# Why hash routing is concentrated in early layers

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A token ID is known before the first transformer layer. A deterministic mapping can therefore choose early experts without a hidden-state-dependent scoring pass. This also makes it possible to anticipate placement and communication.

![Hash MoE routing](../figures/v4/hash-moe-routing.svg)

An early layer still computes a new output for every occurrence. Sharing an expert assignment does not make that expert return a constant. The transformation reads a hidden vector, and the vector can already include information from nearby tokens.

Later layers have more evidence about the meaning of the token in context. A learned router can direct the same spelling to different experts in a mathematical derivation and in source code. Extending a fixed mapping through the whole network would discard that flexibility.

The relevant comparison holds the expert budget and numerical precision fixed while varying which layers use hashes. Quantizing a routed matrix to FP4 tests a separate hypothesis about memory traffic.

## Related notes

- [Balancing expert load with a routing bias](../../02-architecture/03-aux-loss-free-moe-routing.md)
- [Hash routing and FP4 experts](../06-hash-moe-fp4.md)
- [The sequence-level balance loss](../../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Is the expert centroid a gate weight?](../../02-architecture/qa/moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](moe-expert-parallel-ep.md)

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
