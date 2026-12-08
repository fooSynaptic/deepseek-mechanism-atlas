# DeepSeek Mechanism Atlas

> [Release history](reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An independent guide by **fooSynaptic** to how DeepSeek models learn, store context and generate tokens. Each chapter follows a specific operation through a model or its serving stack. The diagrams distinguish changes to the architecture from choices made by an inference engine.

## Where to start

- **Follow a token.** [Tokenization](versions/v1-bbpe-tokenizer.md) turns bytes into IDs. [MLA](versions/mla-latent-attention.md) stores a compact history. [DeepSeekMoE](versions/deepseek-moe.md) chooses the experts that process each token.
- **Compare generations.** Start with [the release timeline](reports/deepseek-version-lineage-20260625.md), then read [V4](versions/v4.md), [V4.1-Flash](versions/v4-1-flash.md) and [DeepSeek Harness](versions/ds-harness.md) to see where the work happens during a long agent session.
- **Understand reasoning.** Follow the [R1 training pipeline](material/papers/deepseek-r1/training-pipeline.md) from verifiable rewards to distillation. Then try the [four-trajectory example](rl/optimize.md) to see how long tasks change the training signal.
- **Trace a cache miss.** [Sparse attention](dsa/README.md) determines which positions matter. [HiSparse](versions/v4-hisparse.md) determines where they live. [Speculative decoding](versions/dspark-speculative-decoding.md) changes how many tokens a target pass can produce.
- **Explore conditional memory.** [Engram](material/papers/engram/engram-series-overview.md) starts with a local sequence of token IDs and ends with a scheduling problem across GPU and host memory.

![Version lineage](../diagrams/deepseek-version-lineage.svg)

## How to read the evidence

The [version index](versions/README.md) lists model releases. The [report index](reports/README.md) separates paper results, third-party commentary and local measurements. Figures redrawn for the atlas illustrate data flow. Values quoted from papers apply to the configurations described there.

This project is independent of DeepSeek. Original articles and illustrations are available under CC BY 4.0. Source code is available under the MIT license. Third-party papers and figures retain their original rights.

## Related notes

- [Balancing expert load with a routing bias](versions/aux-loss-free-moe-routing.md)
- [Compressed sparse attention and heavily compressed attention](versions/csa-hca-mixed-attention.md)
- [Counting indexer calls](dsa/index-share-logic.md)
- [DeepSeek LLM (V1)](versions/v1.md)
- [DeepSeek Sparse Attention](versions/dsa-sparse-attention.md)
- [DeepSeek-R1](versions/r1.md)
- [DeepSeek-V2](versions/v2.md)
- [DeepSeek-V3](versions/v3.md)
- [DeepSeek-V3.1 and Terminus](versions/v3-1.md)
- [DeepSeek-V3.2 and sparse attention](versions/v3-2.md)
- [Disk prefix caching in V4](versions/v4-disk-prefix-cache.md)
- [ESS and latent-cache offload](versions/ess-latent-cache-offload.md)
- [FP8 scaling and accumulation in V3](versions/v3-fp8-dynamic-quantization.md)
- [Hash routing and FP4 experts](versions/hash-moe-fp4.md)
- [Hyper-connections](versions/hyper-connections.md)
- [IndexCache and cross-layer reuse](versions/index-share.md)
- [Manifold-constrained hyper-connections](versions/mhc-manifold-hyper-connections.md)
- [Reading the ESS experiments](versions/ess-paper-highlights.md)
- [Reinforcement learning with verifiable rewards](versions/rlvr.md)
- [The algorithm path](reports/deepseek-algorithm-line.md)
- [The expert routing path](reports/deepseek-moe-line.md)
- [The infrastructure path](reports/deepseek-infra-line.md)
- [The sequence-level balance loss](versions/moe-sequence-wise-balance-loss.md)
- [V4 KV layout](versions/v4-kv-layout.md)

## Sources

- [rust-lang.github.io · MdBook](https://rust-lang.github.io/mdBook/)
