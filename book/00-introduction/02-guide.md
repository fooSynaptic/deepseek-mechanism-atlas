# DeepSeek Mechanism Atlas

> [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An independent guide by **fooSynaptic** to how DeepSeek models learn, store context and generate tokens. Each chapter follows a specific operation through a model or its serving stack. The diagrams distinguish changes to the architecture from choices made by an inference engine.

## Where to start

- **Follow a token.** [Tokenization](../04-model-generations/00-v1-bbpe-tokenizer.md) turns bytes into IDs. [MLA](../02-architecture/02-mla-latent-attention.md) stores a compact history. [DeepSeekMoE](../02-architecture/05-deepseek-moe.md) chooses the experts that process each token.
- **Compare generations.** Start with [the release timeline](../01-overview/01-deepseek-version-lineage-20260625.md), then read [V4](../04-model-generations/03-v4.md), [V4.1-Flash](../04-model-generations/03b-v4-1-flash.md) and [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md) to see where the work happens during a long agent session.
- **Understand reasoning.** Follow the [R1 training pipeline](../03-post-training-and-r1/05-training-pipeline.md) from verifiable rewards to distillation. Then try the [four-trajectory example](../03-post-training-and-r1/04-optimize.md) to see how long tasks change the training signal.
- **Trace a cache miss.** [Sparse attention](../05-sparse-attention/01-dsa-guide.md) determines which positions matter. [HiSparse](../06-inference-systems/06-v4-hisparse.md) determines where they live. [Speculative decoding](../06-inference-systems/04-dspark-speculative-decoding.md) changes how many tokens a target pass can produce.
- **Explore conditional memory.** [Engram](../07-engram/02-engram-series-overview.md) starts with a local sequence of token IDs and ends with a scheduling problem across GPU and host memory.

![Version lineage](../01-overview/figures/deepseek-version-lineage.svg)

## How to read the evidence

The [version index](../01-overview/02-versions-guide.md) lists model releases. The [report index](../01-overview/03-reports-guide.md) separates paper results, third-party commentary and local measurements. Figures redrawn for the atlas illustrate data flow. Values quoted from papers apply to the configurations described there.

This project is independent of DeepSeek. Original articles and illustrations are available under CC BY 4.0. Source code is available under the MIT license. Third-party papers and figures retain their original rights.

## Related notes

- [Balancing expert load with a routing bias](../02-architecture/03-aux-loss-free-moe-routing.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [DeepSeek-R1](../03-post-training-and-r1/02-r1.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [FP8 scaling and accumulation in V3](../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [Hash routing and FP4 experts](../04-model-generations/06-hash-moe-fp4.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [Reinforcement learning with verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [The sequence-level balance loss](../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [V4 KV layout](../06-inference-systems/05-v4-kv-layout.md)

## Sources

- [rust-lang.github.io · MdBook](https://rust-lang.github.io/mdBook/)