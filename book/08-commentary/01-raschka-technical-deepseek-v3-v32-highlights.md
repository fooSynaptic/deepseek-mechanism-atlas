# Reading Raschka on V3 through V3.2

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Sebastian Raschka's account separates two stories that overlap in the release calendar. One follows how models learn to reason. The other follows how the system reads a longer history.

- V3 supplies the latent attention and expert architecture used by R1.
- R1 specializes in extended reasoning. V3.1 lets one checkpoint serve direct and reasoning requests.
- V3.2-Exp introduces sparse selection, making it possible to examine that change on its own.
- DeepSeekMath-V2 examines how to verify a proof. V3.2 broadens training across reasoning and agent tasks.

For a comparison, match the reasoning budget and tools as carefully as the model size. A checkpoint allowed a longer answer can spend more inference compute on the same problem.

## Related notes

- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md)
- [Technical reports and reading paths](../01-overview/03-reports-guide.md)
- [A technical reading of V3, R1 and V3.2](02-raschka-technical-deepseek-v3-v32.md)
- [When group-relative rewards lose information](../03-post-training-and-r1/04-optimize.md)
- [Balancing expert load with a routing bias](../02-architecture/03-aux-loss-free-moe-routing.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](../02-architecture/02-mla-latent-attention.md)
- [DeepSeek-R1](../03-post-training-and-r1/02-r1.md)
- [Reinforcement learning with verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)