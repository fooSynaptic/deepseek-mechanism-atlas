# Reading Raschka on V3 through V3.2

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Sebastian Raschka's account separates two stories that overlap in the release calendar. One follows how models learn to reason. The other follows how the system reads a longer history.

- V3 supplies the latent attention and expert architecture used by R1.
- R1 specializes in extended reasoning. V3.1 lets one checkpoint serve direct and reasoning requests.
- V3.2-Exp introduces sparse selection, making it possible to examine that change on its own.
- DeepSeekMath-V2 examines how to verify a proof. V3.2 broadens training across reasoning and agent tasks.

For a comparison, match the reasoning budget and tools as carefully as the model size. A checkpoint allowed a longer answer can spend more inference compute on the same problem.

## Related notes

- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Lightning Indexer](../dsa/lightning-indexer.md)
- [Technical reports and reading paths](README.md)
- [A technical reading of V3, R1 and V3.2](raschka-technical-deepseek-v3-v32.md)
- [When group-relative rewards lose information](../rl/optimize.md)
- [Balancing expert load with a routing bias](../versions/aux-loss-free-moe-routing.md)
- [DeepSeek Sparse Attention](../versions/dsa-sparse-attention.md)
- [Hyper-connections](../versions/hyper-connections.md)
- [Manifold-constrained hyper-connections](../versions/mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](../versions/mla-latent-attention.md)
- [DeepSeek-R1](../versions/r1.md)
- [Reinforcement learning with verifiable rewards](../versions/rlvr.md)
- [DeepSeek-V2](../versions/v2.md)
- [DeepSeek-V3.1 and Terminus](../versions/v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../versions/v3-2.md)
- [DeepSeek-V3](../versions/v3.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
